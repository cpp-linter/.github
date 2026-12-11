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

The Python wheels (clangd-bin, llvm-cov, ccache-bin and the rest) are built, tested and released
in [cpp-linter/wheels](https://github.com/cpp-linter/wheels), one directory per package, with
their build plugin [hatch-prebuilt](https://pypi.org/project/hatch-prebuilt/).

`release-drafter.yml` takes the release version from the repository's version file
(`version-file`), puts install notes above the changes (`header-command`) and, with
`publish: true`, publishes the release of a version that has none yet, through the
cpp-linter-publisher GitHub App, so that the release starts the repository's `publish.yml`.

`dependabot-auto-merge.yml` runs here every hour: the App turns on auto-merge for the patch and
minor Dependabot pull requests of every repository whose default branch requires a status check.

## Brand assets

[`branding/`](https://github.com/cpp-linter/.github/tree/main/branding) holds the logos, the social
preview images and the profile banner generator; its
[README](https://github.com/cpp-linter/.github/blob/main/branding/README.md) lists them. The profile
banners in `assets/` come from `uv run branding/profile-banner/generate.py`.

## License

[MIT](https://github.com/cpp-linter/.github/blob/main/LICENSE)
