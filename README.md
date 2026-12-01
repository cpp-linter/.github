# .github

Organization-wide files for [cpp-linter](https://github.com/cpp-linter): the
[profile README](https://github.com/cpp-linter/.github/blob/main/profile/README.md), the default
contributing guide, code of conduct, security policy, support page, issue and pull request templates,
reusable workflows and the brand assets.

[Website](https://cpp-linter.github.io/) ·
[Get started](https://cpp-linter.github.io/getting-started/) ·
[Discussions](https://github.com/orgs/cpp-linter/discussions)

## Reusable workflows

The other cpp-linter repositories call the workflows in
[`.github/workflows/`](https://github.com/cpp-linter/.github/tree/main/.github/workflows) with
`uses: cpp-linter/.github/.github/workflows/<file>.yml@main`, so a change to one of them reaches
every repository that calls it on its next run. `main.yml` only runs this repository's own checks.

[`binary-wheels.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/binary-wheels.yml)
builds and tests the Python wheels of the repositories that repackage prebuilt binaries
([ccache-wheel](https://github.com/cpp-linter/ccache-wheel),
[llvm-cov-wheel](https://github.com/cpp-linter/llvm-cov-wheel),
[clangd-wheel](https://github.com/cpp-linter/clangd-wheel),
[clang-include-cleaner](https://github.com/cpp-linter/clang-include-cleaner-wheel),
[clang-apply-replacements](https://github.com/cpp-linter/clang-apply-replacements-wheel)). Each of them
calls it from its own `test.yml` with what is specific to it: the package name, the version file,
the platforms to test on. The upload to PyPI stays in each repository's `publish.yml`, because
PyPI trusted publishing does not work from inside a reusable workflow.

The rest of a wheel repository's release is shared too:
[`wheel-release.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/wheel-release.yml)
checks the release tag, attests the build provenance and attaches the files to the GitHub release
before `publish.yml` uploads them;
[`monitor-upstream.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/monitor-upstream.yml)
opens a pull request when the upstream project has a new release; and
[`release-drafter.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/release-drafter.yml)
takes the release version from the repository's version file (`version-file`) and puts install
notes above the changes (`header-command`).

## Binary wheel repositories

The wheel repositories build their wheels with
[hatch-prebuilt](https://github.com/cpp-linter/hatch-prebuilt): their `hatch_build.py` only says
where the files come from, and the package checks every executable, works out the wheel tags and
gives hatchling the files. To start a new one, copy the repository closest to it and rename:

- a tool from the [static binaries](https://github.com/cpp-linter/clang-tools-static-binaries):
  [clang-apply-replacements](https://github.com/cpp-linter/clang-apply-replacements-wheel), whose
  `hatch_build.py` is a `StaticBinariesRecipe` that names the tool;
- a tool whose upstream publishes its own binaries:
  [ccache-wheel](https://github.com/cpp-linter/ccache-wheel).

Then add a [pending trusted publisher](https://pypi.org/manage/account/publishing/) on PyPI
(workflow `publish.yml`, environment `pypi`) and on TestPyPI (environment `testpypi`).

## Brand assets

[`branding/`](https://github.com/cpp-linter/.github/tree/main/branding) holds the logos, the social
preview images and the profile banner generator; its
[README](https://github.com/cpp-linter/.github/blob/main/branding/README.md) lists them. The profile
banners in `assets/` come from `uv run branding/profile-banner/generate.py`.

## License

[MIT](https://github.com/cpp-linter/.github/blob/main/LICENSE)
