import os

ENTRY = "If it fails only in the full suite, run it alone first: passing solo means shared state or test order is the bug, not the code under test."

# Gate guard (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Fail loudly instead of writing a bad entry.
# Revision 2: also assert exactly one sentence before writing, so a future
# ENTRY edit cannot silently break the one-sentence rule.
assert ENTRY.strip(), "entry must be non-empty"
assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"
assert "\n" not in ENTRY, "entry must be one line"
assert ENTRY.count(".") == 1, "entry must be exactly one sentence"


def main() -> None:
    # Revision: read the output dir once, then create it before joining the
    # entry path, so nested MAKEFUN_OUTPUT_DIR values are created on demand.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
