# Skille z huba w projekcie

Kiedy: start nowego projektu albo aktualizacja skilli w istniejącym. Komendy uruchamiaj w katalogu projektu.

## Instalacja

1. Zobacz, co jest dostępne:

   ```
   npx skills add KokkerStar/SkillsHub --list
   ```

2. Zainstaluj wybrane skille dla obu agentów (`--skill` można powtarzać):

   ```
   npx skills add KokkerStar/SkillsHub --skill duet-workflow --skill tdd -a claude-code -a antigravity --copy
   ```

   Gotowe, gdy skille są w `.claude/skills/` (Claude Code) i `.agents/skills/` (Antigravity).

3. Wpisz do `AGENTS.md` projektu, kto i kiedy używa każdego skilla oraz co w nim pomijacie. Kopii skilla nie edytuj.
4. Zapisz w commicie oba katalogi i `skills-lock.json`.

## Aktualizacja

Poprawkę wprowadź najpierw w hubie i zmerguj. Potem w projekcie powtórz krok 2 dla zmienionego skilla i przejrzyj `git diff` przed commitem. Kopie w projekcie są nadpisywane.
