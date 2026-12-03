# CodePilotX Patch Gate

A small review gate for unified diffs produced by coding tools. It rejects unsafe paths and binary diffs, then asks Git whether a patch applies cleanly. It does not generate code or call an AI model.

## Install and use

`python -m pip install .`

`codepilotx ./repo ./proposal.diff`

The command is read-only unless `--apply` is provided. Review the diff yourself before applying; Git applicability is not semantic correctness or safety.

Tests cover path traversal and unsupported binary diffs. `check_patch` requires a Git working tree and uses `git apply --check`; the test suite does not modify a repository.

MIT license.

