# Источники и карта синтеза

## AI-Disrupt PDLC v2.0

Используются следующие архитектурные идеи:

- разделение Intent Loop и Implementation Loop;
- Validation Spine как сквозной контур доказательства корректности;
- Governance Mesh как сквозной контур permissions / policy / audit;
- Discovery before generation и Outcome Hypothesis;
- SDD / Agent Specification;
- Human Decision Map;
- risk-adaptive autonomy;
- Evidence Bundle;
- IDP, ADLC, AgentOps и AI SRE;
- контекст как управляемый производственный актив;
- cost-to-outcome и парные метрики;
- постепенное внедрение вместо big bang;
- российский enterprise/compliance слой и Policy-as-Code как архитектурный принцип.

## Harness Engineering / justxor/Harness_ru

Используются следующие инженерные идеи:

- harness как всё вокруг весов модели, что определяет надёжность исполнения;
- агент как замкнутый контур управления;
- пять подсистем: instructions, tools, runtime, state, verification;
- repository/runtime как фактическая реальность исполнения;
- instruction router вместо энциклопедии правил;
- контекст как ограниченный канал с шумом;
- WIP=1;
- initialization / preflight как отдельная фаза;
- progress, feature state, checkpoint и clean handoff;
- машинно-проверяемое постусловие вместо самооценки агента;
- E2E и исполняемые архитектурные правила;
- тестирование самого harness;
- golden tasks, mutation/self-test и drift checks;
- Loop Engineering и Graph Engineering;
- observability, MTTR, blast radius и управление энтропией.

## Новые связки этого манифеста

В этом репозитории добавлены собственные интеграционные конструкции:

1. Четыре типа истины: Intent Truth, Execution Truth, Work-State Truth, Proof Truth.
2. Единый workflow от Discovery до Outcome Check, где Harness является execution substrate, Validation Spine — proof plane, а Governance Mesh — control plane.
3. Правило преобразования текста в механику: critical instruction → template/schema/test/hook/policy/permission.
4. Единый Gate Model: Entry Gate → Action Gate → Completion Gate → Release Gate → Outcome Gate.
5. Разделение «способности модели» и «допустимой автономии»: автономия определяется риском действия и силой control plane, а не интеллектом модели.
