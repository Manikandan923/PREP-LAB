# Isolated Code Executor

The API delegates source execution to a separately deployed Judge0 instance. It
does not run submitted code inside the FastAPI process.

Configure these backend environment variables after deploying a trusted,
self-hosted Judge0 service:

- `JUDGE0_URL`: HTTPS base URL for the Judge0 API (HTTP is accepted only for
  loopback development).
- `JUDGE0_API_KEY`: optional Judge0 authentication token.
- `JUDGE0_AUTH_HEADER`: token header name; defaults to `X-Auth-Token`.
- `JUDGE0_PYTHON_ID`, `JUDGE0_JAVA_ID`, `JUDGE0_CPP_ID`,
  `JUDGE0_JAVASCRIPT_ID`, and `JUDGE0_C_ID`: language IDs returned by that
  Judge0 instance's `/languages` endpoint.

Set resource limits on each problem; the API passes those as Judge0 CPU and
memory limits, capped by the backend's configured maximums. Judge0 controls
network access on its worker. Keep `ENABLE_NETWORK=false` and
`ALLOW_ENABLE_NETWORK=false` in `judge0.conf`, and secure the Judge0 API so only
the application server can reach it. Judge0's standard Docker deployment runs
workers as privileged containers, so isolate the executor hosts and follow the
upstream hardening guidance before exposing them.

Use an operator-controlled Judge0 instance. Submitted code and test inputs are
sent to that instance; do not point this integration at a third-party execution
service unless users have been informed and the service is approved to process
their code and assessment data.

The API polls each test separately and returns aggregate verdicts only. Hidden
inputs and expected outputs stay in the application database and are never
included in browser responses. Without Judge0 URL and language IDs configured,
run and submit return the existing safe `system_error` verdict.
