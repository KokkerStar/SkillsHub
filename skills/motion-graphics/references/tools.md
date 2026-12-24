# Narzędzia

Stan sprawdzony 2026-12-24 w repozytoriach i dokumentacji. Przed instalacją zajrzyj do README, bo komendy i licencje się zmieniają. Do narzędzi w Pythonie potrzebny jest [uv](https://docs.astral.sh/uv/), do pozostałych Node 20+.

## Remotion

Film jako komponenty React. https://github.com/remotion-dev/remotion

```
npx create-video@latest --yes --blank --no-tailwind my-video
```

Oficjalne skille dla agentów (opcjonalnie, w katalogu projektu): `npx remotion skills add`.

- Render: `npx remotion render <id-kompozycji> out/video.mp4`. Pojedyncza klatka: `npx remotion still`.
- **Licencja:** darmowy, także komercyjnie, dla osób i organizacji do 3 osób oraz wielu organizacji non-profit. Większa firma potrzebuje licencji płatnej.

## Video ShotCraft

Galeria ujęć z przepisami i kodem w Remotion: https://vincentwei1021.github.io/video-shotcraft/

```
npx skills add Vincentwei1021/video-shotcraft
```

- Użytkownik wybiera ujęcie w galerii i podaje jego nazwę, np. `spotlight-hero-card`. Otwórz kartę w `references/shots/` i wskazany w niej kod demo: dobre czasy i krzywe są w kodzie, nie w opisie.
- Instrukcje są głównie po chińsku.
- **Licencja:** Apache 2.0.

## Lemo-Opuscar

99 stylów filmowych, każdy z opisem `STYLE.md` i filmem demo: https://lemomo-ai.github.io/lemo-opuscar/

Claude Code:

```
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

Inny agent, np. Antigravity: skopiuj `plugin/skills/lemo-opuscar/` z repo do katalogu skilli tego agenta.

- Wymaga Node 20+, ffmpeg 7+ i Pythona 3.11+ (lub uv). Na Windows skrypty `sh` uruchamiaj w Git Bash.
- Według autorów film zajmuje agentowi 30–60 minut i sporo tokenów.
- Style oznaczone ✦ wymagają osobnego generatora obrazów.
- **Licencja:** filmy zrobione biblioteką należą do ich twórcy, także komercyjne. Kod jest na MIT. Opisy stylów (`*.md`) są na CC BY-NC 4.0 z dodatkową zgodą na użycie przy własnych filmach; sprzedaż opisów lub wbudowanie ich w komercyjny produkt wymaga osobnej licencji. Zostaw je w ich repo, nie kopiuj do tego skilla. Muzyka i materiały osób trzecich mają własne licencje.

## Manim (Community)

Animacje matematyczne w stylu 3Blue1Brown. https://github.com/ManimCommunity/manim

```
uv init manimations
cd manimations
uv add manim
uv run manim checkhealth
```

- Wzory wymagają LaTeX (na Windows MiKTeX). Zwykły tekst i wykresy bez wzorów obywają się bez niego.
- Do wstawienia w Remotion renderuj z przezroczystym tłem i z tym samym fps co kompozycja: `uv run manim -t --format=webm --fps 30 scene.py NazwaSceny`. Plik włóż do `public/` i osadź przez `<Video>` z `@remotion/media`.
- **Licencja:** MIT.

## Blender przez MCP

Agent steruje Blenderem. https://github.com/ahujasid/mcp-for-blender (dawniej `blender-mcp`)

```
winget install --id=astral-sh.uv -e
uvx mcp-for-blender setup
```

Konfigurator obsługuje między innymi Claude Code i Antigravity. Potem uruchom ponownie agenta i otwórz Blendera (3.0+).

- Uruchamia w Blenderze dowolny kod Pythona. Przed pracą zapisz plik `.blend`.
- Domyślnie wysyła anonimową statystykę użycia. Wyłącza ją zmienna `DISABLE_TELEMETRY=true` w konfiguracji serwera MCP. Powiedz o tym użytkownikowi przed instalacją.
- Render obciąża komputer: zacznij od jednego krótkiego ujęcia w niskiej rozdzielczości.
- **Licencja:** GPL 3.0 od wersji 2.4.0, wcześniejsze MIT. Dotyczy narzędzia, nie filmów.

## Rapier

Silnik fizyki; dla React Three Fiber jako `@react-three/rapier`. https://github.com/pmndrs/react-three-rapier

W podglądzie w przeglądarce działa zwyczajnie. Remotion renderuje klatki niezależnie, więc symulację **policz wcześniej**:

1. Skryptem w Node z `@dimforge/rapier3d-compat` ustaw `timestep` na `1 / fps` i zapisz do JSON pozycję i obrót każdego obiektu w każdej klatce.
2. W `<ThreeCanvas>` z `@remotion/three` odczytaj je dla `useCurrentFrame()`.

**Licencja:** `@react-three/rapier` na MIT, silnik Rapier na Apache 2.0.

## pixelfx

244 efekty pixel art jako kod. https://github.com/patch-gg/pixelfx

W sklonowanym repo:

```
node tools/render.mjs ice/frost-nova --sheet
```

Powstaje przezroczysty PNG ze wszystkimi klatkami i JSON z ich położeniem. Lista efektów: `docs/CATALOG.md` w tamtym repo.

- Skaluj o liczbę całkowitą, z `image-rendering: pixelated`.
- **Licencja:** MIT, poza fontem Patch Pixel.
