# Architecture

## Modules
- Auth: registration/login/JWT
- Practice: topics/problems/hints
- Submission: source-code submission and status
- Execution: isolated worker boundary
- Progress: submission analytics by topic
- Interview: Round 2 question bank
- Mock Tests: timed assessment orchestration
- Admin: problem, hint, testcase and interview CRUD

## API surface
- POST /api/auth/register
- POST /api/auth/login
- GET /api/problems
- GET /api/problems/{id}
- POST /api/submissions

Planned:
- GET /api/progress
- GET /api/interview/questions
- GET /api/mock-tests
- POST /api/mock-tests/{id}/start
- POST /api/mock-tests/{id}/submit
- Admin CRUD endpoints

## Problem visibility rule
The problem endpoint may return statement, constraints, visible examples and hints. It must never return hidden `input_data` or `expected_output`.

## Learning algorithm
Each submission contributes to topic accuracy. Weak topics generate more practice. Hints are progressive and can be tracked to measure independent solving ability.
