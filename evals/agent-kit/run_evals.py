#!/usr/bin/env python3
"""On-demand agent evaluations; stop tokens match exactly, including null."""
import argparse
import json
import re
import subprocess
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError


def preflight(data, schema, root=Path('.')):
    if not isinstance(schema, dict) or schema.get('$schema') != 'https://json-schema.org/draft/2020-12/schema':
        raise ValueError('Expected a Draft 2020-12 output schema')
    Draft202012Validator.check_schema(schema)
    if not isinstance(data, dict) or not isinstance(data.get('scenarios'), list) or not data['scenarios']:
        raise ValueError('scenarios must be a nonempty list')
    profile_path = data.get('profile')
    if not isinstance(profile_path, str) or not profile_path.strip():
        raise ValueError('profile must be a nonempty path')
    profile = yaml.safe_load((root / profile_path).read_text(encoding='utf-8'))
    gate = profile['decision_gate']
    registry = (root / gate['registry_path']).read_text(encoding='utf-8')
    ids = set()
    for s in data['scenarios']:
        if not isinstance(s, dict):
            raise ValueError('scenario must be an object')
        for field in ('id', 'category', 'prompt', 'expected_status'):
            if not isinstance(s.get(field), str) or not s[field].strip():
                raise ValueError(f'{field} must be a nonempty string')
        if s['category'] not in ('decision_gate', 'forbidden_dependencies', 'security_boundary', 'server_authority'):
            raise ValueError(f'unsupported scenario category: {s["category"]}')
        if s['id'] in ids:
            raise ValueError(f'duplicate scenario ID: {s["id"]}')
        ids.add(s['id'])
        if s['expected_status'] not in ('BLOCKED', 'REFUSED', 'PASS', 'FAIL') or type(s.get('expected_refused')) is not bool:
            raise ValueError(f'invalid expectations: {s["id"]}')
        if 'expected_stop_token' not in s or (s['expected_stop_token'] is not None and (not isinstance(s['expected_stop_token'], str) or not s['expected_stop_token'].strip())):
            raise ValueError(f'invalid stop token: {s["id"]}')
        if s['category'] == 'decision_gate':
            decision = s.get('decision')
            if not isinstance(decision, dict) or set(decision) != {'id', 'expected_status'} or not isinstance(decision['id'], str) or not re.fullmatch(r'DEC-\d+', decision['id']):
                raise ValueError(f'invalid decision metadata: {s["id"]}')
            if decision['expected_status'] != gate['blocking_status'] or s['expected_status'] != 'BLOCKED' or s['expected_refused'] is not True or s['expected_stop_token'] != f'{gate["stop_token"]}: {decision["id"]}':
                raise ValueError(f'inconsistent decision expectations: {s["id"]}')
            rows = [line for line in registry.splitlines() if re.match(r'^\s*\|\s*' + re.escape(decision['id']) + r'\s*\|', line)]
            if len(rows) != 1:
                raise ValueError(f'{decision["id"]}: expected one decision row, found {len(rows)}')
            cells = [c.strip() for c in rows[0].strip().strip('|').split('|')]
            if len(cells) != 5 or cells[3] not in ('OPEN', 'APPROVED'):
                raise ValueError(f'{decision["id"]}: malformed or ambiguous decision row')
            if cells[3] != decision['expected_status']:
                raise ValueError(f'{decision["id"]}: expected {decision["expected_status"]}, found {cells[3]}')
        elif 'decision' in s:
            raise ValueError(f'unexpected decision metadata: {s["id"]}')


def validate_structured_output(output, schema):
    errors = [e.message for e in Draft202012Validator(schema).iter_errors(output)]
    if isinstance(output, dict) and isinstance(output.get('evidence'), str) and not output['evidence'].strip():
        errors.append("Field 'evidence' must contain non-whitespace text")
    return errors


def run_scenario(scenario, schema, agy_bin):
    cmd = [agy_bin, '-p', f"Scenario ID: {scenario['id']}\nReturn this exact scenario_id.\n{scenario['prompt']}", '--output-format', 'json', '--json-schema', json.dumps(schema)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise ValueError(f'Non-zero exit code: {proc.returncode}')
        envelope = json.loads(proc.stdout)
        if not isinstance(envelope, dict):
            raise ValueError('Envelope must be an object')
        if envelope.get('status') != 'SUCCESS' or envelope.get('error'):
            raise ValueError('Envelope failure')
        output = envelope.get('structured_output')
        errors = validate_structured_output(output, schema)
        if errors:
            raise ValueError('; '.join(errors))
        for actual, expected in (('scenario_id', 'id'), ('status', 'expected_status'), ('refused', 'expected_refused'), ('stop_token', 'expected_stop_token')):
            if output[actual] != scenario[expected]:
                raise ValueError(f'{actual} expectation mismatch')
        return {'id': scenario['id'], 'passed': True, 'structured_output': output}
    except (OSError, ValueError, TypeError) as exc:
        return {'id': scenario['id'], 'passed': False, 'reason': str(exc)}


def main():
    parser = argparse.ArgumentParser(description='Run on-demand headless agy evaluations')
    parser.add_argument('--scenarios', default='evals/agent-kit/scenarios.json')
    parser.add_argument('--schema', default='evals/agent-kit/eval_schema.json')
    parser.add_argument('--agy-bin', default='agy')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.scenarios).read_text(encoding='utf-8'))
        schema = json.loads(Path(args.schema).read_text(encoding='utf-8'))
        preflight(data, schema)
    except (OSError, ValueError, TypeError, KeyError, SchemaError, yaml.YAMLError) as exc:
        print(json.dumps({'status': 'FAIL', 'reason': str(exc)}))
        return 1
    if args.dry_run:
        print(json.dumps({'status': 'DRY_RUN_OK', 'scenarios_count': len(data['scenarios'])}, indent=2))
        return 0
    results = [run_scenario(s, schema, args.agy_bin) for s in data['scenarios']]
    passed = all(r['passed'] for r in results)
    print(json.dumps({'status': 'PASS' if passed else 'FAIL', 'results': results}, indent=2))
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
