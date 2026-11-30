<div align="center">

# 🎨 Universal Emoji Forge
<div align="center">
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
</div>
### Кросс-вендорное восстановление эмодзи, оптический апгрейд до Unicode 18.0+ и сборщик мобильных тем

**🌐 Language / Ngôn ngữ / 语言 / Язык:**  
[🇺🇸 English](README.md) | [🇻🇳 Tiếng Việt](README.vi.md) | [🇨🇳 中文 (Chinese)](README.zh.md) | 🇷🇺 **Русский (Russian)**

[![Python](https://shields.io)](https://python.org)
[![OpenType](https://shields.io)](https://microsoft.com)
[![Unicode](https://shields.io)](https://unicode.org)
[![HarfBuzz QA](https://shields.io)](#)
[![Platform](https://shields.io)](#)

**Универсальная студия восстановления и межпоколенческого обновления эмодзи для Windows 10/11 и Android / Honor MagicOS.**  
Преобразует популярные пакеты шрифтов `.ttc`/`.ttf` формата `sbix` из репозиториев GitHub и интернета (**Google Noto 3D**, **Apple iOS**, **Samsung OneUI**, **JoyPixels**, **WhatsApp**) в стандартизированные шрифты `109px` `CBDT/CBLC`, восстанавливает недостающие составные ZWJ-последовательности и все **261 флаг**, оптически обновляет устаревшие шрифты до **Unicode 17.0 и 18.0+** и упаковывает темы без root-прав `.hwt`.

📘 **Инженерные заметки:** [🛠️ Engineering Notes: Технические вызовы и решения](ENGINEERING_NOTES.md)

</div>

---

## 📸 Демонстрация на реальных устройствах и аудит HarfBuzz QA

<div align="center">

### 🎨 Полный постер: 261 флаг и Unicode 1.0 – 18.0+ (`2382×1324 px`, `323/323 единых глифа`)
![Universal Emoji Forge Poster](assets/noto3d_full_poster.png)

</div>

| 🖥️ Блокнот Windows 11 (Emoji 1.0 – 18.0+) | 📱 Клавиатура Vikey в Honor MagicOS (`.hwt` без Root) |
| :---: | :---: |
| ![Windows 11 Showcase](assets/win11_notepad_u18.png) | ![Mobile Vikey Showcase](assets/mobile_vikey_u18.png) |
| *Полноростовые пары Emoji 12.0 и оптически откалиброванные U17/U18* | *Попиксельно выровненные эмодзи Unicode 18.0 на клавиатуре Vikey* |

| 🔬 Аудит QA: Windows 11 (`.ttf`) | 🔬 Аудит QA: Honor MagicOS (`.hwt`) |
| :---: | :---: |
| ![QA Windows 11](assets/terminal_qa_win11.png) | ![QA Honor MagicOS](assets/terminal_qa_honor.png) |
| *Все 258 флагов ISO + GDEF Mark(3) + 32/32 PASS* | *Все 258 флагов ISO + GDEF Mark(3) + 32/32 PASS* |

---

## 🌐 Трилогия экосистемы эмодзи `tuannvbg`

**Universal Emoji Forge** — флагман третьего поколения в связанной линейке открытых проектов для работы с эмодзи:

| Поколение | Репозиторий (Repository) | Основная задача и архитектура |
| :---: | :--- | :--- |
| **1-е поколение** | **[`tuannvbg/unicode-flags-for-windows`](https://github.com)** | Включение полноцветных флагов в Windows 10/11 и **Noto Color Emoji 18.0 (2D-версия)** (`70+ ★`). |
| **2-е поколение** | **[`tuannvbg/flag-emoji-for-windows-pro`](https://github.com)** | Гибридный движок **Windows 11 Fluent 3D `COLRv1` + `CBDT`** (`13.59 МБ`), 3 136 ZWJ-последовательностей и 262 флага. |
| **3-е поколение** | **`tuannvbg/universal-emoji-forge`** *(Этот репо)* | Восстановление `sbix` (**Noto 3D, Apple, Samsung OneUI**), **оптический апгрейд до Unicode 18.0+**, сборка `.hwt` и HarfBuzz QA. |

> **🔗 Сквозной рабочий процесс между репозиториями:** Поскольку векторные шрифты `COLRv1` (Windows 11 Fluent 3D) требуют растеризации через Skia на ПК, вы можете собрать `CBDT`-шрифт в **[`flag-emoji-for-windows-pro`](https://github.com)** и передать его напрямую в **Universal Emoji Forge** (даже на смартфоне в Termux без Skia!) для обновления версии Unicode или упаковки тем `.hwt`.

---

## ✨ Ключевые архитектурные прорывы

1. **Ядро восстановления `sbix` ➔ `109px CBDT/CBLC` (`sbix2cbdt_universal_pro.py`):**
   * Транслирует проприетарные таблицы состояний Apple `morx` (AAT) в **более 7 300 стандартных лигатур OpenType `GSUB`** и объединяет многотабличные `GSUB` Google Noto, полностью устраняя лишние пробелы после `VS16`.
   * Динамически синтезирует отсутствующие в статическом `sbix` композиты: **34 семейных портрета ZWJ**, **полноростовые держащиеся за руки пары Emoji 12.0 и 13.1/14.0** (однотонные и двухтоновые), а также **пары с поцелуем и сердцем** (для всех 5 тонов кожи и стандартного жёлтого цвета).
   * Восполняет все **258 флагов ISO 3166-1 + 3 флага регионов** (всего **261 флаг**), автоматически загружая 10 редких территорий (`AC, BV, CP, DG, EA, HM, MF, SJ, TA, UM`) и текстовые символы (`♀️`, `♂️`, `⚕️`) с отказоустойчивым DoH и изолированным по бренду/версии кэшем.
2. **Кросс-вендорный оптический апгрейдер до Unicode 18.0+ (`merge_emoji_font_from_noto.py`):**
   * Автоматически определяет бренд целевого шрифта (`Samsung OneUI`, `Apple Color Emoji`, `JoyPixels` и др.) и текущий слой версии Unicode Emoji (`13.0` ➔ `18.0+`).
   * Применяет **индивидуальные профили масштабирования (`VENDOR_SCALE_PROFILES`)** (`Samsung OneUI: 99% масштаб / сдвиг -3px` против `Apple Color Emoji: 95% масштаб / сдвиг -2px`) с ограничением `BearingY` (`max_asc = 85% ppem`), благодаря чему новые глифы U17/U18 попиксельно совпадают с оригиналом без обрезки верхнего края.
3. **Сборщик тем `.hwt` для Honor / Huawei MagicOS (`merge_emoji_into_honor_font_pro.py`):**
   * Встраивает битмапы `109px` `CBDT/CBLC`, синхронизирует `VS16` в **`cmap` Format 14 (UVS)**, удаляет стрелки и тире (`FALLBACK_CHARS`) для сохранения чёткого системного текста и фиксирует все 5 модификаторов тона кожи (`U+1F3FB..U+1F3FF`) как **`Mark (class = 3)`** в `GDEF`, предотвращая разрыв последовательностей движком Android Minikin.
4. **Автоматический QA-аудитор HarfBuzz и 4K-рендерер превью (`forge_studio_pro.py` & `forge_showcase_grid.py`):**
   * Встроенный бинарный аудитор `uharfbuzz` + `CBDT` проверяет **258/258 флагов ISO**, **метки тонов кожи в `GDEF`** и **32 критических пограничных случая (Emoji 1.0 – 18.0+)** за `< 0,5 с` в паре с генератором 4K-постеров на базе `HarfBuzz + Skia`.
---

## 🏗️ Трёхуровневая архитектура

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                   forge_studio_pro.py (Оркестратор и QA-аудит)              │
└──────┬───────────────────────────────┬───────────────────────────────┬──────┘
       │ Уровень 1 (Tier 1)            │ Уровень 2 (Tier 2)            │ Уровень 3 (Tier 3)
       ▼                               ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
│ sbix2cbdt_universal  │      │ merge_emoji_font_    │      │ merge_emoji_into_    │
│ _pro.py              │      │ from_noto.py         │      │ honor_font_pro.py    │
├──────────────────────┤      ├──────────────────────┤      ├──────────────────────┤
│ • Пакеты .ttc/.ttf   │      │ • Автоопределение    │      │ • Извлечение         │
│ • morx -> GSUB       │ ───► │ • U13.0 -> U18.0+    │ ───► │   DroidSansChinese   │
│ • 34 семьи ZWJ       │      │ • Донор Noto 3D      │      │ • GDEF Mark(3) Lock  │
│ • Полноростовые пары │      │ • Оптическая подгонка│      │ • VS16 Format 14 UVS │
│ • Все 261 флаг       │      │   под бренд (109px)  │      │ • Сборка .hwt        │
└──────────────────────┘      └──────────────────────┘      └──────────────────────┘
           │                             │                             │
           ▼                             ▼                             ▼
  Базовый CBDT (109px)         Windows 10/11 U18+            Honor / Huawei .hwt
```

---

## 📁 Структура репозитория

```text
universal-emoji-forge/
├── forge_studio_pro.py                  # Трёхуровневый оркестратор и HarfBuzz QA-аудитор
├── sbix2cbdt_universal_pro.py           # Уровень 1: Конвертер sbix -> 109px CBDT/CBLC и morx->GSUB
├── merge_emoji_font_from_noto.py        # Уровень 2: Кросс-вендорный апгрейдер Unicode 17.0 и 18.0+
├── merge_emoji_into_honor_font_pro.py   # Уровень 3: Упаковщик тем .hwt для Honor / Huawei MagicOS
├── forge_showcase_grid.py               # Генератор 4K-сеток и постеров HarfBuzz + Skia (.ttf и .hwt)
├── vendor_symbols/apple/                # Базовые офлайн-символы iOS (2640, 2642, 2695)
├── assets/                              # Скриншоты с реальных устройств, отчёты QA и 4K-постер
├── ENGINEERING_NOTES.md                 # Инженерные заметки на 4 языках (EN/VI/ZH/RU)
├── README.md                            # Документация на английском (English)
├── README.vi.md                         # Документация на вьетнамском (Tiếng Việt)
├── README.zh.md                         # Документация на китайском (中文说明)
├── README.ru.md                         # Документация на русском языке
├── LICENSE                              # Лицензия MIT + Уведомление об авторских правах на шрифты
└── .gitignore
```

---

## 🚀 Быстрый старт и использование CLI

Все скрипты автоматически определяют платформу (**ПК Windows / Linux** или **Android Termux**) и при первом запуске самостоятельно устанавливают необходимые Python-библиотеки (`fonttools`, `pillow`, `uharfbuzz`, `skia-python`) и оптимизатор изображений `pngquant`.

### 1. Интерактивный мастер студии (рекомендуется — 4 языка)
```bash
python forge_studio_pro.py
```

### 2. Полный трёхуровневый конвейер CLI и QA-аудит
```bash
# Шаг 1: Конвертация и восстановление исходного шрифта (.ttc / .ttf) в стандарт 109px CBDT
python sbix2cbdt_universal_pro.py Noto-3D-192.ttf Noto-3D-Win11-U18.ttf --lang ru

# Шаг 2: Оптический апгрейд старых шрифтов Apple / Samsung до Unicode 17.0 и 18.0+
python merge_emoji_font_from_noto.py Apple-3D-Base.ttf Noto-3D-Win11-U18.ttf Apple-3D-Win11-U18.ttf --lang ru

# Шаг 3: Упаковка в тему .hwt без root-прав для Honor / Huawei MagicOS
python merge_emoji_into_honor_font_pro.py template.hwt Noto-3D-Win11-U18.ttf Noto-3D-Honor-U18.hwt --lang ru

# Шаг 4: Автоматический QA-аудит HarfBuzz и битмапов CBDT (для Windows .ttf и .hwt)
python forge_studio_pro.py --qa Noto-3D-Win11-U18.ttf --lang ru
python forge_studio_pro.py --qa Noto-3D-Honor-U18.hwt --lang ru

# Шаг 5: Рендеринг 4K PNG-постера (261 флаг + сложные ZWJ + U17/U18+)
python forge_showcase_grid.py Noto-3D-Win11-U18.ttf assets/noto3d_full_poster.png --tier poster --lang ru
```

---

## 💻 Установка

* **Windows 11 / 10:**  
  Нажмите правой кнопкой мыши на созданный `.ttf`-файл (`Noto-3D-Win11-U18.ttf`, `Apple-3D-Win11-U18.ttf` или `OneUI-3D-Win11-U18.ttf`) → **Установить для всех пользователей (Install for all users)** (или укажите имя файла в реестре `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` для `"Segoe UI Emoji (TrueType)"`) и перезагрузите ПК или браузер.
* **Honor / Huawei (MagicOS / EMUI — без Root-прав):**  
  Скопируйте созданный `.hwt`-файл (`Noto-3D-Honor-U18.hwt`) в папку `Внутренняя память/Honor/Themes/` (или `Huawei/Themes/`), откройте приложение **Темы** → **Я** → **Темы** и нажмите **Применить**.

---

## 🙏 Благодарности и используемые инструменты

Этот проект стал возможен благодаря следующим библиотекам с открытым исходным кодом, средам разработки, методам ввода и ИИ-ассистентам:

### 1. Основные библиотеки и открытые проекты
* **[FontTools](https://github.com)** — создан **Юстом ван Россумом (Just van Rossum)**, поддерживается **Бехдадом Эсфахбодом (Behdad Esfahbod)** и командой **Google Fonts**; используется для бинарной работы с таблицами OpenType/TrueType (`sbix`, `morx`, `CBDT`, `CBLC`, `GSUB`, `GDEF`, `cmap`).
* **[HarfBuzz](https://github.io) & [uHarfBuzz](https://github.com)** — создан **Бехдадом Эсфахбодом**; движок шейпинга текста OpenType для зондирования `morx`, автоматического QA-аудита и рендеринга превью.
* **[Skia](https://skia.org) & [skia-python](https://github.com)** — 2D-графический движок от **Google** (Python-биндинги от **Коты Ямагути**); используется для генерации PNG-сеток и постеров высокого разрешения.
* **[pngquant](https://pngquant.org)** — создан **Корнелем Лесиньским (PorneL)**; компрессор PNG, значительно уменьшающий размер таблицы `CBDT` при сохранении прозрачности.
* **[Pillow (PIL Fork)](https://python-pillow.org)** — поддерживается **Джеффри Кларком (aclark4life)** и сообществом; используется для попиксельной обрезки границ (`getbbox`), ресемплинга `LANCZOS` и квантования `FASTOCTREE`.
* **[Google Noto Color Emoji](https://github.com)** — открытая графика Unicode 17.0 и 18.0+ под лицензией Apache-2.0 / OFL.
* **[tuannvbg/unicode-flags-for-windows](https://github.com)** и **[tuannvbg/flag-emoji-for-windows-pro](https://github.com)** — предыдущие поколения в трилогии открытых проектов `tuannvbg`.

### 2. Среды разработки и клавиатуры (ПК и мобильные устройства)
* **ПК Windows:** **Notepad++** (с плагином `MarkdownViewer++` для быстрого редактирования кода и документации) и **UniKey** (стандартный метод ввода вьетнамского языка).
* **Мобильный Android:** **Termux** и **Pydroid 3** (терминал и среда выполнения Python на смартфоне), а также **Vikey** и **Laban Key** (ввод текста и тестирование клавиатуры эмодзи на Honor MagicOS).

### 3. ИИ-ассистенты
* **Google Gemini**, **xAI Grok**, **OpenAI ChatGPT**, **ByteDance Dola AI** и **Microsoft Copilot** — надёжные помощники при анализе бинарных структур OpenType, оптимизации многопоточных конвейеров и кроссплатформенном тестировании на Windows и Android.
