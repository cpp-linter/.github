"""Turn on auto-merge for the patch and minor Dependabot pull requests.

Runs with a cpp-linter-publisher App token (GH_TOKEN) and looks at every
repository the App is installed on. A pull request gets auto-merge only when:

- the repository is not archived and not listed in SKIP_REPOS;
- its default branch requires at least one status check and no approving
  review, so auto-merge waits for CI and nothing else;
- it was opened by Dependabot against the default branch, from a branch of
  the same repository, and every commit on it is Dependabot's;
- every update in it is a semver patch or minor update, read from the
  `updated-dependencies` list that Dependabot writes into its commit message.

A major update, or one without an update type, is left for a person.
Auto-merge merges as the App, so the push to the default branch starts the
repository's workflows (release drafts, deploys), which a merge made with the
workflow's own token would not.
"""

import json
import os
import re
import subprocess
import sys

DEPENDABOT = "dependabot[bot]"
ALLOWED = {"version-update:semver-patch", "version-update:semver-minor"}
DRY_RUN = os.environ.get("DRY_RUN", "false") == "true"
SKIP_REPOS = set(os.environ.get("SKIP_REPOS", "").split())


def gh(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["gh", *args], capture_output=True, text=True, check=check)


def api(path: str):
    return json.loads(gh("api", path).stdout)


def api_pages(path: str, key: str | None = None) -> list:
    items, page = [], 1
    sep = "&" if "?" in path else "?"
    while True:
        data = api(f"{path}{sep}per_page=100&page={page}")
        batch = data[key] if key else data
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def branch_rules(repo: str, branch: str) -> tuple[list[str], int]:
    """The required status checks and approving reviews of a branch."""
    checks, approvals = [], 0
    for rule in api(f"repos/{repo}/rules/branches/{branch}"):
        params = rule.get("parameters") or {}
        if rule["type"] == "required_status_checks":
            checks += [c["context"] for c in params.get("required_status_checks", [])]
        elif rule["type"] == "pull_request":
            approvals = max(approvals, params.get("required_approving_review_count", 0))
    return checks, approvals


def semver_type(old: str, new: str) -> str | None:
    """The update type from two versions, like Dependabot's update-type."""
    def parts(version: str) -> list[int] | None:
        nums = version.lstrip("v").split("-")[0].split(".")
        return [int(n) for n in nums] if all(n.isdigit() for n in nums) else None

    a, b = parts(old.rstrip(".")), parts(new.rstrip("."))
    if not a or not b:
        return None
    a, b = a + [0] * (3 - len(a)), b + [0] * (3 - len(b))
    if a[0] != b[0]:
        return "version-update:semver-major"
    if a[1] != b[1]:
        return "version-update:semver-minor"
    return "version-update:semver-patch"


def commit_update_types(message: str) -> list[str | None]:
    """One update type per dependency in a Dependabot commit message.

    Dependabot leaves update-type out for some updates (for example a
    security update); then it is worked out from the "from A to B" line.
    """
    meta = message.split("updated-dependencies:", 1)[-1] if "updated-dependencies:" in message else ""
    types: list[str | None] = []
    for entry in re.split(r"^- ", meta, flags=re.M)[1:]:
        found = re.search(r"^\s*update-type:\s*(\S+)\s*$", entry, re.M)
        if found:
            types.append(found.group(1))
            continue
        name = re.search(r"dependency-name:\s*(\S+)", entry)
        versions = name and re.search(
            rf"(?:`{re.escape(name.group(1))}`|\[{re.escape(name.group(1))}\]\([^)]*\)|"
            rf"\b{re.escape(name.group(1))}) from (\S+) to (\S+)",
            message,
        )
        types.append(semver_type(*versions.groups()) if versions else None)
    return types


def update_types(commits: list) -> list[str | None] | None:
    """The update types of a Dependabot pull request, or None if a commit is not Dependabot's."""
    types: list[str | None] = []
    for commit in commits:
        if (commit.get("author") or {}).get("login") != DEPENDABOT:
            return None
        types += commit_update_types(commit["commit"]["message"])
    return types


def merge_method(repo: str) -> str:
    info = api(f"repos/{repo}")
    if info.get("allow_squash_merge", True):
        return "squash"
    return "merge" if info.get("allow_merge_commit") else "rebase"


def enable_auto_merge(repo: str, number: int, method: str) -> None:
    if DRY_RUN:
        print(f"  #{number}: would turn on auto-merge (--{method})")
        return
    result = gh("pr", "merge", str(number), "--repo", repo, "--auto", f"--{method}", check=False)
    if result.returncode == 0:
        print(f"  #{number}: auto-merge on (--{method})")
        return
    # GitHub refuses auto-merge for a pull request that can merge right now:
    # the required checks have already passed, so merge it directly.
    if "clean status" in result.stderr.lower():
        gh("pr", "merge", str(number), "--repo", repo, f"--{method}")
        print(f"  #{number}: checks had passed, merged (--{method})")
        return
    print(f"::warning::{repo}#{number}: could not turn on auto-merge: {result.stderr.strip()}")


def main() -> int:
    repos = api_pages("installation/repositories", "repositories")
    for info in sorted(repos, key=lambda r: r["full_name"]):
        repo, name = info["full_name"], info["name"]
        if info.get("archived") or name in SKIP_REPOS:
            continue
        branch = info["default_branch"]
        prs = [
            pr
            for pr in api_pages(f"repos/{repo}/pulls?state=open")
            if pr["user"]["login"] == DEPENDABOT
            and pr["base"]["ref"] == branch
            and (pr["head"].get("repo") or {}).get("full_name") == repo
            and not pr["draft"]
            and pr.get("auto_merge") is None
        ]
        if not prs:
            continue
        print(f"{repo}:")
        checks, approvals = branch_rules(repo, branch)
        if not checks or approvals:
            print(
                f"  skipped: {branch} requires {len(checks)} status check(s) and"
                f" {approvals} approving review(s); auto-merge needs at least one"
                " check and no review"
            )
            continue
        for pr in prs:
            number = pr["number"]
            types = update_types(api_pages(f"repos/{repo}/pulls/{number}/commits"))
            if types is None:
                print(f"  #{number}: skipped, has commits that are not Dependabot's")
            elif not types or not set(types) <= ALLOWED:
                shown = sorted({t or "unknown" for t in types}) or ["unknown"]
                print(f"  #{number}: skipped, update types {', '.join(shown)}")
            else:
                enable_auto_merge(repo, number, merge_method(repo))
    return 0


if __name__ == "__main__":
    sys.exit(main())
