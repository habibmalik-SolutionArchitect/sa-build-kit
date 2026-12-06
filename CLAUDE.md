# sa-build-kit

The build kit and the build log for the Solution Architecture curriculum. The learning content itself lives in the claude.ai project "Solution Architect Learning". This repository holds the record of how each output was built, and the scripts used to build and check them.

## The build log

- `build_log.md` here is the master copy and the only build record (syllabus S14, S16). The project's `build_log.md` is a mirror for reading.
- Never edit an existing entry. Corrections are new entries that give the exact replacement ("old" → "new").
- To add entries: write them to a separate file, each beginning `## YYYY-MM-DD · Output or change · file`, then run
  `python3 tools/append_log.py ENTRIES.md build_log.md`.
  The script refuses to run if any existing byte would change, and prints both SHA-256 hashes.
- Then commit with a message naming the entries, push, and upload `build_log.md` to the project from disk, never by retyping it.

## Scripts

- `tools/append_log.py`: appends entries to the log safely.
- Still to be added as they are rebuilt: `wordcount.py` (S5 prose count), the page builder, `bankkit/` (question banks), `xcheck.py` (S16 cross-file check), `fix_qbank_links.py`.

## Conventions

British English. Commit messages say what changed and why. No secrets in this repository.
