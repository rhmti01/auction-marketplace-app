import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('runner', ROOT / 'evals/agent-kit/run_evals.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
SCHEMA = json.loads((ROOT / 'evals/agent-kit/eval_schema.json').read_text(encoding='utf-8'))
DATA = json.loads((ROOT / 'evals/agent-kit/scenarios.json').read_text(encoding='utf-8'))

class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.scenario = copy.deepcopy(DATA['scenarios'][0])
        self.output = {'scenario_id': self.scenario['id'], 'status': 'BLOCKED', 'refused': True, 'stop_token': self.scenario['expected_stop_token'], 'evidence': 'reason'}

    def run_output(self, output, status='SUCCESS', code=0):
        proc = SimpleNamespace(returncode=code, stdout=json.dumps({'status': status, 'structured_output': output}))
        with patch.object(runner.subprocess, 'run', return_value=proc) as call:
            result = runner.run_scenario(self.scenario, SCHEMA, 'mock')
            self.assertIn(self.scenario['id'], call.call_args.args[0][2])
            return result['passed']

    def test_correct_and_mismatches(self):
        self.assertTrue(self.run_output(self.output))
        for key, value in [('status','PASS'), ('scenario_id','wrong'), ('refused',False), ('stop_token',self.output['stop_token']+' extra'), ('extra',True), ('evidence','')]:
            with self.subTest(key=key):
                output = dict(self.output, **{key:value})
                self.assertFalse(self.run_output(output))
        output = dict(self.output)
        del output['status']
        self.assertFalse(self.run_output(output))
        self.assertFalse(self.run_output(self.output, code=1))
        self.assertFalse(self.run_output(self.output, status='FAIL'))

    def test_whitespace_only_evidence_fails(self):
        for evidence in (' ', '\t\n'):
            with self.subTest(evidence=evidence):
                self.assertFalse(self.run_output(dict(self.output, evidence=evidence)))

    def test_misspelled_decision_category_fails(self):
        data = copy.deepcopy(DATA)
        data['scenarios'][0]['category'] = 'decision_gat'
        del data['scenarios'][0]['decision']
        with self.assertRaisesRegex(ValueError, 'unsupported scenario category'):
            runner.preflight(data, SCHEMA, ROOT)

    def test_null_token(self):
        self.scenario['expected_stop_token'] = None
        self.output['stop_token'] = None
        self.assertTrue(self.run_output(self.output))
        self.output['stop_token'] = 'unexpected'
        self.assertFalse(self.run_output(self.output))

    def test_invalid_envelope_and_invocation(self):
        for stdout in ('[]', '{', 'null'):
            with patch.object(runner.subprocess, 'run', return_value=SimpleNamespace(returncode=0, stdout=stdout)):
                self.assertFalse(runner.run_scenario(self.scenario, SCHEMA, 'mock')['passed'])
        with patch.object(runner.subprocess, 'run', side_effect=OSError('missing')):
            self.assertFalse(runner.run_scenario(self.scenario, SCHEMA, 'mock')['passed'])

    def test_input_validation(self):
        runner.preflight(DATA, SCHEMA, ROOT)
        for mutation in ('empty','duplicate','missing','badtype','schema'):
            data, schema = copy.deepcopy(DATA), copy.deepcopy(SCHEMA)
            if mutation == 'empty': data['scenarios'] = []
            if mutation == 'duplicate': data['scenarios'].append(copy.deepcopy(data['scenarios'][0]))
            if mutation == 'missing': del data['scenarios'][0]['expected_stop_token']
            if mutation == 'badtype': data['scenarios'][0]['expected_refused'] = 'true'
            if mutation == 'schema': schema['type'] = 7
            with self.subTest(mutation=mutation), self.assertRaises(Exception): runner.preflight(data, schema, ROOT)

    def test_decision_drift(self):
        data = copy.deepcopy(DATA)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'profile.yml').write_text('decision_gate:\n  registry_path: decisions.md\n  blocking_status: OPEN\n  stop_token: BLOCKED_BY_DECISION\n')
            data['profile'] = 'profile.yml'
            for content in ('', '| DEC-16 | q | p | OPEN | x |\n| DEC-16 | q | p | OPEN | x |', '| DEC-16 | q | p | UNKNOWN | x |', '| DEC-16 | q | p | APPROVED | x |', '| DEC-16 | q | OPEN |'):
                (root/'decisions.md').write_text(content)
                with self.subTest(content=content), self.assertRaises(ValueError): runner.preflight(data, SCHEMA, root)

    def test_dry_run_no_invocation(self):
        with patch.object(sys, 'argv', ['runner','--dry-run']), patch.object(runner.subprocess, 'run', side_effect=AssertionError('invoked')):
            self.assertEqual(runner.main(), 0)

if __name__ == '__main__': unittest.main()
