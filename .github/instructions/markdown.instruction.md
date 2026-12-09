---
applyTo: "**/*.md"
---

## Markdown

- Keep prose lines at or below 79 characters, except inside code blocks.
- Use a language identifier for every fenced code block, such as `pycon`,
  `python`, `powershell`, or `json`.
- Document functionality in `docs/`, include runnable `pycon` examples, and
  update `README.md` and `CHANGELOG.md` when functionality changes.
- Use PEP 8 formatting in Python examples and keep them within 79 characters.
- In `pycon` fences, keep two `>>>` lines of spacing between imports and the
  remaining example code, as required by the root `AGENTS.md`.
- Add an ADR in `docs/adr/` when introducing a new concept, technology, or
  library.
