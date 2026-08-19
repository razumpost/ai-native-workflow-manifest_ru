# Quick Start: минимальный рабочий AI-agent workflow

Это не демо и не учебное упражнение. Ниже — минимальный каркас, с которого имеет смысл начинать реальный проект.

## 1. Зафиксируйте четыре артефакта

Создайте:

```text
spec/DISCOVERY.md
spec/OUTCOME_HYPOTHESIS.md
spec/SDD.md
spec/HUMAN_DECISION_MAP.md
```

Возьмите шаблоны из `templates/`.

Пока нет SDD и критериев завершения, не переходите к автономной реализации.

## 2. Создайте корневой контракт агента

В корне проекта нужен короткий `AGENTS.md`.

Он должен отвечать на пять вопросов:

1. Что это за система?
2. Где authoritative sources?
3. Какие команды запуска/проверки?
4. Что запрещено?
5. Где смотреть текущее состояние?

Не превращайте его в книгу. Длинные правила выносите в `docs/` или, лучше, в исполняемые проверки.

## 3. Создайте состояние работы

```text
.agent/progress.md
.agent/feature-list.json
.agent/session-handoff.md
```

Одна активная единица работы. Не несколько.

## 4. Создайте preflight

Одна команда должна проверить предусловия.

Минимум:

```text
environment ready
baseline known
required services reachable
active task exactly one
correct branch / sandbox
policy profile loaded
```

## 5. Создайте verify

Одна команда должна ответить: работа готова или нет.

Например:

```bash
make verify
```

Она может агрегировать lint, types, unit, integration, contracts, E2E и evals.

## 6. Ограничьте tools

Не давайте универсальный полный доступ, если можно дать узкий tool.

Для рискованных действий:

- dry-run;
- idempotency key;
- expected version;
- timeout;
- permission boundary;
- audit;
- explicit approval.

## 7. Запустите WIP=1 loop

```text
load state
→ inspect
→ plan minimal change
→ act
→ verify
→ minimal repair if needed
→ verify
→ checkpoint
→ update state
```

Если repair budget исчерпан — stop/escalate.

## 8. Перед «готово» соберите Evidence Bundle

Скопируйте `templates/EVIDENCE_BUNDLE.md`.

## 9. Перед внешним действием примените Governance Gate

Проверить:

- risk class;
- permissions;
- approval;
- rollback;
- audit.

## 10. После release измерьте outcome

Не закрывайте работу только по факту deploy.

Сравните baseline, target и counter-metric.

---

## Автоматическая проверка каркаса

```bash
python3 scripts/harness_check.py --root /path/to/project
```

Создать недостающие базовые файлы без перезаписи существующих:

```bash
python3 scripts/bootstrap_harness.py --root /path/to/project
```

После этого переходите к полной архитектуре в [`MANIFEST.md`](MANIFEST.md).
