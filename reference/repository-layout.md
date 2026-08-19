# Рекомендуемая структура рабочего проекта

```text
project/
├── AGENTS.md
├── Makefile
├── spec/
│   ├── DISCOVERY.md
│   ├── OUTCOME_HYPOTHESIS.md
│   ├── SDD.md
│   └── HUMAN_DECISION_MAP.md
├── .agent/
│   ├── progress.md
│   ├── feature-list.json
│   └── session-handoff.md
├── docs/
│   ├── architecture.md
│   ├── decisions/
│   └── policies/
├── scripts/
│   ├── preflight.*
│   └── verify.*
├── evals/
│   ├── capability.*
│   ├── regression.*
│   └── safety.*
├── evidence/
├── runbooks/
└── src/ ...
```

Это ориентир, а не обязательная файловая конвенция. Важны функции, а не имена каталогов.
