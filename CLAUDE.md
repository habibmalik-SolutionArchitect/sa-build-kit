# sa-build-kit

The build kit and the build log for the Solution Architecture curriculum. The learning content itself lives in the claude.ai project "Solution Architect Learning". This repository holds the record of how each output was built, and the scripts used to build and check them.

## Standing requirements (from the project owner, 6 December 2026)

1. **Docker runs in every session.** Run `bash tools/start_docker.sh` at the start of each session, before any other work. It starts `dockerd` if needed and confirms it answers. Docker does not persist between sessions.
2. **This repository is the main store and backup for the project.** Every file written for the project is also committed here and pushed:
   - Project docs and finished outputs go in `project/`, under the same file name as in the project (the project's `claude/` prefix is kept as `project/claude/`).
   - Phase outputs go in a folder per phase. Topic pages and question banks (`pNN-tNN-…`) live in `project/pNN/` (for example `project/p02/p02-t01-programs-languages-and-runtimes.html`). Every other phase file (drill pack, cheat sheet, reference, labs, tickets, critiques, interrogations, whiteboards, FinOps, break-fix, exit verification, capstone, and their keys and scripts) lives in `project/pNN/end-of-phase/` (for example `project/p01/end-of-phase/p01-drills.html`). Shared docs (`sa_curriculum.html`, `how_to_study.html`, `volatile_facts.html`, `topic_template.html`) stay at the top of `project/`.
   - The claude.ai project stays flat: phase outputs are uploaded under their bare file name, because pages link to each other by bare file name. So `project/p02/p02-t01-….html` is uploaded as `p02-t01-….html`.
   - Run `python3 tools/check_layout.py` before each commit that adds or moves a project file. To browse the pages locally with working links, run `bash tools/flatten.sh` and open `flat/`.
   - Write the file on disk first, commit and push it, then upload it to the project from disk (`project_write` with `local_path`), never by retyping it.
   - After uploading, check the copies match: SHA-256 of the repo file against the content the project returns.
   - A file that exists only in the project and comes back inline, not as a file, is not copied here by retyping. Ask the owner to attach it, then commit the attached bytes.

## The build log

- `build_log.md` here is the master copy and the only build record (syllabus S14, S16). The project's `build_log.md` is a mirror for reading.
- Never edit an existing entry. Corrections are new entries that give the exact replacement ("old" → "new").
- To add entries: write them to a separate file, each beginning `## YYYY-MM-DD · Output or change · file`, then run
  `python3 tools/append_log.py ENTRIES.md build_log.md`.
  The script refuses to run if any existing byte would change, and prints both SHA-256 hashes.
- Then commit with a message naming the entries, push, and upload `build_log.md` to the project from disk, never by retyping it.

## Scripts

- `tools/append_log.py`: appends entries to the log safely.
- `tools/start_docker.sh`: starts Docker if it is not running; safe to repeat.
- `tools/check_layout.py`: checks that each `pNN-` file is in `pNN/` (topic pages and banks) or `pNN/end-of-phase/` (everything else), and that no two files share a name.
- `tools/flatten.sh`: copies `project/` into one flat `flat/` folder (git-ignored) so links work when browsing locally.
- `tools/wordcount.py`: S5 prose word count for a topic page (rebuilt 15 Dec 2026; reproduces the P01 figures).
- `labs/pNN-tNN/`: each topic page's lab files, captures and builder, so a page can be rebuilt.
- `tools/bankkit/bank.py`: builds a question bank from a question source, using an existing bank as the template (rebuilt 15 Dec 2026).
- Still to be added as they are rebuilt: a shared page builder (P02-T01's is in `labs/p02-t01/build/`), `xcheck.py` (S16 cross-file check), `fix_qbank_links.py`.

## Conventions

British English. Commit messages say what changed and why. No secrets in this repository.
