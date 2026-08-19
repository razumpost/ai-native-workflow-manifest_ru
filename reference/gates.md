# Gate Model

## Entry Gate

Можно ли начинать работу?

- задача определена;
- risk class присвоен;
- SDD достаточно полон;
- environment готов;
- baseline известен.

## Action Gate

Можно ли совершить конкретное действие?

- tool разрешён;
- scope соблюдён;
- permission есть;
- policy разрешает;
- approval получен, если требуется.

## Completion Gate

Можно ли считать единицу работы завершённой?

- postconditions pass;
- required tests/evals pass;
- E2E pass, если нужен;
- status согласован с proof.

## Release Gate

Можно ли изменить внешнюю/production систему?

- Evidence Bundle готов;
- rollback готов;
- audit включён;
- rollout plan соответствует риску.

## Outcome Gate

Принесло ли изменение полезный результат?

- измерено после release;
- сравнение с baseline;
- counter-metric не ухудшилась сверх допуска.
