# Templates

## A new binary wheel repository

[`binary-wheel/`](binary-wheel) is a complete wheel repository for a tool whose upstream
publishes prebuilt binaries, like
[ccache-wheel](https://github.com/cpp-linter/ccache-wheel) and
[llvm-cov-wheel](https://github.com/cpp-linter/llvm-cov-wheel). Everything the wheel
repositories have in common lives here, in
[hatch-prebuilt](https://github.com/cpp-linter/hatch-prebuilt) and the [shared workflows](../.github/workflows), so a new
repository is these files plus what is specific to its tool:

1. Create the repository `cpp-linter/<tool>-wheel` and copy `binary-wheel/` into it, dot files
   included.
2. Replace the placeholders: `mytool` with the tool's name, `MYTOOL` with its upper-case form,
   `OWNER/mytool` with the upstream repository, and rename `mytool_version.txt` and
   `monitor-mytool.yml`. Then work through the `TODO`s:
   - `hatch_build.py`: the platforms upstream has binaries for, and `stage()`, which downloads
     and verifies the files of one platform. Prefer the upstream signatures (see ccache-wheel's
     minisign check) or checksums over pins of your own. A tool from the
     [static binaries](https://github.com/cpp-linter/clang-tools-static-binaries) only needs a
     `StaticBinariesRecipe` that names it (see llvm-cov-wheel).
   - `pyproject.toml`: the PyPI name (`<tool>-bin` when `<tool>` is taken), license and authors.
   - `.github/workflows/test.yml`: the platforms to test on.
   - `tests/smoke_test.py`: one real use of the tool.
   - `README.md`: usage and the platform table.
3. Check it locally: `python hatch_build.py platforms`, then
   `MYTOOL_PLATFORM=<platform> python -m build --wheel` for each platform, and
   `pre-commit run --all-files`.
4. On PyPI, add a [pending trusted publisher](https://pypi.org/manage/account/publishing/) for
   the project (owner `cpp-linter`, the new repository, workflow `publish.yml`, environment
   `pypi`), and the same on TestPyPI with environment `testpypi`.
5. Release: merge to main, check the draft that Release Drafter writes, and publish it. That
   builds and tests the wheels again, attaches them to the release and uploads them to PyPI.
   From then on the monitor workflow opens a pull request for each new upstream release.
