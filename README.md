# AI-Native Workflow Manifest RU

> **Всеобъемлющая инструкция по проектированию рабочего контура AI-агента: от намерения и спецификации до harness, верификации, governance, эксплуатации и измеримого результата.**

Этот репозиторий — **не курс** и не набор лабораторных. Это большая инженерная инструкция-манифест, по которой можно проектировать и проверять workflow для coding-agent или другого корпоративного AI-агента.

Он объединяет два уровня:

- **AI-Disrupt PDLC v2.0 (Сбер, 2026)** — Intent Loop, Implementation Loop, Validation Spine, Governance Mesh, SDD, Evidence Bundle, IDP, ADLC/AgentOps, риск-адаптивная автономия и outcome-метрики;
- **Harness Engineering / justxor/Harness_ru** — инструкции, tools, runtime, state, verification, WIP=1, preflight, checkpoints, handoff, E2E, golden cases, drift checks, Loop Engineering, Graph Engineering и тестирование самого harness.

---

# Читать

### → [MANIFEST.md — полная инструкция-манифест](MANIFEST.md)

### → [QUICKSTART.md — минимальный рабочий workflow](QUICKSTART.md)

### → [REFERENCE_ARCHITECTURE.md — эталонная архитектура](REFERENCE_ARCHITECTURE.md)

---

# Оглавление манифеста

