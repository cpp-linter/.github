# .github

Organization-wide files for [cpp-linter](https://github.com/cpp-linter): the
[profile README](https://github.com/cpp-linter/.github/blob/main/profile/README.md), the default
contributing guide, code of conduct, security policy, support page, issue and pull request templates,
reusable workflows, the wheel build package and repository template, and the brand assets.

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
[clangd-wheel](https://github.com/cpp-linter/clangd-wheel)). Each of them calls it from its own
`test.yml` with what is specific to it: the package name, the version file, the platforms to test
on. The upload to PyPI stays in each repository's `publish.yml`, because PyPI trusted publishing
does not work from inside a reusable workflow.

[`source-wheels.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/source-wheels.yml)
does the same for the repositories that compile an LLVM tool from source with cibuildwheel
([clang-apply-replacements](https://github.com/cpp-linter/clang-apply-replacements),
[clang-include-cleaner](https://github.com/cpp-linter/clang-include-cleaner)): their `test.yml`
calls it for one platform on pull requests, and their `publish.yml` for every platform before the
PyPI upload.

The rest of a wheel repository's release is shared too:
[`wheel-release.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/wheel-release.yml)
checks the release tag, attests the build provenance and attaches the files to the GitHub release
before `publish.yml` uploads them;
[`monitor-upstream.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/monitor-upstream.yml)
opens a pull request when the upstream project has a new release; and
[`release-drafter.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/release-drafter.yml)
takes the release version from the repository's version file (`version-file`) and puts install
notes above the changes (`header-command`).

## hatch-binary-wheel

[`wheel-builder/`](https://github.com/cpp-linter/.github/tree/main/wheel-builder) is the
[hatch-binary-wheel](https://pypi.org/project/hatch-binary-wheel/) package, the build code the
binary wheel repositories share. A wheel repository's `hatch_build.py` only says where its files
come from; the package checks every executable, works out the wheel tags and gives hatchling the
files. The [`hatch-binary-wheel.yml`](https://github.com/cpp-linter/.github/blob/main/.github/workflows/hatch-binary-wheel.yml)
workflow tests it, and running that workflow by hand on `main` uploads it to PyPI.

[`templates/binary-wheel/`](https://github.com/cpp-linter/.github/tree/main/templates/binary-wheel)
is a complete wheel repository to start a new one from; the
[templates README](https://github.com/cpp-linter/.github/blob/main/templates/README.md) lists the
steps.

## Brand assets

[`branding/`](https://github.com/cpp-linter/.github/tree/main/branding) holds the logos, the social
preview images and the profile banner generator; its
[README](https://github.com/cpp-linter/.github/blob/main/branding/README.md) lists them. The profile
banners in `assets/` come from `uv run branding/profile-banner/generate.py`.

## License

[MIT](https://github.com/cpp-linter/.github/blob/main/LICENSE)
