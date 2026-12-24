# T01: Bazowe skille i pakiet przekazania

**Status:** `proposed`

## Cel

Hub zawiera sześć bazowych skilli w jednej, ustalonej wersji i można je z niego zainstalować w projekcie dla Claude Code i Antigravity.

## Kontekst

- Lista skilli, źródła i commity: `docs/CATALOG.md`, sekcja „Bazowe”.
- Zasady: `AGENTS.md`, sekcja „Zasady dla skilli”.
- Kopie w projektach rozjechały się: `duet-workflow`, `handoff`, `find-skills`, `writing-plans` i `tdd` mają po dwie różne wersje `SKILL.md`.

## Kroki

1. Dodaj pliki startowe: `AGENTS.md`, `CLAUDE.md`, `PLAN.md`, `docs/CATALOG.md`, `.gitattributes`.
2. Skopiuj pięć skilli zewnętrznych 1:1 z commitów podanych w katalogu, każdy z plikiem licencji źródła.
3. Skopiuj `duet-workflow` z Learntera. Przenieś format pakietu przekazania z `SKILL.md` do `templates/handoff.md` w katalogu tego skilla i zostaw w `SKILL.md` wskaźnik mówiący, kiedy go otworzyć.
4. Napisz `workflows/use-in-project.md`: instalacja skilli z huba w projekcie i ich aktualizacja.
5. Zmień w katalogu status sześciu skilli na `w repo`.

## Pliki

`AGENTS.md`, `CLAUDE.md`, `PLAN.md`, `.gitattributes`, `docs/CATALOG.md`, `docs/tasks/T01-base-skills.md`, `workflows/use-in-project.md`, `skills/{duet-workflow,writing-for-agents,writing-plans,handoff,tdd,find-skills}/**`

## Ograniczenia

- Poza zakresem: pozostałe skille z katalogu, `templates/project/`, zmiany w innych repozytoriach i w skillach konta.
- Treść skilli zewnętrznych zostaje bez zmian.

## Kryteria akceptacji

- [ ] `npx skills add . --list` w katalogu repo pokazuje dokładnie sześć skilli z sekcji „Bazowe”.
- [ ] W pustym katalogu `npx skills add <ścieżka-do-huba> --skill "*" -a claude-code -a antigravity --copy -y` tworzy po sześć skilli w `.claude/skills/` i `.agents/skills/`.
- [ ] `diff -r` każdego skilla zewnętrznego z commitem źródłowym pokazuje najwyżej dodany plik licencji.
- [ ] Format pakietu przekazania występuje w repo raz: `skills/duet-workflow/templates/handoff.md`.
- [ ] Zainstalowana kopia `duet-workflow` zawiera `templates/handoff.md`.

## Review Focus

- Skill po instalacji nie wskazuje plików, które zostały w hubie.
- Opis `duet-workflow` nadal wymienia sytuacje, w których trzeba go użyć.
