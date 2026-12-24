# PLAN: Skills Hub

## Zakres

Jedno miejsce na reużywalne skille, workflowy i szablony, z którego Dawid instaluje je w kolejnych projektach dla Claude Code i Antigravity.

**Tryb pracy:** solo na Claude od 2026-12-24. Budowniczy (Antigravity) wraca po odnowieniu limitu; Dawid ogłasza powrót, a ten wiersz zmienia się w najbliższym PR.

## Zadania

| Zadanie | Zakres | Status |
| --- | --- | --- |
| [T01](docs/tasks/T01-base-skills.md) | sześć bazowych skilli, szablon przekazania, instalacja w projekcie | `proposed` |
| T02 | `templates/project/`: `AGENTS.md`, `CLAUDE.md`, `PLAN.md`, specyfikacja, szablon PR | pomysł |
| T03 | dalsze skille z projektów (lista w `docs/CATALOG.md`) | pomysł |
| T04 | własny skill `local-first-storage` (IndexedDB, kopia JSON) z wzorców Capital i Learnter | pomysł |
| [T05](docs/tasks/T05-motion-graphics.md) | własny skill `motion-graphics`: animacje i filmy robione kodem | `proposed` |

## Decyzje

Merge PR z T01 przez Dawida oznacza akceptację poniższych.

| Data | Decyzja | Status |
| --- | --- | --- |
| 2026-12-24 | Struktura katalogów według `AGENTS.md` | zaproponowane |
| 2026-12-24 | Szablon przekazania leży w `skills/duet-workflow/`, bo instalacja kopiuje tylko katalog skilla | zaproponowane |
| 2026-12-24 | Skille zewnętrzne bez zmian, z commitem źródła w katalogu | zaproponowane |
