# war-of-the-ring-skill

Claude skill for **War of the Ring, 2nd Edition** (German rulebook, *Der Ringkrieg*).

Areas: rules questions · quick reference (Spielhilfe) · guided full round (Phases 1–6, 2–4 players) · step-by-step setup.

## Layout
- `skill/` – catalog, rules register, exporters, checks (`check_all.sh`), generated data (`data/`) and widgets (`widgets/`)
- `sym/ocr/t<n>.txt` – corrected OCR text of rulebook pages 1–48 (basis for all rule citations)
- `Der_Ringkrieg_Regelheft_2Ed.md` – the same pages combined into one file
- `symbols/` – action-die symbols (high resolution)
- `sym/symbols_old/` – earlier low-resolution symbol crops

Scripts currently use absolute paths (`/home/claude/skill`, `/home/claude/sym/ocr`).

## Status
Work in progress. Not yet packaged as `.skill`.
Rule text, card texts and images © Ares Games / Sophisticated Games; publication pending permission.
