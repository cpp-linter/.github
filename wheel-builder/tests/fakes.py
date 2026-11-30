"""Small fake executables with just the headers that check_binary reads."""

from __future__ import annotations

import struct


def elf(machine: int, *, big_endian: bool = False, interpreter: bool = False) -> bytes:
    endian = ">" if big_endian else "<"
    header = b"\x7fELF" + bytes([2, 2 if big_endian else 1]) + bytes(10)
    header += struct.pack(endian + "HH", 2, machine)
    body = header.ljust(64, b"\0")
    if interpreter:
        body += b"/lib64/ld-linux-x86-64.so.2\0"
    return body.ljust(256, b"\0")


def macho(cpu: int, minos: str = "11.0", *, old_style: bool = False) -> bytes:
    major, minor = (int(part) for part in minos.split("."))
    version = (major << 16) | (minor << 8)
    if old_style:  # LC_VERSION_MIN_MACOSX: cmd, size, version, sdk
        command = struct.pack("<IIII", 0x24, 16, version, version)
    else:  # LC_BUILD_VERSION: cmd, size, platform, minos, sdk, ntools
        command = struct.pack("<IIIIII", 0x32, 24, 1, version, version, 0)
    header = struct.pack("<IIIIIIII", 0xFEEDFACF, cpu, 3, 2, 1, len(command), 0, 0)
    return header + command


def universal(cpus: list[int]) -> bytes:
    data = struct.pack(">II", 0xCAFEBABE, len(cpus))
    for cpu in cpus:
        data += struct.pack(">IIIII", cpu, 0, 0, 0, 0)
    return data


def pe(machine: int) -> bytes:
    data = bytearray(0x100)
    data[:2] = b"MZ"
    data[0x3C:0x40] = struct.pack("<I", 0x80)
    data[0x80:0x84] = b"PE\0\0"
    data[0x84:0x86] = struct.pack("<H", machine)
    return bytes(data)
