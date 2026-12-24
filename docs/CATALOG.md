# Katalog skilli

Status: `w repo` (jest w `skills/`), `do przeniesienia` (jest w innym projekcie Dawida), `kandydat` (nigdzie u nas nie ma). Stan sprawdzony 2026-12-24.

## Bazowe

| Skill | Po co | Źródło i wersja do przyjęcia | Status |
| --- | --- | --- | --- |
| `duet-workflow` | role, cykl zadania, pakiet przekazania | własny; to jest wersja źródłowa | w repo |
| `writing-for-agents` | teksty czytane przez agenta | `mattpocock/skills` @ `688f28b`, MIT | w repo |
| `writing-plans` | plan zadania wieloetapowego | `obra/superpowers` @ `522986d`, MIT | w repo |
| `handoff` | przekazanie pracy nowej sesji | `mattpocock/skills` @ `688f28b`, MIT | w repo |
| `tdd` | najpierw test, potem kod | `mattpocock/skills` @ `688f28b`, MIT | w repo |
| `find-skills` | szukanie skilli | `vercel-labs/skills` @ `cf40f6e`, MIT | w repo |

## Własne

| Skill | Po co | Źródło i wersja do przyjęcia | Status |
| --- | --- | --- | --- |
| `motion-graphics` | animacje i filmy robione kodem, dobór narzędzi | własny; na podstawie filmu [I Gave Claude 7 GitHub Repos](https://www.youtube.com/watch?v=TxjjdO4gG_M) (Cash Kali) i dokumentacji narzędzi | w repo |

## Dalsze z projektów

| Skill | Po co | Źródło i wersja do przyjęcia | Status |
| --- | --- | --- | --- |
| `vitest` | składnia testów i atrapy | `antfu/skills` @ `33347c7`, MIT; dziś w Cases | do przeniesienia |
| `frontend-design` | wygląd nowych widoków | `anthropics/skills` @ `719bc4d`, licencja w pliku skilla | do przeniesienia |
| `web-design-guidelines` | przegląd UI, formularzy i dostępności | `vercel-labs/agent-skills` @ `18e8440`; MIT według README repo | do przeniesienia |
| `vercel-react-best-practices` | reguły Reacta | `vercel-labs/agent-skills` @ `18e8440`, MIT | do przeniesienia |

## Braki i kandydaci

| Potrzeba | Kandydat | Ocena |
| --- | --- | --- |
| Przegląd kodu | `code-review` z `mattpocock/skills` | sprawdza zgodność ze standardami repo i ze specyfikacją; używa równoległych subagentów, do sprawdzenia w Antigravity |
| Dostępność | `accessibility` z `addyosmani/web-quality-skills`, MIT | WCAG 2.2; sprawdzić, ile powtarza po `web-design-guidelines` |
| Testy w przeglądarce | `webapp-testing` z `anthropics/skills` | wymaga Pythona i Playwright; dwa audyty na skills.sh z ostrzeżeniem |
| IndexedDB i kopia JSON | własny `local-first-storage` | gotowe skille są mało popularne; wzorce są w `Capital/src/storage/` i `Learnter/src/storage/` |
