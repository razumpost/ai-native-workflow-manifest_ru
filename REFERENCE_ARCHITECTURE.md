# Reference Architecture

## Логические плоскости

```mermaid
flowchart TB
    U["Human / Product Owner"] --> I["Intent Plane\nDiscovery + Outcome + SDD"]
    I --> O["Orchestration / Agent Runtime"]

    subgraph H[Harness / Execution Plane]
      C[Context]
      T[Tools]
      R[Runtime / Sandbox]
      S[State]
      V[Verification]
    end

    O --> H
    H --> X["Repository / CRM / External Systems"]

    subgraph P[Proof Plane]
      E[Tests / Evals / E2E]
      EB[Evidence Bundle]
      TEL[Telemetry]
    end

    X --> P
    P --> O

    subgraph G[Control Plane]
      ID[Identity]
      POL[Policy-as-Code]
      PERM[Permissions]
      AUD[Audit]
      APP[Approval / Escalation]
    end

    O --> G
    G --> X
    P --> G
```

## Принцип разделения

- Intent Plane определяет желаемое изменение.
- Execution Plane выполняет ограниченные действия.
- Proof Plane доказывает результат.
- Control Plane определяет допустимость действия.

Ни один plane не должен подменять другой.

## Канонический lifecycle

```text
INTAKE
→ DISCOVERY
→ OUTCOME
→ SPECIFICATION
→ PREFLIGHT
→ EXECUTION(WIP=1)
→ VERIFICATION
→ EVIDENCE
→ GOVERNANCE GATE
→ RELEASE/ACTION
→ OBSERVATION
→ OUTCOME CHECK
→ HARNESS UPDATE
```

## Runtime boundary

Рекомендуется разделять:

```text
Agent reasoning
        ↓
Tool adapter / policy hook
        ↓
Permission boundary
        ↓
Target system
```

Не подключать LLM напрямую к привилегированному API, если можно поставить детерминированный adapter.
