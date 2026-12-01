<div align="center">

# 🎨 Universal Emoji Forge
### Кросс-вендорное восстановление эмодзи, апгрейд до Unicode 18.0+ и сборщик мобильных тем

<p>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/releases">
    <img src="https://img.shields.io/github/downloads/tuannvbg/universal-emoji-forge/total?label=Downloads&style=flat" alt="Downloads"/>
  </a>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/stargazers">
    <img src="https://img.shields.io/github/stars/tuannvbg/universal-emoji-forge?color=green&label=Stars&style=flat" alt="Stars"/>
  </a>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/subscription">
    <img src="https://img.shields.io/github/watchers/tuannvbg/universal-emoji-forge?color=green&label=Watchers&style=flat" alt="Watchers"/>
  </a>
  <a href="https://github.com/tuannvbg/universal-emoji-forge/forks">
    <img src="https://img.shields.io/github/forks/tuannvbg/universal-emoji-forge?label=Forks&style=flat-square" alt="Forks"/>
  </a>
</p>

<p>
  <a href="https://python.org"><img src="https://shields.io" alt="Python"/></a>
  <a href="https://microsoft.com"><img src="https://shields.io" alt="OpenType"/></a>
  <a href="https://unicode.org"><img src="https://shields.io" alt="Unicode"/></a>
  <a href="https://github.io"><img src="https://shields.io" alt="Website"/></a>
</p>

