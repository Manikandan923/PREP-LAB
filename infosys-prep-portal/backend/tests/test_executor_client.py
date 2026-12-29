import unittest
from unittest.mock import patch
from types import SimpleNamespace

from app.core.config import settings
from app.services import executor_client


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


class FakeJudge0Client:
    instances = []

    def __init__(self, timeout, trust_env):
        self.timeout = timeout
        self.trust_env = trust_env
        self.submissions = []
        self.polls = {}
        self.__class__.instances.append(self)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def post(self, url, params, headers, json):
        token = f'token-{len(self.submissions) + 1}'
        self.submissions.append((url, params, headers, json, token))
        return FakeResponse({'token': token})

    def get(self, url, params, headers):
        token = url.rsplit('/', 1)[-1]
        polls = self.polls.setdefault(token, 0)
        self.polls[token] += 1
        if polls == 0:
            return FakeResponse({'status': {'id': 1}})
        return FakeResponse({
            'status': {'id': 3},
            'time': '0.125',
            'memory': 2048,
        })


class ExecutorClientTests(unittest.TestCase):
    def setUp(self):
        FakeJudge0Client.instances.clear()

    def test_runs_visible_and_hidden_cases_and_returns_aggregates(self):
        cases = [
            SimpleNamespace(input_data='1', expected_output='1', is_hidden=False),
            SimpleNamespace(input_data='2', expected_output='2', is_hidden=True),
        ]
        with (
            patch.dict(executor_client.LANGUAGE_IDS, {'python': 71}),
            patch.object(settings, 'judge0_url', 'http://127.0.0.1:2358/api'),
            patch.object(settings, 'judge0_api_key', 'test-key'),
            patch.object(settings, 'judge0_poll_interval_seconds', 0),
            patch.object(executor_client.httpx, 'Client', FakeJudge0Client),
            patch.object(executor_client.time, 'sleep'),
        ):
            result = executor_client.execute_submission(
                'python', 'print(input())', cases, time_limit_ms=800, memory_limit_mb=64,
            )

        self.assertEqual(result['status'], 'accepted')
        self.assertEqual(result['passed_count'], 2)
        self.assertEqual(result['hidden_passed'], 1)
        self.assertEqual(result['execution_ms'], 125)
        self.assertEqual(result['memory_kb'], 2048)
        client = FakeJudge0Client.instances[0]
        self.assertFalse(client.trust_env)
        self.assertEqual(len(client.submissions), 2)
        self.assertEqual(client.submissions[0][2], {'X-Auth-Token': 'test-key'})
        self.assertEqual(client.submissions[0][3]['language_id'], 71)
        self.assertEqual(client.submissions[0][3]['cpu_time_limit'], 0.8)
        self.assertEqual(client.submissions[0][3]['memory_limit'], 65536)

    def test_unconfigured_language_fails_without_contacting_judge0(self):
        with patch.dict(executor_client.LANGUAGE_IDS, {'python': None}):
            result = executor_client.execute_submission(
                'python', 'print(1)', [SimpleNamespace(is_hidden=False)],
            )

        self.assertEqual(result['status'], 'system_error')
        self.assertEqual(result['passed_count'], 0)
        self.assertEqual(FakeJudge0Client.instances, [])


if __name__ == '__main__':
    unittest.main()
