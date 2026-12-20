# SLASH.md

This file is Slash Code's project memory. It is loaded at the start of EVERY conversation (also after /clear and /compact).
Edit it freely; lines starting with `#` typed in the Slash Code prompt are appended to the Notes section.

@memory/MEMORY.md

<!-- slash:memory-rules -->
## Memory rules (survive /clear, /compact and new sessions)
- Long-term memory lives in `./memory/`. Only the INDEX `memory/MEMORY.md` (imported above) is loaded every time; the individual
  memory files are read on demand.
- BEFORE you research, build or claim anything about earlier work, decisions or how something works: call memory_search with a few
  term variants / synonyms, read ONLY the matching files (read_file) and follow their [[links]]. Facts are often split across several
  files and later files supersede earlier ones ("superseded", "WRONG", "correction"): reconcile them - newest and explicit
  corrections win. Do NOT read every memory file (it costs many tokens): search first, then read only what matches.
- When you learn something durable (a decision, a preference, a gotcha, how something works, an experiment result), save it right
  away with memory_save: one fact per file with name / description / type (user | feedback | project | reference); the tool also adds
  the one-line pointer to memory/MEMORY.md. Update an existing note (same name) instead of duplicating it; remove wrong ones with
  memory_delete.
- If the user says remember / note / from now on / always / never / keep in mind, save it IMMEDIATELY with memory_save. That is THIS
  project's memory in ./memory/ - never tell the user to change any setting, and never just say "I'll remember".
- Temporary files, scratch output, logs, downloads and caches go in `./tmp/` (git-ignored), never in the project root.

## Project overview
- Folder: `eventhub`
- Top-level: README.md, prototype
- Main file types: .md (1), .html (1), .css (1)

## Commands
- (how to build / run / test this project)

## Conventions
- (code style, naming, things to always / never do)

## Notes
