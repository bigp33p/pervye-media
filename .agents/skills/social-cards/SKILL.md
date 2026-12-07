---
name: social-cards
description: Рендеринг серий карточек (1080x1080) и инфографик (1080x1350) из HTML/CSS в PNG через Playwright по брендбуку Движения Первых.
---

# Генерация карточек и инфографики для соцсетей

## Порядок работы
1. Сверстать HTML-файл (например, `cards.html`), подключив шрифты `Unbounded` и `Golos Text`, цвета из `styles/brand-tokens.css` и логотипы из `assets/` (`logo_short_red.png`, `logo_short_white.png`).
2. Каждому слайду задать `id="card-1"`, `id="card-2"` и т.д., фиксированный размер `1080×1080` px (карусель) или `1080×1350` px (одиночная инфографика).
3. Отрендерить PNG с помощью `scripts/render_cards.py`:
   ```powershell
   uv run --with playwright python scripts/render_cards.py cards.html out_dir --count 5
   ```
4. Обязательно проверить каждый сгенерированный PNG через `read_file` на отсутствие обрезания текста, наложений и корректность логотипа.
