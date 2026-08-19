# AI-Native Workflow Manifest

> **Большая инструкция по созданию workflow и среды, в которой AI-агент работает не как чат с кодом, а как управляемый инженерный исполнитель.**

Этот документ описывает не конкретный фреймворк и не конкретную модель. Он задаёт архитектуру, которая должна сохраняться при смене Cursor, Claude Code, Codex, Gemini CLI, локальной LLM, MCP-сервера, CI-платформы или корпоративного IDP.

Главная задача — превратить вероятностную модель в часть управляемой системы, где:

- человек формулирует намерение и несёт ответственность;
- агент выполняет ограниченную работу;
- состояние не живёт только в чате;
- критические правила исполняются механикой, а не надеждой на память модели;
- завершённость доказывается проверками;
- права зависят от риска действия;
- ошибки имеют ограниченный радиус поражения и быстрый recovery;
- production не является концом цикла: результат проверяется после выпуска.

---

# Оглавление

1. [Что именно мы проектируем](#1-что-именно-мы-проектируем)
2. [Четыре контура системы](#2-четыре-контура-системы)
3. [Четыре типа истины](#3-четыре-типа-истины)
4. [От задачи к исполнимому контракту](#4-от-задачи-к-исполнимому-контракту)
5. [Архитектура harness](#5-архитектура-harness)
6. [Инструкции и контекст](#6-инструкции-и-контекст)
7. [Tools и runtime](#7-tools-и-runtime)
8. [State, WIP=1, checkpoints и handoff](#8-state-wip1-checkpoints-и-handoff)
9. [Verification и Validation Spine](#9-verification-и-validation-spine)
10. [Governance Mesh и автономия](#10-governance-mesh-и-автономия)
11. [Long-running, Loop Engineering и Graph Engineering](#11-long-running-loop-engineering-и-graph-engineering)
12. [Multi-agent системы](#12-multi-agent-системы)
13. [Observability, AgentOps и AI SRE](#13-observability-agentops-и-ai-sre)
14. [Метрики и экономика](#14-метрики-и-экономика)
15. [Платформенный слой и IDP](#15-платформенный-слой-и-idp)
16. [Российский enterprise-контур](#16-российский-enterprise-контур)
17. [Антипаттерны](#17-антипаттерны)
18. [Эталонный workflow от запроса до outcome](#18-эталонный-workflow-от-запроса-до-outcome)
19. [Как внедрять без переусложнения](#19-как-внедрять-без-переусложнения)
20. [Финальные инженерные правила](#20-финальные-инженерные-правила)

---

# 1. Что именно мы проектируем

## 1.1 Не промпт, а систему управления

Самая частая ошибка — считать, что качество агента определяется хорошим системным промптом. Промпт важен, но он только задаёт часть уставки: что агент должен считать правильным поведением. Для надёжного исполнения нужны ещё датчики, ограничения, состояние, инструменты, правила коррекции и способ восстановления.

Полезная модель — замкнутый контур управления:

```mermaid
flowchart LR
    G["Goal / Contract"] --> A["Agent"]
    A --> W["Repository / External System"]
    W --> V["Verify / Telemetry"]
    V -->|deviation| C["Correction Rule"]
    C --> A
    V -->|pass| P["Checkpoint / Evidence"]
```

Если `Verify` отсутствует, агент измеряет качество собственным суждением. Это плохой датчик: модель знает, что она хотела сделать, и склонна путать намерение с доказанным результатом.

Если нет `Correction Rule`, то красный тест не превращается в управляемое действие: агент начинает хаотичный рефакторинг, меняет несколько слоёв сразу или повторяет тот же класс ошибки.

Если нет checkpoint, длинная последовательность действий накапливает риск и делает rollback дорогим.

Поэтому основная единица проектирования — **workflow с обратной связью**.

## 1.2 Модель задаёт возможности, harness задаёт надёжность

Сильная модель важна. Но при сравнении моделей близкого класса качество workflow часто меняется сильнее от изменения среды исполнения, чем от замены одной модели на другую.

Это не означает, что модель «не важна». Правильная формулировка:

> **Модель определяет диапазон доступных способностей. Harness определяет, насколько стабильно эти способности превращаются в проверяемый результат.**

Если агент не знает, где лежит истина, не умеет запускать проверки, теряет состояние, имеет слишком широкие права и может объявить «готово» без E2E, более сильная модель лишь быстрее выполнит нестабильный процесс.

## 1.3 Что такое harness

В этом манифесте `harness` — всё вокруг весов модели, что влияет на качество исполнения:

- инструкции и routing rules;
- доступные tools и их контракты;
- runtime и sandbox;
- доступ к репозиторию и внешним системам;
- управление контекстом;
- состояние между шагами и сессиями;
- checkpoints и recovery;
- verification gates;
- evals и golden cases;
- permissions и policy hooks;
- observability и audit.

Harness — не один файл `AGENTS.md`. Это **execution substrate** агента.

---

# 2. Четыре контура системы

Система должна рассматриваться не как линейный pipeline, а как четыре параллельных контура.

## 2.1 Intent Loop — что и зачем меняем

Владельцем Intent Loop остаётся человек. Агент может помогать исследовать проблему, собирать варианты и формировать черновик спецификации, но бизнес-намерение и ответственность не передаются модели автоматически.

Intent Loop отвечает на вопросы:

- какую проблему решаем;
- кто пользователь или получатель результата;
- почему изменение нужно сейчас;
- какое наблюдаемое состояние должно измениться;
- что не входит в scope;
- какие решения нельзя делегировать;
- чем измеряется полезный outcome.

Артефакты:

- `DISCOVERY.md`;
- `OUTCOME_HYPOTHESIS.md`;
- `SDD.md` или Agent Specification;
- `HUMAN_DECISION_MAP.md`.

## 2.2 Implementation Loop — как агент выполняет работу

Это исполнительный контур:

```text
inspect → plan → act → observe → verify → repair / checkpoint
```

Для coding-agent объектом изменения является репозиторий. Для бизнес-агента это может быть CRM, почта, база знаний, API внешнего сервиса или набор документов.

Implementation Loop должен быть ограничен:

- одной активной единицей работы;
- явными tools;
- разрешённым blast radius;
- правилами rollback;
- машинно-проверяемым completion signal.

## 2.3 Validation Spine — правильно ли сделано

Validation Spine проходит поперёк всего workflow. Это не финальная QA-фаза.

Проверки должны быть распределены:

- до начала действия — preflight;
- во время исполнения — invariants и local checks;
- после изменения — tests/contracts/E2E/evals;
- перед выпуском — release gate;
- после выпуска — telemetry/outcome check.

Validation отвечает на вопрос:

> **Результат соответствует контракту?**

## 2.4 Governance Mesh — разрешено ли так делать

Governance работает параллельно Validation и отвечает на другой вопрос:

> **Даже если действие технически корректно, имел ли агент право его совершать?**

Governance включает:

- identity;
- role / permission model;
- risk classification;
- policy-as-code;
- approval/escalation;
- audit trail;
- retention;
- redaction / data boundaries;
- rollback and override policy.

Нельзя смешивать Validation и Governance. Тест может подтвердить, что SQL корректен. Но это не означает, что агент имел право удалять production-данные.

---

# 3. Четыре типа истины

Один из главных источников агентных ошибок — неясность, **какой источник считать истинным при конфликте**.

Мы разделяем четыре типа истины.

## 3.1 Intent Truth

Отвечает на вопрос: **что и зачем должно измениться?**

Источники:

- Discovery;
- Outcome Hypothesis;
- SDD;
- Human Decision Map.

Это не описание текущей реализации. Это контракт желаемого результата.

## 3.2 Execution Truth

Отвечает: **что реально существует сейчас?**

Источники:

- код;
- схемы БД;
- runtime config;
- реальные API;
- dependency lockfiles;
- состояние внешней системы;
- доступные команды.

Репозиторий не отменяет SDD, а SDD не отменяет фактическое состояние системы. Они отвечают на разные вопросы.

## 3.3 Work-State Truth

Отвечает: **где находится работа?**

Источники:

- feature/task state;
- `PROGRESS.md`;
- checkpoints;
- решения сессии;
- блокеры;
- следующий шаг;
- `HANDOFF.md`.

Work state нельзя хранить только в диалоге. Новый агент или новая сессия должны восстановить состояние из репозитория/системы.

## 3.4 Proof Truth

Отвечает: **чем доказана готовность?**

Источники:

- tests;
- contracts;
- E2E;
- evals;
- security checks;
- Evidence Bundle;
- audit;
- production telemetry.

## 3.5 Правило конфликта

Если четыре слоя расходятся, агент **не выбирает удобный вариант**.

Примеры:

- SDD требует endpoint, которого нет в текущей архитектуре → уточнить/спроектировать миграцию;
- progress говорит «passing», а E2E красный → статус невалиден;
- код изменён, а feature state не обновлён → work-state stale;
- тест зелёный, но policy запрещает действие → execution блокируется governance gate.

Критическое правило:

> **Несогласованность источников истины — отдельный класс ошибки и должна приводить к остановке или эскалации, а не к импровизации.**

---

# 4. От задачи к исполнимому контракту

## 4.1 Discovery до генерации

Нельзя начинать с «сделай фичу», если не ясно, какую проблему решает изменение.

Минимальный Discovery должен зафиксировать:

- исходное состояние;
- боль / ограничение;
- участника процесса;
- желаемое изменение;
- риски;
- существующие процессы и системы;
- почему agentic automation вообще уместна.

## 4.2 Outcome Hypothesis

Output — это то, что система произвела. Outcome — то, что изменилось в реальном процессе.

Например:

```text
Output: агент автоматически сформировал 100 ответов.
Outcome: среднее время ответа сократилось с 4 часов до 15 минут без роста ошибок.
```

Outcome Hypothesis должна содержать:

- baseline;
- target;
- window измерения;
- counter-metric;
- способ атрибуции.

## 4.3 Agent Fit

Не каждая задача должна становиться агентом.

Агент уместен, если одновременно выполняется значимая часть условий:

- задача требует интерпретации, а не только фиксированных правил;
- входы вариативны;
- невозможно описать все ветвления обычным workflow engine;
- есть инструменты для объективной проверки результата;
- ошибка обратима или ограничиваема;
- ценность автономии выше стоимости контроля.

Если процесс детерминирован и хорошо описывается state machine, обычный код или RPA часто надёжнее и дешевле.

## 4.4 SDD — Specification-Driven Development

SDD нужен не ради документа. Он нужен, чтобы отделить **намерение** от **способа реализации** и дать агенту проверяемый контракт.

Минимальный SDD должен содержать:

- цель;
- контекст;
- in-scope / out-of-scope;
- functional requirements;
- invariants;
- acceptance criteria;
- machine-checkable postconditions;
- ограничения архитектуры;
- разрешённые зависимости;
- критерии rollback;
- eval plan, если поведение вероятностное;
- autonomy level;
- human decision points;
- required Evidence Bundle.

## 4.5 Human Decision Map

Критические решения нельзя оставлять неявными.

Для каждого типа действия нужно задать:

| Решение | Агент | Человек | Правило |
|---|---:|---:|---|
| Изменить файл внутри feature scope | да | нет | если verify существует |
| Добавить зависимость | условно | возможно | allowlist / review |
| Миграция production DB | нет/условно | да | approval gate |
| Удалить данные | нет | да | explicit approval |
| Изменить policy | нет | да | two-person rule |
| Выпустить rollbackable change | условно | on-the-loop | risk class |

Это превращает фразу «агент работает автономно» в конкретную модель ответственности.

---

# 5. Архитектура harness

Практический harness удобно делить на пять обязательных подсистем.

## H1. Instructions

Инструкции должны отвечать на минимум:

- что это за система;
- где canonical truth;
- какие команды запуска и проверки;
- что запрещено;
- как выбирать следующую задачу;
- когда эскалировать;
- где лежат более подробные правила.

Корневой instruction file должен быть **router**, а не энциклопедия.

## H2. Tools

Каждый tool должен иметь:

- чёткое назначение;
- явные входы и выходы;
- детерминированные ошибки;
- timeout;
- минимальные permissions;
- idempotency там, где возможно;
- dry-run для рискованных действий;
- audit metadata;
- bounded scope.

## H3. Runtime

Runtime должен быть воспроизводимым:

- pinned versions;
- lockfiles;
- isolated environment;
- sandbox/worktree/container;
- bootstrap;
- reset;
- secrets boundary;
- network policy.

## H4. State

State — это не chat history.

Нужны:

- active task;
- task status;
- progress;
- decisions;
- blockers;
- current checkpoint;
- next action;
- handoff.

## H5. Verification

Проверки определяют право сказать «готово».

Минимальные уровни:

- preflight;
- static checks;
- unit/integration;
- contracts;
- E2E;
- evals для вероятностного поведения;
- policy checks;
- post-deploy telemetry.

## 5.1 Cross-cutting: policy и observability

Policy enforcement и observability проходят через все пять подсистем.

Например, tool без audit нельзя считать production-ready даже если он функционально работает.

## 5.2 Минимальный harness

Harness можно считать минимально жизнеспособным, если новая сессия без устных пояснений способна:

1. понять назначение проекта;
2. запустить среду;
3. определить активную работу;
4. найти правила;
5. выполнить одну ограниченную задачу;
6. объективно проверить её;
7. сохранить состояние для следующей сессии.

---

# 6. Инструкции и контекст

## 6.1 Контекст — канал с ограниченной пропускной способностью

Ошибка «дадим агенту больше контекста» часто ухудшает качество.

У контекстного окна есть ограниченный бюджет внимания. Нерелевантная информация конкурирует с критическими правилами.

Поэтому качество контекста определяется не числом токенов, а отношением сигнала к шуму.

## 6.2 Иерархия хранения правила

Критическое правило следует хранить в наиболее надёжной форме:

```text
1. Механика: test / schema / hook / permission / policy
2. Шаблон: правильная структура встроена заранее
3. Router: короткое правило + ссылка на нужный документ
4. Короткая инструкция с trigger condition
5. Длинное объяснение
```

Чем критичнее правило, тем меньше оно должно зависеть от того, «вспомнит ли модель текст».

## 6.3 Instructions as router

Плохой `AGENTS.md`:

- 1000 строк;
- повторяет README;
- содержит историю проекта;
- смешивает архитектуру, стиль, backlog и troubleshooting;
- не указывает, когда читать конкретные документы.

Хороший:

```text
При изменении DB → docs/db-policy.md
При работе с внешним API → docs/integration-contracts.md
Перед completion → make verify
При irreversible action → STOP + approval
При конфликте SDD и repo → escalate
```

## 6.4 Контекст должен иметь lifecycle

Любой context artifact имеет:

- owner;
- source;
- freshness;
- scope;
- precedence;
- expiry/deprecation rule.

Иначе context platform превращается в свалку старых решений.

## 6.5 Retrieval ≠ truth

RAG может найти документ. Это не делает документ актуальным или authoritative.

Нужно хранить metadata:

- дата;
- статус;
- owner;
- версия;
- source system;
- superseded_by;
- confidence / provenance.

---

# 7. Tools и runtime

## 7.1 Tool contract важнее красивого описания

Для агента хороший tool — это API с предсказуемым контрактом.

Плохой tool:

```text
run_command(command: string)
```

который имеет полный доступ ко всей системе и непредсказуемые side effects.

Лучший дизайн:

```text
read_file(path)
write_file(path, expected_sha, content)
run_tests(target)
create_branch(name)
query_crm(entity_id)
update_crm_field(entity_id, field, value, dry_run=true)
```

Чем более рискованное действие, тем уже должен быть tool.

## 7.2 Idempotency

Повторный вызов одного действия после timeout не должен удваивать эффект.

Особенно критично для:

- платежей;
- отправки сообщений;
- создания задач;
- публикации;
- удаления;
- CRM updates.

Используйте idempotency keys, expected version, compare-and-swap и explicit state transitions.

## 7.3 Blast radius

Не пытайтесь сделать агента «никогда не ошибающимся». Сначала уменьшите цену ошибки.

Ограничивайте:

- количество файлов на шаг;
- каталоги;
- доступные API;
- объём данных;
- максимальное число действий;
- время сессии;
- размер diff;
- network domains;
- production permissions.

## 7.4 Sandbox и worktree

Автономное изменение должно происходить в изолированном пространстве, если это технически возможно.

Для coding workflow:

- отдельная branch/worktree;
- clean base;
- deterministic setup;
- diff inspection;
- merge только после gates.

## 7.5 Preflight

Preflight проверяет предусловия до того, как агент начал менять систему.

Пример:

```text
- working tree clean / expected state
- dependencies installed
- required services reachable
- credentials present, но не выведены в лог
- tests baseline green
- active task exactly one
- target branch correct
- policy profile loaded
```

Если preflight красный, агент не должен «заодно починить среду», если это не является текущей задачей.

---

# 8. State, WIP=1, checkpoints и handoff

## 8.1 WIP=1

WIP — Work In Progress, количество одновременно начатых, но не завершённых единиц работы.

Для автономного agent loop базовое правило:

> **Одна активная проверяемая единица работы.**

Это не значит, что вся команда может делать только одну задачу. Это значит, что один исполнительный loop не должен одновременно держать несколько незавершённых изменений.

Причины:

- меньше context switching;
- меньше конфликтующих моделей предметной области;
- короче цепочка до следующего checkpoint;
- проще атрибуция ошибки;
- дешевле rollback.

## 8.2 Правильная гранулярность

Слишком маленькая задача:

- не имеет пользовательски значимого постусловия;
- overhead workflow выше ценности.

Слишком большая:

- требует нескольких независимых acceptance criteria;
- затрагивает слишком много слоёв;
- rollback дорогой.

Хорошая единица:

- одна способность;
- ограниченный diff;
- один основной completion gate;
- понятный rollback.

## 8.3 Feature state machine

Статусы должны быть ограничены и семантически строгими.

Например:

```text
not_started
active
blocked
passing
```

`passing` должен устанавливаться только после соответствующей проверки или человеком на основании Evidence Bundle, а не просто по желанию агента.

## 8.4 Progress

`PROGRESS.md` хранит:

- current checkpoint;
- active item;
- last green state;
- failing checks;
- decisions made;
- blockers;
- next exact action.

Это не дневник размышлений. Это компактное текущее состояние.

## 8.5 Checkpoint

Checkpoint создаётся **после зелёного состояния**, а не просто через каждые N минут.

Для кода это может быть commit.
Для внешнего workflow — versioned state snapshot, event id или reversible transaction boundary.

## 8.6 Handoff

Clean handoff позволяет новой сессии продолжить работу без пересказа человеком.

Минимальный handoff:

```text
Goal
Current state
Last green checkpoint
Active item
What failed
Decisions that must not be reopened
Next action
How to verify
Known risks
```

## 8.7 Cold-start test

Откройте новую сессию и не объясняйте ничего голосом.

Агент должен ответить:

1. Что делает система?
2. Что сейчас активно?
3. Как запустить?
4. Как проверить?
5. Какие ограничения нельзя нарушать?
6. Что делать следующим шагом?

Каждый вопрос, на который нельзя ответить из system state, показывает дырку в harness.

---

# 9. Verification и Validation Spine

## 9.1 Completion signal должен быть внешним по отношению к генератору

Нельзя использовать утверждение агента «всё готово» как критерий завершения.

Вердикт должен опираться на:

- tests;
- schemas;
- deterministic checks;
- evaluator;
- independent review;
- external state query;
- E2E;
- human approval для неформализуемых случаев.

## 9.2 Контрактная тройка

Каждый значимый шаг удобно описывать как:

```text
Precondition → Action → Postcondition
```

Дополнительно:

- invariants — что не должно нарушаться;
- variant — какая величина должна убывать в цикле.

Пример:

```text
Precondition: baseline green, task active, branch isolated.
Action: implement one acceptance criterion.
Invariant: public API backward compatible.
Postcondition: make verify passes.
Variant: число непрошедших acceptance criteria уменьшается.
```

## 9.3 Лестница проверок

Проверки следует строить от дешёвых к дорогим:

1. syntax/static;
2. lint/type/schema;
3. unit;
4. integration;
5. contract;
6. E2E;
7. evals;
8. security/red-team;
9. shadow/canary;
10. production outcome.

Не каждая задача требует всех уровней. Набор зависит от риска.

## 9.4 E2E как защита от ложной победы

Локальные тесты могут подтверждать компоненты, но пропускать разрыв между слоями.

E2E нужен там, где completion означает работающий пользовательский сценарий.

Важно: E2E должен проверять реальный путь, а не обходить интеграцию через mock, который как раз и скрывает проблему.

## 9.5 Eval-driven development

Для вероятностного поведения acceptance невозможно полностью выразить одним assert.

Тогда нужен eval set:

- capability cases;
- regression cases;
- refusal/escalation cases;
- safety cases;
- adversarial cases;
- long-context/session cases.

Eval должен существовать до или одновременно с реализацией поведения, иначе команда сначала субъективно принимает качество, а затем подгоняет измеритель.

## 9.6 Golden cases

Golden cases — стабильный набор эталонных сценариев для сравнения версий harness/model/prompt/tools.

Они нужны не только продукту, но и harness.

Например, после изменения `AGENTS.md` или routing rules нужно понимать, улучшилось ли выполнение типичных задач или произошёл drift.

## 9.7 Test the tests

Проверка, которая никогда не падает, не доказывает ничего.

Нужно периодически проводить mutation/self-test:

- намеренно нарушить invariant;
- убедиться, что gate краснеет;
- вернуть исправное состояние.

Это защищает от «декоративных тестов».

## 9.8 Evidence Bundle

Перед значимым завершением формируется пакет доказательств.

Минимальный состав:

- что изменено;
- ссылка на diff/change set;
- acceptance criteria;
- результаты проверок;
- eval summary;
- policy/approval status;
- известные ограничения;
- rationale для рискованных решений;
- rollback path;
- pointer на post-deploy outcome check.

Evidence Bundle — это не отчёт ради отчёта. Он нужен, чтобы решение о выпуске не зависело от памяти сессии.

---

# 10. Governance Mesh и автономия

## 10.1 Автономия не равна интеллекту

Нельзя говорить: «модель достаточно умная, поэтому дадим ей production access».

Автономия определяется комбинацией:

- риска действия;
- обратимости;
- blast radius;
- силы verification;
- силы governance;
- качества observability;
- recovery cost.

## 10.2 Risk-adaptive autonomy

Практическая шкала может выглядеть так:

- **R0** — только совет; действие выполняет человек;
- **R1** — агент создаёт draft;
- **R2** — агент выполняет reversible low-risk action;
- **R3** — автономное выполнение в ограниченном домене с post-review;
- **R4** — высокоавтономное выполнение с policy gates и continuous monitoring;
- **R5** — редкий класс автономии для строго контролируемого домена, где human intervention — исключение.

Конкретные ярлыки вторичны. Важен принцип: права растут только вместе с доказанным контролем.

## 10.3 Permissions are not prompts

Фраза в системном промпте:

```text
«Никогда не удаляй production данные»
```

— не security boundary.

Настоящий boundary:

- tool вообще не умеет delete;
- role не имеет permission;
- policy engine блокирует action;
- требуется approval;
- audit фиксирует попытку.

## 10.4 Policy-as-Code

Критические организационные правила должны быть исполнимыми.

Пример:

```text
if environment == production and action == schema_migration:
    require approval("db-owner")
    require backup_freshness < 24h
    require migration_dry_run == passed
```

LLM может помочь сформировать policy, но enforcement должен быть детерминированным там, где цена ошибки высока.

## 10.5 Guardian Agent

Guardian полезен как дополнительный semantic layer:

- оценить rationale;
- увидеть suspicious pattern;
- классифицировать риск;
- проверить соответствие policy intent;
- инициировать escalation.

Но Guardian не должен быть единственной защитой. Если генератор и guardian построены на похожей модели и контексте, их ошибки могут быть коррелированы.

Поэтому зрелая схема:

```text
LLM reviewer + deterministic policy + permissions + tests + audit + human escalation
```

## 10.6 Approval fatigue

Если человек должен нажать Approve на каждом низкорисковом шаге, approvals превращаются в ритуал.

Следствие:

- низкий риск автоматизируется;
- средний риск агрегируется в meaningful gate;
- высокий риск эскалируется;
- approval должен содержать Evidence Bundle, а не просто кнопку.

---

# 11. Long-running, Loop Engineering и Graph Engineering

## 11.1 Почему длинные прогоны ломаются

Если каждый шаг имеет вероятность успеха `p`, а прогон содержит `n` зависимых действий, общая надёжность быстро падает с ростом `n`.

Реальные шаги ещё и коррелированы: ошибка в понимании требований портит несколько следующих действий.

Поэтому длинная автономия должна быть разбита checkpoint boundaries.

## 11.2 Inner loop и outer loop

**Inner loop** закрывает одну активную единицу:

```text
inspect → implement → verify → repair → pass
```

**Outer loop** управляет серией единиц:

```text
load state → select next item → inner loop → checkpoint → update state → continue/stop
```

## 11.3 Stop conditions

Любой autonomous loop должен иметь явные условия остановки:

- repeated failure count;
- uncertainty threshold;
- token/time budget;
- policy escalation;
- unexpected diff size;
- external dependency unavailable;
- conflicting truth sources;
- no measurable progress.

Агент не должен бесконечно «пытаться ещё раз».

## 11.4 Loop Engineering

Loop Engineering — проектирование качества повторяющегося цикла:

- что читается перед шагом;
- какой scope разрешён;
- какие tools доступны;
- когда запускается verify;
- как классифицируется ошибка;
- сколько repair attempts разрешено;
- что считается прогрессом;
- когда checkpoint;
- когда stop/escalate.

## 11.5 Graph Engineering

Когда workflow имеет несколько принципиально разных состояний и ветвей, лучше описывать его явным графом, а не надеяться на свободное агентное планирование.

Например:

```mermaid
flowchart TD
    A[Analyze] --> B{Enough evidence?}
    B -->|no| C[Retrieve / Ask]
    C --> A
    B -->|yes| D[Plan]
    D --> E{Risk class}
    E -->|high| F[Human approval]
    E -->|low| G[Execute]
    F --> G
    G --> H[Verify]
    H -->|fail| I{Repair budget?}
    I -->|yes| D
    I -->|no| J[Escalate]
    H -->|pass| K[Evidence + checkpoint]
```

Graph Engineering уменьшает пространство импровизации и делает control flow наблюдаемым.

---

# 12. Multi-agent системы

## 12.1 Multi-agent не является автоматическим уровнем зрелости

Несколько агентов добавляют:

- coordination overhead;
- дополнительные токены;
- проблемы consistency;
- handoff errors;
- сложность observability;
- новые failure modes.

Поэтому multi-agent стоит вводить, когда есть доказанная причина разделить роли.

## 12.2 Когда multi-agent оправдан

Примеры:

- независимый reviewer нужен для semantic separation;
- несколько доменов требуют разных tools/permissions;
- parallel research реально сокращает latency;
- orchestrator должен динамически распределять независимые work items;
- evaluator не должен видеть rationale генератора.

## 12.3 Хорошее разделение ролей

Роль должна отличаться хотя бы по одному измерению:

- objective;
- context;
- tools;
- permissions;
- model;
- acceptance criteria.

Два агента с одинаковым контекстом и одинаковой задачей — это часто просто дорогая форма повторной генерации.

## 12.4 Orchestrator

Orchestrator не должен быть «главным умным агентом без ограничений».

Его задача:

- decomposition;
- routing;
- state transitions;
- budget control;
- aggregation;
- escalation.

Доменная работа остаётся у worker agents.

---

# 13. Observability, AgentOps и AI SRE

## 13.1 Логи должны отвечать на инженерные вопросы

Нужно понимать:

- какую цель видел агент;
- какой state был загружен;
- какие tools вызывались;
- какие inputs/outputs были у tools;
- какие gates прошли/упали;
- сколько repair cycles;
- почему произошла escalation;
- какая версия model/prompt/harness использовалась;
- какой cost;
- какой final outcome.

## 13.2 Не логируйте секреты и персональные данные бездумно

Полная трассировка агента может сама стать утечкой.

Нужны:

- structured redaction;
- secret filtering;
- PII classification;
- retention policy;
- access control для traces.

## 13.3 Failure taxonomy

Ошибки надо классифицировать по слою:

```text
intent misunderstanding
context retrieval
stale state
tool failure
runtime failure
verification blind spot
policy violation
loop instability
external dependency
model capability
```

Иначе команда всё объясняет фразой «модель тупит» и не улучшает систему.

## 13.4 MTBF, MTTR, blast radius

Для агентного workflow важны не только success rate.

- **MTBF** — как долго система работает до meaningful failure;
- **MTTR** — как быстро возвращается в рабочее состояние;
- **blast radius** — сколько ущерба создаёт один failure.

Часто быстрее уменьшить MTTR и blast radius, чем бесконечно повышать accuracy.

## 13.5 Drift

Дрейф может происходить из-за:

- новой версии модели;
- изменения prompt/instructions;
- изменения tool API;
- изменения данных;
- изменения продукта;
- изменения политики;
- накопления stale context.

Поэтому нужны periodic golden runs и regression baselines.

## 13.6 ADLC

Agent Development Lifecycle должен включать:

```text
specification
behavior design
eval suite design
implementation
pre-production validation
rollout
continuous monitoring
drift handling
deprecation / retirement
```

Агент — не «скрипт, который однажды запустили». Это production system со своим lifecycle.

---

# 14. Метрики и экономика

## 14.1 Output ≠ Outcome

Плохие метрики:

- строки кода;
- количество закрытых задач;
- число agent calls;
- число токенов само по себе.

Они могут быть полезной telemetry, но не доказательством ценности.

## 14.2 Paired metrics

Каждой метрике ускорения нужна метрика качества/риска.

Примеры:

| Целевая метрика | Контрметрика |
|---|---|
| Lead time | rollback / defect rate |
| Coverage | mutation survival |
| Throughput | regression rate |
| Autonomous completion | escalation quality / false success |
| Cost reduction | outcome quality |
| Approval bypass rate | policy violations |

Это защита от закона Гудхарта: когда показатель становится целью, система начинает оптимизировать показатель, а не смысл.

## 14.3 Cost-to-Outcome

Считать нужно не только цену токенов.

Полная стоимость:

```text
model inference
+ tool/API cost
+ retries
+ human review
+ incident/recovery cost
+ platform cost
+ maintenance of harness
```

Сопоставлять её нужно с измеримым outcome.

## 14.4 Минимальный metric set

Для одного workflow достаточно 5–7 primary metrics:

- success / acceptance rate;
- false-success rate;
- median lead time;
- escalation rate;
- rollback / incident rate;
- cost per successful outcome;
- post-deploy outcome metric.

Остальные — диагностическая telemetry.

---

# 15. Платформенный слой и IDP

## 15.1 Когда нужен IDP

Если одна команда поддерживает один агент, большая платформа может быть преждевременной.

IDP становится оправданным, когда повторяются:

- model routing;
- identity / permissions;
- policy hooks;
- sandbox provisioning;
- context retrieval;
- eval registry;
- trace storage;
- agent lifecycle;
- workflow registry;
- secret management;
- standard gates.

## 15.2 Что централизовать

Хороший platform layer предоставляет primitives, а не забирает у команд всю инженерную свободу.

Централизовать:

- identity;
- audit;
- policy enforcement;
- model access;
- secret handling;
- common observability;
- sandbox lifecycle;
- approved connectors;
- eval infrastructure.

Оставлять продуктовой команде:

- domain intent;
- SDD;
- domain-specific tools;
- acceptance criteria;
- local workflow graph.

## 15.3 Context Supply Chain

В зрелой организации контекст становится отдельным производственным активом.

Нужны:

- source registry;
- owners;
- freshness;
- precedence;
- indexing policy;
- access control;
- deprecation;
- provenance.

Контекст без lifecycle превращается в источник тихих ошибок.

---

# 16. Российский enterprise-контур

Этот раздел — архитектурная рамка, не юридическая консультация.

## 16.1 Compliance должен входить в architecture, а не появляться перед релизом

Если организация имеет требования по персональным данным, КИИ, локализации, банковской/отраслевой тайне или внутренним регламентам, они должны отражаться в:

- model placement;
- network boundaries;
- data routing;
- tool permissions;
- context storage;
- audit;
- retention;
- policy-as-code;
- approval flows.

## 16.2 Model sovereignty

Практический смысл суверенности не в том, чтобы использовать только одну локальную модель.

Он в том, чтобы:

- harness не зависел жёстко от одного vendor API;
- model interface был заменяемым;
- контекст и policies принадлежали организации;
- audit оставался внутри control plane;
- можно было переключать model profiles по типу данных/риску.

## 16.3 Domestic Inference Gate как паттерн

Для чувствительных классов данных можно использовать policy:

```text
if data_class in {restricted, pii, kii}:
    require approved_inference_profile
    require approved_storage_region
    forbid external_connector unless explicitly allowed
```

Конкретные правила определяет организация на основе юридической и ИБ-интерпретации.

## 16.4 RU Compliance Core как архитектурная идея

Полезный паттерн — единая библиотека machine-enforceable policy, куда переводятся уже интерпретированные требования организации.

Важно: LLM не должна сама «читать закон и решать, что разрешено». Сначала экспертная интерпретация → затем policy-as-code → затем enforcement.

---

# 17. Антипаттерны

## 17.1 AI поверх старого процесса

Если старый workflow содержит лишние согласования, ручные перекладывания данных и бессмысленные документы, агент просто автоматизирует потери.

Сначала redesign, потом automation.

## 17.2 «Нам нужен агент» без outcome

Технология не является целью.

Правильный вопрос:

```text
Какое состояние процесса нужно изменить и почему для этого нужен агент?
```

## 17.3 Огромный system prompt

Большой prompt не заменяет:

- tests;
- state;
- tool contracts;
- permissions;
- policy.

## 17.4 Всё держится в истории чата

Новая сессия теряет контекст → человек становится ручной шиной данных.

## 17.5 Агент сам решает, что готово

Это систематический источник false success.

## 17.6 Green tests любой ценой

Если агент может ослабить assert, добавить skip или mock и тем самым пройти gate, метрика стала целью и потеряла смысл.

## 17.7 Multi-agent с первого дня

Добавляет coordination tax до того, как измерена проблема single-agent workflow.

## 17.8 Human approval на каждый шаг

Создаёт approval fatigue, а не safety.

## 17.9 Полный production access через универсальный shell

Максимальный blast radius и слабая auditability.

## 17.10 Наблюдаемость без действия

Dashboard, который не меняет autonomy, rollout или incident response, — декоративная telemetry.

## 17.11 Метрики без baseline

Нельзя утверждать, что AI улучшил процесс, если не зафиксировано состояние «до».

## 17.12 Harness без тестов

Инструкции устаревают, hooks отключаются, команды ломаются, golden cases забываются. Harness тоже является кодом/конфигурацией и должен проверяться.

---

# 18. Эталонный workflow от запроса до outcome

Ниже — рекомендуемый skeleton. Он не требует enterprise-платформы и масштабируется по мере роста риска.

## Stage 0 — Intake

Вход:

- запрос пользователя / бизнеса;
- событие;
- задача в tracker;
- incident;
- change request.

Действия:

- идентифицировать owner;
- присвоить id;
- определить risk class;
- определить, нужна ли agentic execution вообще.

Выход:

- candidate work item.

## Stage 1 — Discovery

Зафиксировать:

- problem;
- current state;
- desired state;
- constraints;
- stakeholders;
- baseline;
- risks.

Gate:

> проблема и ценность понятны достаточно, чтобы формировать outcome.

## Stage 2 — Outcome Hypothesis

Зафиксировать:

- target metric;
- baseline;
- target;
- counter-metric;
- measurement window.

Gate:

> можно проверить, принесло ли изменение пользу.

## Stage 3 — SDD / Agent Specification

Зафиксировать:

- scope;
- requirements;
- invariants;
- acceptance criteria;
- evals;
- rollback;
- autonomy;
- human decisions.

Gate:

> агенту не нужно угадывать, что значит «готово».

## Stage 4 — Preflight

Проверить:

- environment;
- dependencies;
- baseline;
- credentials;
- branch/sandbox;
- state;
- policy profile.

Gate:

> среда пригодна для исполнения.

## Stage 5 — Select one WIP item

Создать/активировать только одну единицу исполнения.

Зафиксировать:

- task id;
- postcondition;
- permitted files/tools;
- verification command;
- repair budget.

## Stage 6 — Execute inner loop

```text
inspect
→ minimal plan
→ action
→ local verify
→ if fail: classify cause
→ minimal repair
→ re-verify
```

Запрещено:

- расширять scope без записи в backlog/change request;
- ослаблять verification;
- обходить policy;
- совершать необратимое действие без соответствующего gate.

## Stage 7 — Completion Gate

Запустить:

- required tests;
- E2E;
- evals;
- architecture/policy checks.

Только после pass:

- mark item passing;
- create checkpoint;
- update progress.

## Stage 8 — Evidence Bundle

Собрать доказательства.

Gate:

> другой человек/агент может понять, что изменилось и почему change считается готовым.

## Stage 9 — Governance / Release Gate

Проверить:

- autonomy class;
- required approvals;
- policy status;
- rollback readiness;
- audit completeness.

## Stage 10 — Release / External Action

Исполнить действие с минимально необходимыми permissions.

Предпочитать:

- canary;
- staged rollout;
- dry-run;
- reversible operation.

## Stage 11 — Observe

Собирать:

- errors;
- latency;
- escalation;
- quality;
- business outcome;
- cost.

## Stage 12 — Outcome Check

Через заданное окно сравнить:

- baseline;
- target;
- counter-metrics.

Если outcome не достигнут, change нельзя считать успешным только потому, что deployment прошёл.

## Stage 13 — Learn / Update Harness

Если выявлен повторяемый класс отказа:

1. классифицировать слой;
2. решить, нужен ли новый test/policy/template/tool constraint;
3. обновить harness;
4. добавить regression/golden case;
5. проверить, что новая защита действительно падает на старом failure.

Так workflow накапливает знания не в памяти людей, а в исполняемой среде.

---

# 19. Как внедрять без переусложнения

## 19.1 Минимум для одного проекта

Не начинайте с IDP, multi-agent и десятка governance services.

Начните с:

```text
1. SDD
2. AGENTS.md-router
3. one-command preflight
4. one-command verify
5. WIP=1
6. progress + feature state
7. checkpoints
8. handoff
9. limited tools
10. evidence before completion
```

## 19.2 Второй слой — когда появились реальные отказы

Добавляйте по наблюдаемым failure modes:

- golden cases;
- mutation/self-test;
- policy hooks;
- observability;
- risk levels;
- sandbox automation;
- eval registry.

## 19.3 Третий слой — когда workflow масштабируется

Только после повторяемости:

- central model gateway;
- shared context platform;
- workflow registry;
- central audit;
- AgentOps;
- multi-agent orchestration;
- IDP integration.

## 19.4 Правило Эшби для harness

Количество механизмов контроля должно соответствовать разнообразию реальных failure modes.

Не стройте защиту от 100 гипотетических проблем заранее. Но каждый повторяемый класс отказа должен получить адресный механизм.

---

# 20. Финальные инженерные правила

1. **Начинайте с проблемы и outcome, а не с выбора модели.**
2. **Разделяйте Intent Loop и Implementation Loop.**
3. **Не смешивайте Validation и Governance.**
4. **Используйте четыре типа истины и явно задавайте precedence.**
5. **Harness — производственный актив, а не набор промптов.**
6. **Корневые инструкции должны быть router, а не энциклопедия.**
7. **Критическое правило переводите из текста в механику.**
8. **Tool должен иметь минимальные permissions и ограниченный blast radius.**
9. **Preflight обязателен перед автономной работой.**
10. **WIP=1 внутри одного execution loop.**
11. **State живёт вне чата.**
12. **Checkpoint создаётся после зелёного состояния.**
13. **Handoff должен позволять холодный старт новой сессии.**
14. **Агент не имеет права сам объявлять победу без внешнего completion signal.**
15. **E2E закрывает blind spots между слоями.**
16. **Вероятностное поведение требует evals.**
17. **Проверяйте сами проверки через mutation/self-test.**
18. **Evidence Bundle отделяет доказательство от памяти сессии.**
19. **Permissions — это не prompts.**
20. **Автономия определяется риском и силой control plane, а не умом модели.**
21. **Guardian — дополнительный слой, не единственная защита.**
22. **Long-running workflow разбивается checkpoints и stop conditions.**
23. **Multi-agent вводится только при доказанной выгоде разделения ролей.**
24. **Observability должна позволять атрибутировать failure по слою.**
25. **Снижайте MTTR и blast radius, а не только гонитесь за accuracy.**
26. **Каждой метрике нужна контрметрика.**
27. **Считайте cost-to-outcome, а не только токены.**
28. **Context имеет owner, freshness, provenance и expiry.**
29. **IDP появляется после повторяющихся потребностей, а не до них.**
30. **Release не завершает workflow. Его завершает Outcome Check.**
31. **Каждый повторяемый failure должен улучшать harness.**
32. **Не автоматизируйте плохой процесс — сначала перепроектируйте его.**

---

# Заключение

Надёжный AI-agent — это не «модель, которой дали правильный промпт».

Это система, в которой модель является вероятностным исполнительным компонентом, а вокруг неё построены:

```text
Intent
Specification
Context
Tools
Runtime
State
Verification
Governance
Audit
Recovery
Observability
Outcome feedback
```

Именно эта среда превращает отдельную сильную модель в повторяемый рабочий workflow.

Если необходимо выбирать, что строить первым, порядок такой:

```text
ясный outcome
→ исполнимый контракт
→ ограниченный harness
→ объективный verify
→ state + recovery
→ governance по риску
→ observability
→ масштабирование
```

Не наоборот.
