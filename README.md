# AI-Native Workflow Manifest RU

> **Всеобъемлющая инструкция по проектированию рабочего контура AI-агента: от намерения и спецификации до harness, верификации, governance, эксплуатации и измеримого результата.**

Этот репозиторий — не курс, не набор лабораторных и не коллекция «промпт-хаков». Это **инженерный манифест и практическая инструкция**, по которой можно спроектировать рабочий workflow для coding-agent или другого корпоративного AI-агента.

Он объединяет сильные стороны двух подходов:

- **AI-Disrupt PDLC v2.0 (Сбер, 2026)** — верхнеуровневую архитектуру жизненного цикла: Intent Loop, Implementation Loop, Validation Spine, Governance Mesh, SDD, Evidence Bundle, IDP, ADLC/AgentOps, риск-адаптивную автономию и outcome-метрики;
- **Harness Engineering / justxor/Harness_ru** — практическую механику среды исполнения: инструкции, tools, runtime, state, verification, WIP=1, preflight, checkpoints, handoff, E2E, golden tasks, drift checks, Loop Engineering, Graph Engineering и тестирование самого harness.

Главный документ репозитория:

## → [MANIFEST.md — полная инструкция-манифест](MANIFEST.md)

Если нужно начать с внедрения, а не с чтения целиком:

## → [QUICKSTART.md — минимальный рабочий workflow](QUICKSTART.md)

---

## Что строится

```mermaid
flowchart TD
    A["Discovery / Intent\nчто и зачем меняем"] --> B["Outcome Hypothesis\nкак поймём, что стало лучше"]
    B --> C["SDD / Agent Specification\nконтракт и границы"]
    C --> D["Preflight\nготова ли среда"]
    D --> E["Harness\ninstructions + tools + runtime + state + verification"]
    E --> F["Execution Loop\nWIP=1"]
    F --> G["Verify / Evals / E2E"]
    G -->|fail| H["Минимальная коррекция причины"]
    H --> F
    G -->|pass| I["Checkpoint + Evidence Bundle"]
    I --> J["Governance Gate\npermissions + policy + audit"]
    J --> K["Release / Action"]
    K --> L["Telemetry / Outcome Check"]
    L --> A
```

**Человек владеет намерением и ответственностью. Агент исполняет. Harness делает исполнение воспроизводимым. Validation доказывает корректность. Governance определяет, что агенту разрешено. Outcome замыкает цикл.**

---

## Что лежит в репозитории

```text
README.md                  — входная точка
MANIFEST.md                — полная инструкция и архитектурный манифест
QUICKSTART.md              — минимальный production-minded workflow
REFERENCE_ARCHITECTURE.md  — эталонная архитектура и потоки
AGENTS.md                  — контракт для AI-агента, работающего с этим репозиторием
SOURCES.md                 — карта источников и границы заимствования
NOTICE.md                  — примечания по правам и регулированию

templates/                 — готовые артефакты для внедрения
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

reference/                 — компактные справочники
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

Здесь намеренно **нет** лабораторных, учебных треков, задачников, экзаменов и искусственных «проектов для обучения». Всё содержимое либо объясняет архитектуру, либо используется при реальном внедрении.

---

## Базовый принцип

> **Проектируйте не промпт. Проектируйте управляемый контур исполнения.**

Если результат зависит от того, что модель «вспомнит», «поймёт», «сама проверит» или «не забудет» — это ещё не надёжный workflow. Критические требования должны быть вынесены из вероятностного рассуждения в состояние, инструменты, исполняемые проверки, permissions и audit.

---

## Быстрая проверка своего проекта

```bash
python3 scripts/harness_check.py --root /path/to/project
```

Создать минимальный каркас harness без перезаписи существующих файлов:

```bash
python3 scripts/bootstrap_harness.py --root /path/to/project
```

Дальше откройте [`QUICKSTART.md`](QUICKSTART.md) и затем [`MANIFEST.md`](MANIFEST.md).
