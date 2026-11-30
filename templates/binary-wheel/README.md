# mytool-wheel

[![PyPI](https://img.shields.io/pypi/v/mytool-bin?labelColor=454a63&color=007ec6)](https://pypi.org/project/mytool-bin/)
[![ci](https://img.shields.io/github/actions/workflow/status/cpp-linter/mytool-wheel/test.yml?branch=main&label=ci&labelColor=454a63)](https://github.com/cpp-linter/mytool-wheel/actions/workflows/test.yml)
[![part of cpp-linter](https://img.shields.io/badge/part%20of-cpp--linter-ffc20a?labelColor=454a63)](https://cpp-linter.github.io/)

[mytool](https://TODO), TODO what it is, as Python wheels on PyPI (`mytool-bin`). The wheels
contain the official mytool binaries, unchanged, and install the `mytool` command.

[Website](https://cpp-linter.github.io/) ·
[PyPI](https://pypi.org/project/mytool-bin/) ·
[mytool documentation](https://TODO) ·
[Discussions](https://github.com/orgs/cpp-linter/discussions)

## Quick start

```bash
pip install mytool-bin        # or: uv tool install mytool-bin
mytool --version
```

## Usage

TODO: one or two examples.

`mytool` is installed straight into the environment's `bin/` (`Scripts\` on Windows), with no
Python wrapper in between.

## Supported platforms

| Platform | Architecture | Wheel tag |
|----------|-------------|-----------|
| **Linux** (glibc 2.17+ and musl) | x86_64 | `manylinux_2_17_x86_64.manylinux2014_x86_64.musllinux_1_1_x86_64` |
| **macOS** 11.0+ | arm64 | `macosx_11_0_arm64` |
| **Windows** | 64-bit | `win_amd64` |

The wheel version is the mytool version, for example `1.2.3`. A packaging-only fix is released
as `1.2.3.post1`.

## Acknowledgements

[mytool](https://github.com/OWNER/mytool) is written by TODO. The wheels contain the binaries
from the [mytool releases](https://github.com/OWNER/mytool/releases), checked against their
SHA-512 before they are packaged. This is not an official mytool project, so report problems
with mytool itself [upstream](https://github.com/OWNER/mytool/issues).

## Contributing

See the [contributing guide](https://github.com/cpp-linter/.github/blob/main/CONTRIBUTING.md)
and [open an issue](https://github.com/cpp-linter/mytool-wheel/issues) for packaging bugs and
feature requests.

## License

The build scripts and workflows in this repository are released under the
[MIT License](https://github.com/cpp-linter/mytool-wheel/blob/main/LICENSE). mytool, and so the
wheels, are under the TODO license: the wheels carry its license file.