**Читать на других языках:**  
[🇺🇸 English](README.md) | [🇻🇳 Tiếng Việt](README.vi.md) | [🇨🇳 中文](README.zh.md) | 🇷🇺 **Русский**  
🌐 **Интерактивный сайт:** [tuannvbg.github.io/universal-emoji-forge](https://tuannvbg.github.io/universal-emoji-forg) | 📘 **Инженерное руководство:** [🛠️ Инженерные заметки](ENGINEERING_NOTES.ru.md)

</div>

---

## 🌟 Обзор проекта

**Universal Emoji Forge** — это не просто конвертер шрифтов, а полноценная **Студия восстановления и межпоколенческого обновления эмодзи**. Она принимает сторонние `.ttc` / `.ttf` порты эмодзи из сети (такие как **Google Noto 3D**, **Apple iOS**, **Samsung OneUI**, **JoyPixels**, **Twemoji** или **WhatsApp**), восстанавливает недостающие составные лигатуры и флаги, обновляет устаревшие и плотные гибридные шрифты до **Unicode 17.0 и 18.0+** с помощью **Google Noto 3D** при **нулевом приросте GID**, а также собирает готовые к установке пакеты для **Windows 10/11** и **Honor / Huawei MagicOS (`.hwt`)**.

---

## 📸 Демонстрация на реальных устройствах и автоматический аудит HarfBuzz QA

<div align="center">

### 🎨 Полный постер: 261 флаг и Unicode 1.0 – 18.0+ (`2382×1324 px`, `323/323 одноглифовых битмапа`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

| 🖥️ Блокнот Windows 11 (Emoji 1.0 – 18.0+) | 📱 Клавиатура Vikey в Honor MagicOS (`.hwt` без Root) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Полноростовые пары Emoji 12.0 и оптически откалиброванные U17/U18* | *Попиксельно выровненные эмодзи Unicode 18.0 на клавиатуре Vikey* |

| 🔬 Аудит HarfBuzz QA: Windows 11 (`.ttf`) | 🔬 Аудит HarfBuzz QA: Honor MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *Все 258 флагов ISO + GDEF Mark(3) + 32/32 PASS* | *Все 258 флагов ISO + GDEF Mark(3) + 32/32 PASS* |

| 🛡️ Апгрейд без роста GID: Windows 11 Fluent 3D (`COLR + CBDT`) |
| :---: |
| ![Fluent 3D U18+ Slot Recycling Proof](assets/terminal_fluent_u18_proof.png) |
| *Аудит `ttx -l` и `Glyph Budget`: обновление `seguiemj_pc_3d.ttf` (`COLR+CBDT`) до U18.0+ путём переработки `19` внутренних слотов `COLR` (`65 180/65 535` без изменений, свободно `58 273` слота CBDT для U19.0+)* |

</div>

---

## ✨ Ключевые возможности

1. **Кросс-вендорное восстановление `sbix` ➔ `CBDT/CBLC` (`sbix2cbdt_universal_pro.py`):**
   * Транслирует проприетарные конечные автоматы Apple `morx` (AAT) в **7 300+ лигатур OpenType `GSUB`** и объединяет разрозненные таблицы поиска в начало `Lookup 0`.
   * Динамически синтезирует недостающие составные глифы: **34 семейных портрета ZWJ**, **полноростовые пары держащихся за руки Emoji 12.0 и 13.1/14.0**, а также **классические жёлтые и разнотонные пары с поцелуем/сердцем**.
   * Восполняет все **258 флагов ISO 3166-1** (загружая 10 редких территориальных флагов и текстовые символы `♀️`, `♂️`, `⚕️` с локальным кэшированием).
   * Ограничивает `BearingY` по типографическому `ascender` (`85% ppem`) для защиты от обрезки сверху в Windows 11 и фиксирует модификаторы тона кожи (`U+1F3FB..U+1F3FF`) как `Mark (class = 3)` в `GDEF`.
2. **Кросс-вендорный оптический апгрейдер до Unicode 18.0+ (`merge_emoji_font_from_noto.py`):**
   * Автоматически определяет производителя целевого шрифта (`Samsung OneUI`, `Apple Color Emoji`, `Windows 11 Fluent 3D` и др.) и текущий слой Unicode Emoji (`13.0` ➔ `18.0+`).
   * Извлекает из **Google Noto 3D** только отсутствующие глифы и ZWJ-связки Unicode 17.0/18.0+, применяя **оптические профили масштабирования для каждого вендора** для попиксельного слияния с оригинальной графикой.
   * **Переработка слотов `COLR` без увеличения GID:** при обновлении плотных гибридных шрифтов `COLR + CBDT` (таких как Windows 11 `seguiemj_pc_3d.ttf` с `65 180 / 65 535` глифами) динамически перерабатывает неиспользуемые внутренние подкомпоненты `COLR` — добавляя **ноль** новых GID и сохраняя **58 273 свободных слота `CBDT`** для **Unicode 19.0, 20.0+**.
3. **Сборщик тем `.hwt` для Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py`):**
   * Встраивает нормализованные битмапы `CBDT/CBLC`, классы меток `GDEF` и таблицу `cmap Format 14 (UVS)` непосредственно в `DroidSansChinese.ttf` внутри пакета темы `.hwt` — готово к установке **без Root-прав**.
4. **Автоматический аудитор HarfBuzz QA (`forge_studio_pro.py`):**
   * Единый оркестратор студии со встроенным бинарным аудитором `uharfbuzz` + `CBDT`, проверяющий **258 флагов ISO**, **метки кожи `GDEF`** и **32 сложных пограничных случая (Emoji 1.0 – 18.0)** менее чем за `0,5 с`.

---

## 🏗️ Трёхуровневая архитектура

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (Оркестратор и QA)                    │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ Уровень 1                     │ Уровень 2                     │ Уровень 3
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • Исходные .ttc/ttf  │      │ • Автоопределение ОС │      │ • Извлечение шрифта  │
│ • morx -> GSUB       │ ───► │ • U13.0 -> U18.0+    │ ───► │   DroidSansChinese   │
│ • 34 семьи ZWJ       │      │ • Донор Noto 3D      │      │ • Блок GDEF Mark(3)  │
│ • Полноростовые пары │      │ • Оптический масштаб │      │ • VS16 Format 14 UVS │
│ • Все 258 флагов ISO │      │   + ресайклинг COLR  │      │ • Сборка .hwt        │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  Базовый CBDT (109px)         Windows 10/11 U18+            Honor / Huawei .hwt
```
---

## 📁 Структура репозитория

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # Единый трёхуровневый оркестратор студии и аудитор HarfBuzz QA
├── sbix2cbdt_universal_pro.py           # Уровень 1: Конвертер sbix -> 109px CBDT/CBLC и движок morx->GSUB
├── merge_emoji_font_from_noto.py        # Уровень 2: Оптический апгрейдер U17/U18+ и ресайклер слотов COLR
├── merge_emoji_into_honor_font_pro.py   # Уровень 3: Сборщик тем .hwt без Root для Honor / Huawei MagicOS
├── forge_showcase_grid.py               # Генератор обзорных 4K-постеров (261 флаг + U1.0-U18.0+)
├── index.html                           # Интерактивный сайт на 4 языках (GitHub Pages)
├── assets/                              # 4K-постеры, скриншоты с устройств и логи HarfBuzz QA
├── vendor_symbols/                      # Офлайн-кэш фирменных символов и 10 редких флагов ISO
├── ENGINEERING_NOTES.md                 # Инженерное руководство — Английский (English)
├── ENGINEERING_NOTES.vi.md              # Инженерное руководство — Вьетнамский (Tiếng Việt)
├── ENGINEERING_NOTES.zh.md              # Инженерное руководство — Китайский (中文)
├── ENGINEERING_NOTES.ru.md              # Инженерное руководство — Русский
├── README.md                            # Основная документация — Английский (English)
├── README.vi.md                         # Документация — Вьетнамский (Tiếng Việt)
├── README.zh.md                         # Документация — Китайский (中文说明)
├── README.ru.md                         # Документация — Русский
├── LICENSE                              # Лицензия MIT
└── .gitignore
```

---

## ⚙️ Установка и подготовка

Все скрипты автоматически определяют вашу среду (**ПК Windows/Linux** или **Android Termux**) и при первом запуске самостоятельно устанавливают необходимые зависимости Python (`fonttools`, `pillow`, `uharfbuzz`), а также `pngquant`.

```bash
git clone https://github.com
cd universal-emoji-forge
```

### Необходимые входные файлы (доступны в разделе [Releases](https://github.com/tuannvbg/universal-emoji-forge/releases/tag/v1.0.0-build-sources))
* **Исходный шрифт вендора (`.ttc` / `.ttf`):** собранные сообществом порты `sbix` (например, `Noto-3D-192.ttf`, `AppleColorEmoji-HD.ttc`, `oneui.ttc`).
* **Шрифт-донор Unicode 18.0+ (для Уровня 2):** сборка `109px` `CBDT` на базе Google Noto 3D (`Noto-3D-Win11-U18.ttf`).
* **Базовый шаблон темы `.hwt` (для Уровня 3):** любая корректная тема шрифта Honor/Huawei `.hwt`, содержащая `fonts/DroidSansChinese.ttf` (`template.hwt`).

---

## 🚀 Быстрый старт

### 1. Интерактивный режим студии (рекомендуется)
Запустите студию без аргументов, чтобы открыть интерактивный мастер на 4 языках (`English`, `Tiếng Việt`, `中文`, `Русский`):

```bash
python forge_studio_pro.py
```

### 2. Конвейер командной строки (пошаговый запуск 3 уровней)

```bash
# Шаг 1: Конвертация и восстановление Apple/Samsung .ttc в стандартный 109px CBDT
python sbix2cbdt_universal_pro.py AppleColorEmoji-HD.ttc Apple-3D-Base.ttf --lang ru

# Шаг 2: Апгрейд до Unicode 17.0 и 18.0+ с оптической калибровкой и ресайклингом слотов COLR
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang ru

# Шаг 3: Упаковка в тему .hwt без Root для Honor / Huawei MagicOS
python merge_emoji_into_honor_font_pro.py template.hwt Apple-3D-Win11-U18.ttf Apple-3D-Honor-U18.hwt --lang ru

# Шаг 4: Запуск автоматического аудита HarfBuzz shaping и битмапов CBDT
python forge_studio_pro.py --qa Apple-3D-Honor-U18.hwt --lang ru
```

---

## 🔬 Автоматический аудит HarfBuzz QA

Команда `forge_studio_pro.py --qa <file.ttf|file.hwt>` проверяет **100% бинарную и шейпинговую целостность** менее чем за `0,5 с`:
* **`ISO_258_FLAGS`:** проверяет, что все **258 флагов ISO 3166-1** (включая `AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`) отображаются как единый растровый глиф.
* **`GDEF_Skin_Marks`:** проверяет, что все 5 модификаторов тона кожи (`U+1F3FB..U+1F3FF`) зафиксированы как `Mark (3)` для предотвращения разрыва связок в Android Minikin.
* **32 критических пограничных случая (`Emoji 1.0` ➔ `18.0`):** проверка `♀️♂️⚕️`, `💑`, `💏`, `👩‍❤️‍👨`, `🛌..🛌🏿`, семей ZWJ (`👨‍👩‍👧‍👦`), `🕵️‍♀️`, `🏊‍♂️`, `🏌🏻..🏌🏿`, полноростовых пар (`👭🏻`, `👬🏿`, `👩🏽‍🤝‍👨🏻`), `🤽🏿‍♀️`, `  `, `🧑‍🩰`, `  ` и `  🏿`.

---

## 💻 Руководство по установке

* **Windows 11 / 10:**  
  Нажмите правой кнопкой мыши на созданный файл `.ttf` (`Noto-3D-Win11-U18.ttf`, `Apple-3D-Win11-U18.ttf` или `OneUI-3D-Win11-U18.ttf`) → выберите **Установить для всех пользователей** (или укажите имя нового файла шрифта для параметра `"Segoe UI Emoji (TrueType)"` в ветке реестра `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts`), затем перезагрузите ПК или браузер.
* **Honor / Huawei (MagicOS / EMUI — без Root):**  
  Скопируйте созданный файл темы `.hwt` (`Noto-3D-Honor-U18.hwt`) в папку `Внутренняя память/Honor/Themes/` (или `Huawei/Themes/`), откройте стандартное приложение **Темы** → **Я** → **Темы** и нажмите **Применить**.

---

## 🙏 Благодарности и используемые инструменты

Реализация этого проекта стала возможной благодаря следующим библиотекам с открытым исходным кодом, средам разработки, клавиатурам и ИИ-ассистентам:

### 1. Основные библиотеки с открытым исходным кодом и связанные проекты
* **[FontTools](https://github.com/FontTools)** — создан **Юстом ван Россумом (Just van Rossum)** и поддерживается **Бехдадом Эсфахбодом (Behdad Esfahbod)** и командой **Google Fonts**; обеспечивает низкоуровневую работу с бинарными таблицами OpenType/TrueType (`sbix`, `morx`, `CBDT`, `CBLC`, `GSUB`, `GDEF`, `cmap`).
* **[HarfBuzz](https://github.com/harfbuzz) & [https://github.com/harfbuzz/uharfbuzz)** — создан **Бехдадом Эсфахбодом**; движок шейпинга OpenType, используемый для извлечения правил `morx`, автоматического QA-аудита и предпросмотра.
* **[Skia](https://skia.org) & [skia-python](https://github.com/skia-python)** — 2D-графический движок **Google** с открытым исходным кодом (Python-биндинги от **Коты Ямагути**); применяется для рендеринга PNG-сеток высокого разрешения и обзорных 4K-постеров.
* **[pngquant](https://pngquant.org)** — разработан **Корнелем Лесиньским (PorneL)**; компрессор PNG с сохранением полного альфа-канала прозрачности для существенного уменьшения размера таблицы `CBDT`.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — поддерживается **Джеффри А. Кларком (aclark4life)** и сообществом; отвечает за попиксельную обрезку границ (`getbbox`), ресемплинг `LANCZOS` и квантование `FASTOCTREE`.
* **[Google Noto Color Emoji](https://github.com/googlefonts/noto-emoji))** — открытая графика эмодзи Unicode 17.0 и 18.0+ под лицензиями Apache-2.0 / OFL.
* **[tuannvbg/unicode-flags-for-windows](https://github.com/tuannvbg/unicode-flags-for-windows)** и **[tuannvbg/flag-emoji-for-windows-pro](https://github.com/tuannvbg/flag-emoji-for-windows-pro)** — первые два поколения трилогии открытой экосистемы эмодзи `tuannvbg`.

### 2. Среды разработки и методы ввода (ПК и мобильные устройства)
* **ПК Windows:** **Notepad++** (с плагином `MarkdownViewer++` для быстрого редактирования кода и документации) и **UniKey** (стандартный вьетнамский метод ввода).
* **Мобильный Android:** **Termux** и **Pydroid 3** (терминал и нативная среда выполнения Python на смартфоне), а также **Vikey** и **Laban Key** (тестирование ввода и эмодзи-клавиатуры на реальных устройствах Honor MagicOS).

### 3. ИИ-ассистенты и партнёры
* **Google Gemini**, **ByteDance Dola AI**, **Anthropic Claude AI**, **OpenAI ChatGPT**, **xAI Grok** и **Microsoft Copilot** — технические партнёры на всех этапах анализа бинарных таблиц OpenType, оптимизации многопоточного конвейера, архитектурного ревью (вдохновившего прорывную технологию переработки слотов `COLR` без роста GID) и тестирования на реальных устройствах Windows и Android.

---

## 🙌 Авторы
* **Идея, архитектура, тестирование на устройствах и визуальная калибровка:** `tuannvbg`
* **Основная программная реализация:** Google Gemini
