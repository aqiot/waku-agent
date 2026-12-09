# waku-agent

**Your own AI assistant. On your laptop. In code you can read in an afternoon.**

Meet **Waku** — a local-first personal assistant that shows the four pillars behind every
serious agent: **Harness · Loop · Memory · Eval/LLM-Ops**. No frameworks hiding the good parts.
Built for [Sean's AI Stories](https://www.youtube.com/@SeanAIStories).

- **Local-first.** Your memory is one SQLite file. Open it. Read it. It's yours.
- **Memory is the hero.** Semantic + episodic + procedural — with a gate that decides *whether*
  to remember, and a pass that decides *what* to keep.
- **The loop is ~110 lines** of plain Python. Step through it.
- **Watch it think.** A local dashboard lights up every message as it flows through the harness.
- **Eval built in.** Deterministic tests *and* LLM-as-judge, side by side, with a release gate.

---

## Оригинальный проект (reference)

Этот репозиторий — форк и практическое исследование оригинального
**[waku-agent](https://github.com/ShenSeanChen/waku-agent)** от
[Sean's AI Stories](https://www.youtube.com/@SeanAIStories). Вся архитектура —
harness, agent loop, три столпа памяти, eval-ы и дашборд — придумана и реализована
автором оригинала; здесь она разбирается и дорабатывается на практике.

- **Оригинальный репозиторий:** [ShenSeanChen/waku-agent](https://github.com/ShenSeanChen/waku-agent)
- **Видео-разбор кода (20 мин):** [You Can Build Your Own Local AI Agent](https://www.youtube.com/watch?v=rvRyBhILrls&list=PLE9hy4A7ZTmpGq7GHf5tgGFWh2277AeDR&index=42)
- **YouTube-канал автора:** [Sean's AI Stories](https://www.youtube.com/@SeanAIStories)

Что добавлено в этом форке: русскоязычные README и интерфейс дашборда,
дополнительные chat-case eval-ы, правки retrieval gate для reasoning-моделей
и обзор агентных open-source репозиториев
([docs/research-agentic-repos.md](docs/research-agentic-repos.md)).

---

![waku-agent architecture — the whiteboard](docs/architecture-whiteboard.png)

> The system-design whiteboard from the [Sean's AI Stories](https://www.youtube.com/@SeanAIStories)
> series. For the **code-accurate** version (every box → a file it maps to), see
> [Схема соответствует коду](#схема-соответствует-коду) below.
>
> **▶ Watch the 20-min code walkthrough:** [You Can Build Your Own Local AI Agent](https://www.youtube.com/watch?v=rvRyBhILrls&list=PLE9hy4A7ZTmpGq7GHf5tgGFWh2277AeDR&index=42) — every part of this repo, live: the loop, the memory pillars, the evals, the Telegram gateway, and the "Waku Waku" voice wake word.
>
> ---

## Быстрый старт

```bash
git clone https://github.com/aqiot/waku-agent && cd waku-agent
uv venv && uv pip install -e .          # создаём окружение и ставим команду `waku`
cp .env.example .env                    # выбираем провайдера, вставляем ОДИН ключ
uv run waku                             # общаемся с Waku в терминале
uv run waku dashboard                   # …или дашборд в браузере → localhost:7777
```

`uv run waku …` **не требует активации venv**. Три способа запуска:

| Команда | Когда |
|---|---|
| `uv run waku dashboard` | быстрый старт, нулевая активация (рекомендуется) |
| `source .venv/bin/activate` → `waku dashboard` | активировать один раз — дальше просто `waku` всю сессию |
| `uv tool install .` → `waku dashboard` | установить `waku` **глобально**, навсегда |

`waku` и `waku dashboard` — две двери в **одного и того же** Waku. Дашборд — это крошечный
веб-сервер на *вашей* машине: чат в браузере, а ход выполняет тот же процесс. Ничего не
покидает ноутбук. Задайте `TELEGRAM_BOT_TOKEN` — и запустится ещё и ваш бот. (Команда
`make dashboard` тоже работает.)

**Теперь попробуйте.** *"Запомни, что Саша предпочитает встречи по утрам."* Выйдите.
Перезапустите. *"Назначь созвон с Сашей в пятницу."* → он помнит и бронирует 9:00.
Ваша память — один файл: `.waku/state.db`.

**Используйте модель, за которую уже платите.** Anthropic (по умолчанию), OpenAI, Gemini,
DeepSeek, Kimi, GLM или OpenRouter (один ключ — сотни hosted-моделей): задайте
`WAKU_PROVIDER=`, вставьте ключ — готово. В loop один диалект — форма
сообщений Anthropic. [Адаптер](waku/loop/models.py) переводит его в openai
wire format для OpenAI, Gemini, DeepSeek и OpenRouter; Anthropic, Kimi и GLM
идут нативным форматом.

## Смотрите, как работает harness — дашборд

```bash
waku dashboard          # поднимает локальный сервер → http://localhost:7777
```

Маленький веб-сервер, которым владеете вы (`127.0.0.1`, без облака). Браузер — только UI;
каждый ход выполняет тот же процесс. Это самый быстрый способ *понять* систему.

На каждой вкладке есть панель чата. Печатайте или **говорите** — и смотрите, как сообщение
идёт через harness на диаграмме «Обзор»: загорается gate → loop вызывает инструмент →
приходит ответ → обновляется память. Фронтенд — просто статические файлы. Без сборки.

Каждая вкладка — один столп, привязанный к реальным файлам:

| Вкладка | Что вы видите |
|---|---|
| **Обзор** | стоимость, задержку, разбивку skip/retrieve у gate, кликабельную карту архитектуры |
| **Gateway** | один разговор по всем каналам, каждое сообщение помечено источником (dashboard / telegram / voice / cli) |
| **Loop** | каждый ход с решением gate, вызовами инструментов, токенами и стоимостью |
| **Память** | подвкладки по столпам — семантические факты, эпизоды, редактируемые навыки + SOUL, консолидация |
| **Инструменты** | доступные агенту инструменты (сгруппированы по происхождению), их результаты и MCP-коннекторы |
| **База данных** | живой браузер SQLite: вкладки по таблицам, схема и read-only SQL-консоль поверх `state.db` |
| **Ops** | вердикт eval + история, решения gate, самые медленные ходы и встроенные JSONL-трейсы |

Сайдбар и панель чата растягиваются мышью и скрываются, а в чате есть *Новый чат* +
история, как в любом мессенджере.

## Что попробовать (каждый пример показывает один столп)

Введите это в панель чата (или в `make run`) и смотрите, как загорается дашборд:

| Попробуйте | Что показывает | Где смотреть |
|---|---|---|
| *"Назначь игру в теннис с Сашей в эту субботу в 8 утра"* | Loop вызывает инструмент (`create_event`) | блок **LOOP** пульсирует; вкладка **Loop** показывает `iter 2` |
| *"Что у меня сегодня в календаре?"* | чтение календаря (`list_events`) | отвечает из `state.db`, без выдуманных событий |
| *"Когда я плаваю с Сергеем?"*, затем *"сколько будет 12 × 8?"* | **retrieval gate** — retrieve vs skip | шкала gate в «Обзоре»; **Ops** показывает решение по каждому ходу |
| *"Запомни, что Саша предпочитает вечерние игры"* | память управляет сама собой (`save_note`) | **Память ▸ Семантическая** получает факт; `MEMORY.md` обновляется |
| *"Найди оставшиеся матчи чемпионата мира и добавь каждый в мой календарь"* | **инженерия multi-tool loop** | вкладка **Loop** показывает `iter 8`: `search_web` × N → `create_event` × N |
| чат из `make run` **и** из браузера | один мозг, много gateway | вкладка **Gateway** помечает каждое сообщение `cli` / `dashboard` |

**Гвоздь программы** — пример с чемпионатом мира. За один ход Waku несколько раз ищет в
вебе, рассуждает над результатами и бронирует каждый оставшийся матч — **8 итераций
loop**, вживую. Нужен бесплатный `TAVILY_API_KEY` (вставьте в **Настройки**). Смотрите,
как блок **LOOP** пульсирует на каждом цикле. Это loop-инженерия, записанная на ленту.

## Чем это отличается от ChatGPT / Claude Desktop?

Те — продукты, которыми вы *пользуетесь*. Это — кодовая база, которой вы *владеете*: loop,
схема памяти, gate, eval-harness — всё ваше, читайте и меняйте. Поймёте этот репозиторий —
поймёте, что продукты делают под капотом.

По сравнению с крупными open-source ассистентами (OpenClaw, Hermes)? Та же архитектура,
в 100 раз меньше кода. Продукты против читаемого чертежа.

## Схема соответствует коду

Эта диаграмма рендерится прямо из README (это текст [Mermaid](https://mermaid.js.org/),
а не картинка — правьте её в PR):

```mermaid
flowchart LR
  GW["Gateway<br/>cli · telegram · voice · dashboard"] --> WM["Рабочая память<br/>SOUL.md + память + история"]
  WM --> LLM
  subgraph LOOP["Loop — loop/agent.py"]
    LLM["LLM"] -->|вызов инструмента| TOOLS["Инструменты<br/>create_event · list_events<br/>search_web · save_note · …"]
    TOOLS -->|результат| LLM
  end
  LLM -->|ответ| REPLY["Ответ"] --> GW
  GATE{{"Retrieval gate<br/>нужна ли память в этом ходу?"}} -. только если нужно .-> WM
  MEM[("Память — state.db<br/>SQLite + FTS5<br/>семантическая · эпизодическая · процедурная")] --> GATE
  REPLY -. сохранение чата .-> MEM
  MEM -->|каждые N чатов| CONS["Консолидация → факты"] --> MEM
  REPLY --> OPS["LLM Ops<br/>trace → eval → gate → release"]
  OPS -. улучшенный промпт/конфиг .-> WM
  WM -.- WATERMARK["waku-agent · Sean's AI Stories · @ShenSeanChen"]:::wm
  classDef wm fill:none,stroke:none,color:#9aa0aa,font-size:11px;
```

> _Архитектура **waku-agent** — создана на [Sean's AI Stories](https://www.youtube.com/@SeanAIStories)
> ([@ShenSeanChen](https://github.com/ShenSeanChen)). Код под MIT; **эта диаграмма — под лицензией CC BY-NC-SA 4.0** —
> используйте её с указанием канала, не для коммерческой перепродажи._

Каждый блок — один модуль (полная версия со всеми путями к файлам:
[docs/architecture.md](docs/architecture.md)):

| Блок на схеме | Модуль |
|---|---|
| Gateway Interface (CLI / voice / Telegram / web) | [`waku/gateway/`](waku/gateway) |
| Ephemeral Agent Run → Working Memory | [`waku/runtime/session.py`](waku/runtime/session.py) |
| Loop (LLM ↔ инструменты, ограничители выхода) | [`waku/loop/agent.py`](waku/loop/agent.py) |
| Agentic Tools (schedule / note / message) | [`waku/tools/`](waku/tools) |
| Процедурная память (SKILL.md, «как действовать») | [`waku/memory/procedural/`](waku/memory/procedural) + [`skills/`](skills) |
| Семантическая память (устойчивые факты, профиль) | [`waku/memory/semantic/`](waku/memory/semantic) |
| Эпизодическая память (датированные события, прошлые чаты) | [`waku/memory/episodic/`](waku/memory/episodic) |
| Gate «а нужно ли вообще retrieve?» | [`waku/memory/retrieval_gate.py`](waku/memory/retrieval_gate.py) |
| Консолидация после N чатов → summarizer | [`waku/memory/consolidation.py`](waku/memory/consolidation.py) |
| Trace (1 трейс на запуск) | [`waku/ops/tracing.py`](waku/ops/tracing.py) |
| Eval: deterministic vs LLM-as-judge | [`evals/deterministic/`](evals/deterministic) vs [`evals/judge/`](evals/judge) |
| Gate → Release | [`waku/ops/release_gate.py`](waku/ops/release_gate.py) |

**Заметка про `MEMORY.md` vs `state.db`.** Некоторые ассистенты (например, Hermes) хранят
долговременную память одним markdown-файлом `MEMORY.md`. Waku хранит *доступный для запросов*
источник в `state.db` (таблицы `facts` и `episodes`, keyword-поиск через FTS5) **и**
регенерирует человекочитаемое зеркало `.waku/MEMORY.md` после каждого хода — так вы
получаете оба: реальный файл, который можно открыть, подкреплённый надёжной базой.
Вкладка **Память** — дружелюбный вид; вкладка **База данных** показывает сырые таблицы
`state.db`.

## Loop — рассуждай → действуй → повторяй

Да, тут есть настоящий agent loop, и это
[~110 строк обычного Python](waku/loop/agent.py) — без LangGraph, без скрытого потока
управления:

```
while not done:
    response = llm(messages, tools)      # рассуждает
    if response wants tools:
        results = run(tool_calls)        # действует
        messages += results              # наблюдает
    else:
        done                             # отвечает человеку
```

Два ограничителя завершают каждый ход: модель перестаёт просить инструменты (естественный
конец) или упирается в `max_iterations` (жёсткая остановка — вечно крутиться не будет).
Это и есть «loop-инженерия»: условия выхода, обмен с инструментом
(вызов и ответ) и возврат результата в рабочую память.

**Как показать это на камеру:**
1. Введите *"назначь заплыв с Сергеем в субботу в 17:00"* в панель чата и смотрите, как
   блок **LOOP** на диаграмме «Обзор» загорается: рассуждение → `create_event` →
   рассуждение → ответ.
2. Откройте вкладку **Loop** — каждый ход указан с решением gate, каждым вызовом
   инструмента, **числом итераций**, токенами и стоимостью в долларах. Ход с инструментом
   показывает `iter 2` (рассудил, сделал, рассудил снова, чтобы ответить); обычный ответ —
   `iter 1`.
3. Откройте вкладку **Ops** (или `.waku/traces/<today>.jsonl`), чтобы прочитать тот же ход
   как сырые события по порядку: `turn_start → gate → llm → tool → llm → turn_end`.
   Это loop, записанный на ленту.

**Multi-tool loop (гвоздь программы).** Один инструмент — это loop; *цепочка*
инструментов — то, за что loop-инженерия получила имя. Попробуйте:

> *"Найди оставшиеся матчи чемпионата мира и добавь каждый в мой календарь."*

Агент крутится по двум инструментам: [`search_web`](waku/tools/search.py) читает веб, он
рассуждает над результатами, затем вызывает [`create_event`](waku/tools/calendar.py) по
разу на матч — несколько итераций в одном ходе. Вы увидите `iter 4`, `iter 5`… на вкладке
Loop, а блок LOOP пульсирует на каждом цикле. `search_web` работает без ключа через
DuckDuckGo, но тот endpoint режет ботов по rate-limit, так что для чистого дубля задайте
бесплатный `TAVILY_API_KEY` (см. [`.env.example`](.env.example)).

## Два hero-момента

**1. Retrieval gate.** Большинство агентов лезут в хранилище памяти на каждом ходу. Это
медленно, и хуже того — нерелевантные воспоминания смещают ответы. Здесь дешёвая модель
сначала отвечает на один вопрос: *нужна ли этому сообщению память вообще?* Смотрите в
терминале:

```
you > сколько будет 2+2?
  gate · skip — чистая математика
you > когда у меня встреча с Сашей?
  gate · retrieve — отсылка к планам пользователя
```

**2. Deterministic eval против LLM-as-judge.** *«Создал ли он правильное событие в
календаре?»* — это unit-тест: 0 или 1, никакая модель не судит (`make eval`).
*«Был ли ответ полезным?»* — оценка судьёй с порогом (`make eval-judge`). Смешение этих
двух — самая частая ошибка в eval-ах; здесь это отдельные наборы, которые можно diff-ить.
`make gate` прогоняет оба как release gate.

## Eval, трейсинг и отлов багов

Три команды, два вида eval — LLM-Ops половина системы:

```bash
make eval          # deterministic: "сработал ли нужный инструмент?" — 0 или 1, без судьи
make eval-judge    # LLM-as-judge: "был ли ответ полезным?" — оценка в %, нужен ключ
make gate          # release gate: deterministic обязаны пройти на 100%, judge — выше порога
```

Детерминированные тесты — обычный pytest в [`evals/deterministic/`](evals/deterministic);
оцениваемые судьёй используют DeepEval в [`evals/judge/`](evals/judge). Держать их раздельно — в этом
весь смысл: смешивать «сделал ли он то, что надо» (unit-тест) с «хорошо ли получилось»
(оценка судьи) — самая частая ошибка в eval-ах.

**Где видны результаты:** в терминале и на вкладке **Ops** дашборда — вердикт release
gate, таблица **eval-history** (одна строка на `make gate`, видно, как она растёт),
реальные решения gate по ходам и сырые трейсы прямо на странице.

**Работа с багом (дисциплина, которую вы показываете на камеру):** поймали баг, пользуясь
системой вживую, — чините его И добавляете deterministic-кейс, чтобы он никогда не
вернулся. Реальный пример из этого репозитория: агент не знал текущее *время* и спрашивал
его перед планированием «через 30 минут» → починено в
[`session.py`](waku/runtime/session.py), навсегда зафиксировано в
[`test_working_memory.py`](evals/deterministic/test_working_memory.py). Запустите
`make gate` → зелёный → история eval-ов записывает прогон.

**Расход сохраняется:** токены каждого вызова LLM дописываются в `.waku/usage.jsonl` —
append-only журнал, который сброс демо не затирает. Вкладка **Ops** показывает стоимость
за всё время, токены и разбивку по дням / провайдерам (долларовая стоимость оценивается из
токенов — первоисточник именно они). Так что число, которое вы показываете на камеру, — ваш реальный
накопленный итог, а не догадка за сессию.

**Трейсинг всегда включён:** каждый ход дописывает читаемые строки в
`.waku/traces/<date>.jsonl` (нулевая настройка) — трейс это просто «что произошло, по
порядку». Для waterfall-видов по спанам:

```bash
pip install -e '.[tracing]'
make trace                                            # Phoenix на localhost:6006
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317 make run
```

Langfuse cloud поддерживает тот же переключатель OTel.

## Запись чистого демо

```bash
python scripts/demo_seed.py --yes      # сбрасывает .waku в аккуратное курируемое состояние (--yes обязателен)
```

Сначала скрипт делает бэкап вашего `.waku`, затем сеет несколько чистых фактов, один
эпизод и одно событие — постоянный **субботний заплыв Сергея в 17:00**. Лог чата и трейсы
начинаются **пустыми**, так что когда вы печатаете вживую, Loop, трейсы и входящие Gateway
заполняются на глазах у зрителя. Вкладки Память/База данных/Инструменты уже имеют
аккуратное содержимое для объяснений. Списки сидов в начале скрипта правьте под себя.

## Поговорите с ним

```bash
uv pip install -e '.[voice]'
waku voice        # hands-free: всегда слушает "waku waku"
```

**Hands-free по умолчанию.** `waku voice` слушает wake-word **"waku waku"** — крошечная
модель Whisper сканирует микрофон; услышав фразу, большая модель принимает вашу команду и
озвучивает ответ. Сменить или отключить:

```bash
WAKU_WAKE_WORD="hey waku"  waku voice     # любая фраза, без обучения
WAKU_WAKE_WORD=""          waku voice     # push-to-talk вместо этого (Enter, говорите, Enter)
```

Матчер — ~15 прозрачных строк с deterministic eval; он принимает кросс-алфавитные
варианты (`"waku waku,わくわく"`). Обученная модель openWakeWord — эффективный апгрейд v2.

**Красивый голос.** Из коробки используется macOS `say` — и Waku сам выбирает самый
приятный из имеющихся, предпочитая скачанный Premium/Enhanced (System Settings ▸
Accessibility ▸ Spoken Content ▸ System Voice) роботизированным встроенным. Для
настоящего нейросетевого апгрейда поставьте
[Kokoro](https://github.com/hexgrad/kokoro) — полностью локальный, офлайн голос
«британский дворецкий», подхватывается автоматически, без переменных окружения:

```bash
uv pip install -e '.[voice-neural]'       # нейросетевой Kokoro (bm_george); тянет torch (~2GB)
```

Любой движок переопределяется через `WAKU_VOICE` (имя голоса `say` или голос Kokoro вроде
`bf_emma`).

## С телефона на ноутбук

```bash
pip install -e '.[telegram]'
# напишите @BotFather, /newbot, положите токен в .env, затем:
make telegram
```

Пишите боту откуда угодно — а ход выполняет ваш ноутбук: long-polling, без публичного
URL и вебхука. Задайте `TELEGRAM_ALLOWED_USER`, чтобы закрыть доступ для всех, кроме вас.

## Брифинг на неделю (Apple Календарь + Почта)

```bash
WAKU_APPLE_TOOLS=1 make brief      # macOS; один раз выдайте разрешения в диалогах
```

Waku читает ваш **настоящий** Calendar.app (включая события из приглашений по почте) и
недавнюю Apple Mail, сверяется с вашей памятью и пишет брифинг с фокусом на главном и
кликабельными ссылками `message://`. Поставьте в cron для утреннего приветствия:

```
30 7 * * *  cd ~/waku-agent && make brief
```

Он идёт через обычный harness, так что анимируется на дашборде как любой ход.

## Он управляет своей памятью сам

У агента есть инструменты, чтобы оставаться полезным — без чёрного ящика:
- **manage_memory** — исправить или забыть факт, когда вы говорите, что он неверен.
- **update_soul** — сохранить постоянное предпочтение, которое вы ему дали (живёт в `SOUL.md`).
- **create_skill** — когда вы учите его повторяемому процессу, он предлагает сохранить его
  как навык (пишется в `.waku/skills/`, активен в той же сессии).

Всё это можно править и руками на вкладке «Память» дашборда (редактировать/удалять факты,
переписать `SOUL.md`) или в Настройках (сменить провайдера/модель, вставить ключи — BYOK,
хранятся в вашем локальном `.env`, в браузер не отправляются).

## Подключение MCP-серверов

```bash
pip install -e '.[mcp]'
```

Создайте `.waku/mcp.json` — и инструменты любого Model Context Protocol сервера появятся
у агента в пространстве имён `<server>_<tool>` (и на вкладке Инструменты ▸ MCP дашборда):

```json
{"servers": [{"name": "fs", "command": "npx",
  "args": ["-y", "@modelcontextprotocol/server-filesystem", "/tmp"]}]}
```

**Демо без Node** — крошечный самодостаточный Python MCP-сервер идёт в репозитории:

```bash
cp examples/mcp.demo.json .waku/mcp.json   # указывает на examples/mcp_demo_server.py
make dashboard                               # demo_word_count / demo_reverse_text появятся в Инструментах
```

Тот же паттерн масштабируется на любой сервер, ваш или вендорский, — без изменений в коде
Waku.

## Добавляйте навыки — свои или от сообщества

Навыки — это процедурная память: markdown-инструкции, загружаемые только когда уместны.

```bash
python -m waku skill install https://github.com/<someone>/<repo>/blob/main/skills/<skill>/SKILL.md
```

**Добавьте свой — это просто markdown-файл.** Скопируйте
[`skills/TEMPLATE.md`](skills/TEMPLATE.md), сделайте PR в
[`skills/community/`](skills/community). CI проверяет frontmatter.
См. [CONTRIBUTING.md](CONTRIBUTING.md).

## Все команды

Команда `waku` ставится вместе с пакетом; цели `make` — эквивалентные алиасы.

| Команда | Что делает |
|---|---|
| `waku` | чат в терминале |
| `waku dashboard` | живой дашборд на localhost:7777 (+ Telegram, если задан `TELEGRAM_BOT_TOKEN`) |
| `waku voice` | разговор с ним — hands-free "waku waku" (или push-to-talk) |
| `waku telegram` | писать ему с телефона (отдельный процесс) |
| `waku brief` | утренний брифинг из Календаря + Почты + памяти |
| `make trace` | глубокие waterfall-трейсы (Phoenix) на localhost:6006 |
| `make eval` | детерминированные eval-ы (0/1, без судьи) |
| `make eval-judge` | eval-ы LLM-as-judge (оценка в %) |
| `make gate` | release gate — оба набора eval-ов должны пройти |

## Roadmap — на схеме, скоро

Несколько блоков на архитектурной схеме — намеренно **скелеты** (см.
[`waku/tools/experimental.py`](waku/tools/experimental.py)) — намерение нарисовано, чтобы
диаграмма во что-то указывала, но они не подключены к loop, так что ожидания
не завышены. Они ВЫКЛЮЧЕНЫ по умолчанию; `WAKU_EXPERIMENTAL=1` регистрирует их (в ответе
они пишут `coming soon`), а вкладка **Инструменты** дашборда показывает их под заголовком **Скоро**.

| Блок на схеме | Инструмент-скелет | Почему скелет (ещё не построен) |
|---|---|---|
| Sub-Agents | `delegate_task` | мультиагентная координация вынесена за пределы ядра, чтобы оно оставалось одноагентным и читаемым |
| Terminal tool | `run_command` | сначала нужен настоящий sandbox + поверхность безопасности |
| Browser tool | `browse_web` | `search_web` уже покрывает read-only запросы; полный браузинг — больше |
| Cron Job | `schedule_task` | `make brief` + строка в системном cron уже делают запуски по расписанию сегодня |

Смысл учебного репозитория — читаемое ядро; это естественные следующие инструменты,
показанные в той форме, которую они примут.

## Пути апгрейда (когда вы перерастёте дефолты)

| Дефолт (нулевая настройка) | Апгрейд | Как |
|---|---|---|
| SQLite FTS5 keyword-память | Supabase pgvector semantic search | `WAKU_SEMANTIC_STORE=supabase` + [sql/init_supabase.sql](sql/init_supabase.sql) — та самая схема из [launch-rag](https://github.com/ShenSeanChen/launch-rag)/[launch-agentic-rag](https://github.com/ShenSeanChen/launch-agentic-rag) |
| Мок-календарь (ICS + SQLite) | Apple / Google Calendar | `WAKU_APPLE_CALENDAR=1` (macOS), или подмените `waku/tools/calendar.py` — схема инструмента сохраняется |
| Ручные столпы памяти | mem0 / Letta / Zep | продакшен-фреймворки, автоматизирующие то, чему учит этот репозиторий |

## Связанные репозитории (строительные блоки)

[launch-rag](https://github.com/ShenSeanChen/launch-rag) ·
[launch-agentic-rag](https://github.com/ShenSeanChen/launch-agentic-rag) ·
[launch-agent-skills](https://github.com/ShenSeanChen/launch-agent-skills) ·
[launch-mcp-demo](https://github.com/ShenSeanChen/launch-mcp-demo) ·
[launch-DeepResearch-Backend](https://github.com/ShenSeanChen/launch-DeepResearch-Backend)

## Сообщество

Поставьте звезду репозиторию, вступайте в [Discord](https://discord.gg/7Ntxzm3eJ) и берите
[good first issue](docs/good-first-issues.md) — адаптеры gateway (WhatsApp, Discord),
бэкенды памяти и community-навыки задуманы как первые PR.

MIT — см. [LICENSE](LICENSE). Создано [@ShenSeanChen](https://github.com/ShenSeanChen)
([YouTube](https://www.youtube.com/@SeanAIStories) · [X](https://x.com/ShenSeanChen)).
