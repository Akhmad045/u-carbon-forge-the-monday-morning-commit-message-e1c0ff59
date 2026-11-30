#!/usr/bin/env python3
"""The Monday Morning Commit Message — one git commit message.

Monday morning, production is down, and the commit log has to explain why.
The program writes exactly one sentence, in the voice of a git commit
message, to /output/entry.txt: the staging database the author "borrowed"
on Friday turns out to have been production all along. The joke is the
reversal in the last four words — the safe sandbox was the live system —
and the panic is plausible because every engineer has borrowed a database
they were sure was not the real one.
"""
import argparse
import hashlib
import sys
import tempfile
from pathlib import Path

ENTRY = (
    'fix: prod died Monday because the staging database I "borrowed" '
    "on Friday was production all along"
)
DESTINATION = Path("/output/entry.txt")
CHAR_LIMIT = 200


def entry_text() -> str:
    """Return the commit message, exactly as it goes into the entry file."""
    return ENTRY


def check_gate(text: str) -> list:
    """Check the entry gate: 1-200 chars, one line, no padding, no controls."""
    faults = []
    if not text.strip():
        faults.append("entry is blank")
    if not 1 <= len(text) <= CHAR_LIMIT:
        faults.append("length %d outside 1..%d" % (len(text), CHAR_LIMIT))
    if text != text.strip():
        faults.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        faults.append("must be a single line with no control characters")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        faults.append("control characters are not allowed")
    if any(ord(ch) in (0x200B, 0x200C, 0x200D, 0xFEFF, 0x2060) for ch in text):
        faults.append("invisible Unicode format characters are not allowed")
    return faults


def write_entry(text: str, where: Path = DESTINATION) -> Path:
    """Write the commit message to the entry file, creating folders as needed."""
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(text, encoding="utf-8")
    return where


def summary(text: str) -> str:
    """One-line summary of the entry: chars, bytes, sha256, gate verdict."""
    raw = text.encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    faults = check_gate(text)
    verdict = "OK" if not faults else "FAIL: " + "; ".join(faults)
    return "chars=%d bytes=%d sha256=%s gate=%s" % (
        len(text), len(raw), digest, verdict)


def run_self_test() -> int:
    """Gate the entry itself, probe the boundaries, and check the round-trip."""
    failures = []
    if check_gate(entry_text()):
        failures.append("entry fails its own gate: %s" % check_gate(entry_text()))
    with tempfile.TemporaryDirectory() as tmp:
        probe_path = Path(tmp) / "entry.txt"
        write_entry(entry_text(), probe_path)
        if probe_path.read_bytes() != entry_text().encode("utf-8"):
            failures.append("round-trip mismatch: written bytes differ")
    cases = [
        ("", False), ("   ", False), ("x" * 201, False),
        ("two\nlines", False), (" padded ", False),
        ("tab\there", False), ("bell\x07", False),
        ("zero\u200bwidth", False), ("bom\ufeffhere", False),
        ("x", True), ("y" * 200, True),
    ]
    for probe, should_pass in cases:
        passed = not check_gate(probe)
        if passed != should_pass:
            failures.append("probe %r: expected %s, got %s" % (
                probe[:20], "pass" if should_pass else "fail",
                "pass" if passed else "fail"))
    if failures:
        for failure in failures:
            print("FAIL:", failure, file=sys.stderr)
        return 1
    print("self-test OK:", summary(entry_text()))
    return 0


def main(argv=None) -> int:
    """Entry point: write the commit message, or run --self-test / --info."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="gate checks + boundary probes + write round-trip")
    parser.add_argument("--info", action="store_true",
                        help="print chars, bytes, sha256 and gate verdict")
    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test()
    if args.info:
        print(summary(entry_text()))
        return 0
    faults = check_gate(entry_text())
    if faults:
        print("refusing to write invalid entry:", "; ".join(faults),
              file=sys.stderr)
        return 1
    write_entry(entry_text())
    print("wrote", DESTINATION, summary(entry_text()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
