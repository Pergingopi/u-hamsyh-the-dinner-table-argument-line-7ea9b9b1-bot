#!/usr/bin/env python3
"""Save a single dinner-table argument line to entry.txt.

The program resolves where the output folder should live, makes
sure that folder exists and holds nothing else, then stores the
line in entry.txt exactly as written -- no newline at the end.
"""

import os
import shutil
import sys

ARGUMENT_LINE = "Pineapple on pizza isn't the crime — it's people who put ketchup on everything and call it seasoning."


def resolve_output_dir(argv):
    """Pick the output folder from the arguments, or fall back to /output."""
    return argv[1] if len(argv) > 1 else "/output"


def ensure_output_dir(folder):
    """Create the output folder when it is missing, and do nothing otherwise."""
    os.makedirs(folder, exist_ok=True)


def _discard_item(item_path):
    """Drop one item inside the output folder, whether file, link, or folder."""
    if os.path.isdir(item_path) and not os.path.islink(item_path):
        shutil.rmtree(item_path)
    else:
        os.remove(item_path)


def clear_output_dir(folder):
    """Empty the output folder while leaving the folder itself in place."""
    for item_name in os.listdir(folder):
        _discard_item(os.path.join(folder, item_name))


def prepare_output_dir(argv):
    """Resolve, create, and empty the output folder, then hand back its path."""
    folder = resolve_output_dir(argv)
    ensure_output_dir(folder)
    clear_output_dir(folder)
    return folder


def write_entry(folder):
    """Write the argument line to entry.txt with no trailing newline."""
    entry_path = os.path.join(folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(ARGUMENT_LINE)
    os.chmod(entry_path, 0o644)


def main():
    folder = prepare_output_dir(sys.argv)
    write_entry(folder)


if __name__ == "__main__":
    main()
