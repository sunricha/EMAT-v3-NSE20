"""
Verify packaged EMAT-v3 research resources.

Usage:
    python verify_package.py
"""

import csv
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent

manifest = root / "resource_manifest.csv"

verified = 0
failures = []

with manifest.open(newline="", encoding="utf-8") as file:

    for row in csv.DictReader(file):

        path = (root / row["Relative_Path"]).resolve()

        if not path.is_relative_to(root):
            failures.append((row["Relative_Path"], "UNSAFE_PATH"))
            continue

        if not path.is_file():
            failures.append((row["Relative_Path"], "MISSING"))
            continue

        digest = hashlib.sha256()

        with path.open("rb") as resource:

            for chunk in iter(
                lambda: resource.read(1024 * 1024), b""
            ):
                digest.update(chunk)

        if digest.hexdigest() != row["SHA256"]:

            failures.append((
                row["Relative_Path"],
                "HASH_MISMATCH"
            ))

        else:
            verified += 1

print(f"Verified resources: {verified}")
print(f"Verification failures: {len(failures)}")

for failure in failures:
    print(failure)

if failures:
    raise SystemExit(1)

print("Repository resource integrity: PASSED")
