"""Judge0 client for isolated code execution."""
from __future__ import annotations

import logging
import time
from collections.abc import Sequence
from typing import Any
from urllib.parse import quote, urljoin, urlparse

import httpx

from ..core.config import settings

logger = logging.getLogger(__name__)

LANGUAGE_IDS = {
    'python': settings.judge0_python_id,
    'java': settings.judge0_java_id,
    'cpp': settings.judge0_cpp_id,
    'javascript': settings.judge0_javascript_id,
    'c': settings.judge0_c_id,
}
PENDING_STATUSES = {1, 2}
RESULT_STATUSES = {
    3: 'accepted',
    4: 'wrong_answer',
    5: 'timeout',
    6: 'compile_error',
    7: 'runtime_error',
    8: 'runtime_error',
    9: 'runtime_error',
    10: 'runtime_error',
    11: 'runtime_error',
    12: 'runtime_error',
}
MAX_TEST_CASES = 100


def _configured_base_url() -> str:
    if not settings.judge0_url:
        raise ValueError('JUDGE0_URL is not configured')
    parsed = urlparse(settings.judge0_url)
    if not parsed.netloc or parsed.username or parsed.password or parsed.query or parsed.fragment or (
        parsed.scheme != 'https'
        and not (parsed.scheme == 'http' and parsed.hostname in {'localhost', '127.0.0.1', '::1'})
    ):
        raise ValueError('JUDGE0_URL must use HTTPS or a loopback HTTP address')
    return settings.judge0_url.rstrip('/') + '/'


def _status_id(payload: dict[str, Any]) -> int | None:
    status = payload.get('status')
    if isinstance(status, dict):
        value = status.get('id')
        return value if isinstance(value, int) else None
    return None


def _run_case(
    client: httpx.Client,
    base_url: str,
    headers: dict[str, str],
    language_id: int,
    source_code: str,
    case: Any,
    time_limit_ms: int,
    memory_limit_mb: int,
) -> dict[str, Any]:
    submission_url = urljoin(base_url, 'submissions')
    response = client.post(
        submission_url,
        params={'base64_encoded': 'false', 'wait': 'false'},
        headers=headers,
        json={
            'source_code': source_code,
            'language_id': language_id,
            'stdin': case.input_data,
            'expected_output': case.expected_output,
            'cpu_time_limit': min(max(time_limit_ms, 100) / 1000, settings.judge0_max_cpu_time_seconds),
            'memory_limit': min(max(memory_limit_mb, 16) * 1024, settings.judge0_max_memory_kb),
        },
    )
    response.raise_for_status()
    submission = response.json()
    token = submission.get('token') if isinstance(submission, dict) else None
    if not isinstance(token, str) or not token:
        raise ValueError('Judge0 did not return a submission token')

    result_url = urljoin(base_url, f'submissions/{quote(token, safe="")}')
    deadline = time.monotonic() + settings.judge0_poll_timeout_seconds
    while True:
        result_response = client.get(
            result_url,
            params={
                'base64_encoded': 'false',
                'fields': 'status,time,memory',
            },
            headers=headers,
        )
        result_response.raise_for_status()
        result = result_response.json()
        if not isinstance(result, dict):
            raise ValueError('Judge0 returned an invalid result')
        status_id = _status_id(result)
        if status_id not in PENDING_STATUSES:
            if status_id not in RESULT_STATUSES and status_id not in {13, 14}:
                raise ValueError('Judge0 returned an unknown result status')
            elapsed_ms = round(float(result['time']) * 1000) if result.get('time') is not None else None
            memory_kb = int(result['memory']) if result.get('memory') is not None else None
            return {
                'status': RESULT_STATUSES.get(status_id, 'system_error'),
                'execution_ms': elapsed_ms,
                'memory_kb': memory_kb,
            }
        if time.monotonic() >= deadline:
            raise TimeoutError('Timed out waiting for Judge0 evaluation')
        time.sleep(min(settings.judge0_poll_interval_seconds, max(deadline - time.monotonic(), 0)))


def execute_submission(
    language: str,
    source_code: str,
    cases: Sequence[Any],
    time_limit_ms: int = 1000,
    memory_limit_mb: int = 256,
) -> dict[str, Any]:
    language_id = LANGUAGE_IDS.get(language)
    if language_id is None:
        logger.error('Judge0 language ID is not configured for %s', language)
        return {'status': 'system_error', 'passed_count': 0, 'hidden_passed': 0}
    if not cases:
        return {'status': 'system_error', 'passed_count': 0, 'hidden_passed': 0}
    if len(cases) > MAX_TEST_CASES:
        logger.error('Refusing to submit %s cases to Judge0; maximum is %s', len(cases), MAX_TEST_CASES)
        return {'status': 'system_error', 'passed_count': 0, 'hidden_passed': 0}

    try:
        base_url = _configured_base_url()
        headers = {}
        if settings.judge0_api_key:
            headers[settings.judge0_auth_header] = settings.judge0_api_key
        with httpx.Client(timeout=settings.judge0_http_timeout_seconds, trust_env=False) as client:
            passed_count = 0
            hidden_passed = 0
            execution_times: list[int] = []
            memory_usages: list[int] = []
            final_status = 'accepted'
            for case in cases:
                result = _run_case(
                    client,
                    base_url,
                    headers,
                    language_id,
                    source_code,
                    case,
                    time_limit_ms,
                    memory_limit_mb,
                )
                if result['execution_ms'] is not None:
                    execution_times.append(result['execution_ms'])
                if result['memory_kb'] is not None:
                    memory_usages.append(result['memory_kb'])
                if result['status'] != 'accepted':
                    final_status = result['status']
                    break
                passed_count += 1
                if case.is_hidden:
                    hidden_passed += 1
            return {
                'status': final_status,
                'passed_count': passed_count,
                'hidden_passed': hidden_passed,
                'execution_ms': max(execution_times, default=None),
                'memory_kb': max(memory_usages, default=None),
            }
    except (httpx.HTTPError, TimeoutError, ValueError, KeyError, TypeError) as error:
        logger.warning('Judge0 evaluation failed: %s', error)
        return {'status': 'system_error', 'passed_count': 0, 'hidden_passed': 0}