1. [Что именно мы проектируем](MANIFEST.md#1-что-именно-мы-проектируем)
2. [Четыре контура системы](MANIFEST.md#2-четыре-контура-системы)
3. [Четыре типа истины](MANIFEST.md#3-четыре-типа-истины)
4. [От задачи к исполнимому контракту](MANIFEST.md#4-от-задачи-к-исполнимому-контракту)
5. [Архитектура harness](MANIFEST.md#5-архитектура-harness)
6. [Инструкции и контекст](MANIFEST.md#6-инструкции-и-контекст)
7. [Tools и runtime](MANIFEST.md#7-tools-и-runtime)
8. [State, WIP=1, checkpoints и handoff](MANIFEST.md#8-state-wip1-checkpoints-и-handoff)
9. [Verification и Validation Spine](MANIFEST.md#9-verification-и-validation-spine)
10. [Governance Mesh и автономия](MANIFEST.md#10-governance-mesh-и-автономия)
11. [Long-running, Loop Engineering и Graph Engineering](MANIFEST.md#11-long-running-loop-engineering-и-graph-engineering)
12. [Multi-agent системы](MANIFEST.md#12-multi-agent-системы)
13. [Observability, AgentOps и AI SRE](MANIFEST.md#13-observability-agentops-и-ai-sre)
14. [Метрики и экономика](MANIFEST.md#14-метрики-и-экономика)
15. [Платформенный слой и IDP](MANIFEST.md#15-платформенный-слой-и-idp)
16. [Российский enterprise-контур](MANIFEST.md#16-российский-enterprise-контур)
17. [Антипаттерны](MANIFEST.md#17-антипаттерны)
18. [Эталонный workflow от запроса до outcome](MANIFEST.md#18-эталонный-workflow-от-запроса-до-outcome)
19. [Как внедрять без переусложнения](MANIFEST.md#19-как-внедрять-без-переусложнения)
20. [Финальные инженерные правила](MANIFEST.md#20-финальные-инженерные-правила)

> Внутри `MANIFEST.md` это же оглавление находится в начале документа. На GitHub справа сверху также доступен встроенный **Outline**, но основная навигация специально продублирована здесь, чтобы не зависеть от интерфейса GitHub.

---

# Что строится

```mermaid
flowchart TB
    A["Discovery / Intent<br/>что и зачем меняем"] --> B["Outcome Hypothesis<br/>как поймём, что стало лучше"]
    B --> C["SDD / Agent Specification<br/>контракт, ограничения и критерии"]
    C --> D["Preflight<br/>готова ли среда"]
    D --> E["Harness<br/>instructions · tools · runtime · state · verification"]
    E --> F["Execution Loop<br/>WIP = 1"]
    F --> G["Verify · Evals · E2E"]
    G -->|FAIL| H["Минимальная коррекция причины"]
    H --> F
    G -->|PASS| I["Checkpoint<br/>Evidence Bundle"]
    I --> J["Governance Gate<br/>permissions · policy · audit"]
    J --> K["Release / External Action"]
    K --> L["Telemetry<br/>Outcome Check"]
    L --> A
```

Текстовая версия той же схемы — если Mermaid не отрисовывается в конкретном браузере:

```text
DISCOVERY / INTENT
        ↓
OUTCOME HYPOTHESIS
        ↓
SDD / AGENT SPECIFICATION
        ↓
PREFLIGHT
        ↓
HARNESS
instructions + tools + runtime + state + verification
        ↓
EXECUTION LOOP · WIP=1
        ↓
VERIFY / EVALS / E2E
   ↙ FAIL        PASS ↘
CORRECTION      CHECKPOINT
   ↖                ↓
                EVIDENCE BUNDLE
                     ↓
                GOVERNANCE GATE
                     ↓
                RELEASE / ACTION
                     ↓
                TELEMETRY
                     ↓
                OUTCOME CHECK
                     ↓
             обратно в DISCOVERY
```

**Человек владеет намерением и ответственностью. Агент исполняет. Harness делает исполнение воспроизводимым. Validation доказывает корректность. Governance определяет, что агенту разрешено. Outcome замыкает цикл.**

---

# Карта системы

| Слой | Главный вопрос | Основные артефакты / механизмы |
|---|---|---|
| **Intent** | Что и зачем меняем? | Discovery, Outcome Hypothesis, SDD, Human Decision Map |
| **Execution** | Как агент выполняет работу? | Harness, tools, runtime, WIP=1, state, checkpoints |
| **Validation** | Правильно ли сделано? | preflight, tests, contracts, E2E, evals, Evidence Bundle |
| **Governance** | Разрешено ли это действие? | identity, permissions, policy-as-code, approval, audit |
| **Operations** | Что происходит после запуска? | observability, AgentOps, AI SRE, drift, recovery |
| **Outcome** | Изменилась ли реальная система к лучшему? | baseline, target, paired metrics, outcome check |

---

# Рабочие ворота workflow

```text
ENTRY GATE       → можно ли начинать работу?
ACTION GATE      → разрешено ли конкретное действие?
COMPLETION GATE  → доказана ли готовность work item?
RELEASE GATE     → можно ли менять production / внешнюю систему?
OUTCOME GATE     → принесло ли изменение ожидаемую пользу?
```

Подробнее: [`reference/gates.md`](reference/gates.md).

---

# Что лежит в репозитории

```text
README.md                  — входная точка, оглавление и карта
MANIFEST.md                — полная инструкция и архитектурный манифест
QUICKSTART.md              — минимальный production-minded workflow
REFERENCE_ARCHITECTURE.md  — эталонная архитектура и потоки
AGENTS.md                  — контракт для AI-агента, работающего с репозиторием
SOURCES.md                 — карта источников и границы заимствования
NOTICE.md                  — примечания по правам и регулированию

templates/                 — готовые рабочие артефакты
  DISCOVERY.md
  OUTCOME_HYPOTHESIS.md
  SDD.md
  AGENT_TASK.md
  HUMAN_DECISION_MAP.md
  PROGRESS.md
  FEATURE_LIST.example.json
  HANDOFF.md
  EVIDENCE_BUNDLE.md
  POLICY.md
  FAILURE_RECORD.md
  RUNBOOK.md

reference/                 — оперативные справочники
  repository-layout.md
  gates.md
  autonomy-levels.md
  glossary.md

scripts/                   — минимальная механизация harness
  bootstrap_harness.py
  harness_check.py

.github/workflows/
  harness-check.yml        — CI-проверка структуры harness
```

Здесь намеренно **нет** лабораторных, учебных треков, задачников, экзаменов и искусственных учебных проектов. Всё содержимое либо объясняет архитектуру, либо используется при реальном внедрении.

---

# Базовый принцип

> **Проектируйте не промпт. Проектируйте управляемый контур исполнения.**

Если результат зависит от того, что модель «вспомнит», «сама поймёт», «сама проверит» или «не забудет» — это ещё не надёжный workflow. Критические требования должны быть вынесены из вероятностного рассуждения в state, tools, исполняемые проверки, permissions и audit.

---

# Быстрая проверка своего проекта

Проверить наличие базовых конструкций harness:

```bash
python3 scripts/harness_check.py --root /path/to/project
```

Создать минимальный каркас без перезаписи существующих файлов:

```bash
python3 scripts/bootstrap_harness.py --root /path/to/project
```

После этого:

1. [`QUICKSTART.md`](QUICKSTART.md) — собрать минимальный рабочий контур.
2. [`MANIFEST.md`](MANIFEST.md) — пройти полную архитектуру и правила.
3. [`REFERENCE_ARCHITECTURE.md`](REFERENCE_ARCHITECTURE.md) — сверить итоговую архитектуру.
4. [`reference/gates.md`](reference/gates.md) — проверить ворота и права.
5. [`reference/glossary.md`](reference/glossary.md) — расшифровка терминов.
