## Repro plan INC-9001
1. Call POST /checkout with valid cart in staging
2. Inject 300ms delay to payments-svc mock
3. Observe client timeout vs retry budget
