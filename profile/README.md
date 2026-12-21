<!-- markdownlint-disable MD033 MD041 -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-banner-dark.svg">
  <img src="../assets/profile-banner-light.svg" width="880" alt="cpp-linter: C/C++ pull requests that arrive already checked.">
</picture>

cpp-linter runs clang-format and clang-tidy on C and C++ code: on every pull request,
before every commit and on your laptop, at the same LLVM version.

[Website](https://cpp-linter.github.io/) ·
[Get started](https://cpp-linter.github.io/getting-started/) ·
[Showcase](https://cpp-linter.github.io/showcase/) ·
[Discussions](https://github.com/orgs/cpp-linter/discussions) ·
[Sponsor](https://cpp-linter.github.io/sponsor/)

### Pick where the checks run

| Where | Project | Start with |
| :-- | :-- | :-- |
| On every pull request | [cpp-linter-action](https://github.com/cpp-linter/cpp-linter-action) | `uses: cpp-linter/cpp-linter-action@v3` |
| Before every commit | [cpp-linter-hooks](https://github.com/cpp-linter/cpp-linter-hooks) | `args: [--style=file, --version=21]` |
| Locally or in other CI | [cpp-linter](https://github.com/cpp-linter/cpp-linter-rs) | `pip install cpp-linter` |
| Just the clang tools | [clang-tools](https://github.com/cpp-linter/clang-tools-pip) | `pip install clang-tools` |

### Get the tools themselves

Static binaries for LLVM 12–23 on six platforms, downloaded 540,000+ times. Also packaged for:

- **PyPI**: [clangd-bin](https://pypi.org/project/clangd-bin/) ·
  [llvm-cov](https://pypi.org/project/llvm-cov/) ·
  [include-what-you-use](https://pypi.org/project/include-what-you-use/) ·
  [all wheels](https://github.com/cpp-linter/wheels#packages)
- **More**: [npm](https://github.com/cpp-linter/clang-tools-npm) ·
  [Homebrew](https://github.com/cpp-linter/homebrew-tap) ·
  [asdf](https://github.com/cpp-linter/asdf-clang-tools) ·
  [Docker](https://github.com/cpp-linter/clang-tools-docker) ·
  [direct download](https://cpp-linter.github.io/clang-tools-static-binaries/)

<sub>Maintained by two volunteers, [@shenxianpeng](https://github.com/shenxianpeng) and
[@2bndy5](https://github.com/2bndy5). Sponsor the project on
[GitHub Sponsors](https://github.com/sponsors/cpp-linter);
see the [sponsor tiers](https://cpp-linter.github.io/sponsor/#sponsor-tiers).</sub>
