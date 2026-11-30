"""How the mytool wheels are built: hatch-binary-wheel does the work, this
file says where the files come from.

Each wheel holds the official mytool binary for one platform, unchanged, and
its license file. Every download is checked against the SHA-512 below before
anything is used.

Pick the platform with MYTOOL_PLATFORM (one of `python hatch_build.py
platforms`); without it, the platform of the build machine is used:

    MYTOOL_PLATFORM=windows-x86_64 python -m build --wheel
"""

from __future__ import annotations

from pathlib import Path

from hatch_binary_wheel import (
    Platform,
    Recipe,
    Staged,
    cached_download,
    check_sha512,
    extract,
)

# TODO: the upstream release files, by platform name.
DOWNLOAD_URL = "https://github.com/OWNER/mytool/releases/download/v{version}/{name}"
SHA512 = {
    "1.2.3": {
        "mytool-1.2.3-linux-x86_64.tar.gz": "TODO",
    },
}


class MyTool(Recipe):
    name = "mytool"
    version_file = "mytool_version.txt"
    platform_variable = "MYTOOL_PLATFORM"
    # TODO: one Platform per upstream binary: name, wheel tag, binary check,
    # os, arch, and anything stage() needs. See `check_binary` for the checks:
    # "elf-<arch>" also makes sure that a Linux binary is static, so that one
    # wheel serves glibc and musl.
    platforms = (
        Platform(
            "linux-x86_64",
            "manylinux_2_17_x86_64.manylinux2014_x86_64.musllinux_1_1_x86_64",
            "elf-x86_64",
            "linux",
            "x86_64",
            {"archive": "tar.gz"},
        ),
        Platform(
            "macos-arm64",
            "macosx_{macos}_arm64",
            "macho-arm64",
            "macos",
            "arm64",
            {"archive": "tar.gz"},
        ),
        Platform(
            "windows-x86_64",
            "win_amd64",
            "pe-x86_64",
            "windows",
            "x86_64",
            {"archive": "zip"},
        ),
    )

    def download(self, version: str, name: str) -> bytes:
        url = DOWNLOAD_URL.format(version=version, name=name)
        data = cached_download(url, self.cache / name)
        check_sha512(data, SHA512[version][name], name)
        return data

    def stage(self, platform: Platform, version: str) -> Staged:
        upstream = self.upstream_version(version)
        stem = f"mytool-{upstream}-{platform.name}"
        kind = platform.extra["archive"]
        files = extract(self.download(upstream, f"{stem}.{kind}"), kind, stem)
        binary = f"mytool{platform.exe}"
        return Staged(
            scripts={binary: files[binary]}, licenses={"LICENSE": files["LICENSE"]}
        )


RECIPE = MyTool(Path(__file__).parent)
get_metadata_hook, get_build_hook = RECIPE.hooks()

if __name__ == "__main__":
    raise SystemExit(RECIPE.main())
