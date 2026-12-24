# T05: Skill `motion-graphics`

**Status:** `proposed`

## Cel

Agent w dowolnym projekcie robi animację według konkretnego wzorca i sprawdza ją na krótkiej próbie, zamiast zgadywać styl.

## Kontekst

- Źródło metody: film [I Gave Claude 7 GitHub Repos](https://www.youtube.com/watch?v=TxjjdO4gG_M).
- Fakty o narzędziach (komendy, licencje) pochodzą z ich repozytoriów i dokumentacji, bo film jest w części nieścisły.
- Zasady: `AGENTS.md`, sekcja „Zasady dla skilli”. Numer T05, bo T02–T04 są zajęte w `PLAN.md`.

## Pliki

`skills/motion-graphics/**`, `docs/CATALOG.md`, `PLAN.md`, `docs/tasks/T05-motion-graphics.md`

## Ograniczenia

- Narzędzia z filmu są tylko wskazane. Ich kod i opisy stylów zostają w ich repozytoriach.
- Zależy od struktury z T01.

## Kryteria akceptacji

- [x] `npx skills add . --list` pokazuje `motion-graphics` obok sześciu skilli bazowych.
- [x] `uv run skills/motion-graphics/scripts/beats.py <utwór> --out beats.json` podaje tempo i klatki uderzeń, a `--cuts` kończy się kodem 1, gdy cięcie nie trafia w uderzenie.
- [ ] Próba na komputerze Dawida: agent z tym skillem robi 10-sekundową animację w Remotion i pokazuje ją do akceptacji.

## Review Focus

- Skill po instalacji nie wskazuje plików, które zostały w hubie.
- Licencje i telemetria narzędzi są podane przed instalacją.
