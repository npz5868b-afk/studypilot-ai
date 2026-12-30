# Maintenance commands

Run `python scripts/verify_release.py` from the maintained checkout to compare the bytes of the V1 and V2 locked files with their published SHA-256 values. Select one bundle with `--release v1` or `--release v2`. The command requires Python 3.11 or newer, reads local files and returns a non-zero exit code when verification fails.

Coursework runners remain under [evaluation](../evaluation/) to preserve their established paths. See the [V2 reproduction guide](../docs/week7_reproducibility.md) for live local checks. New evaluation outputs should go to a separate local directory.
