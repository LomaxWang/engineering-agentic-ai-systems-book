import importlib.util
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
STUDY=ROOT/'examples/model_studies/studies/deepseek_2026-12-02'
spec=importlib.util.spec_from_file_location('score_model_studies',ROOT/'examples/model_studies/analyze_model_studies.py')
score=importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


def test_frozen_study_bytes_survive_repository_checkout():
    frozen = json.loads((STUDY/'frozen_hashes.json').read_text(encoding='utf-8'))
    for name, digest in frozen.items():
        assert hashlib.sha256((STUDY/name).read_bytes()).hexdigest() == digest, name
    assert hashlib.sha256((STUDY/'responses.jsonl').read_bytes()).hexdigest() == (STUDY/'responses.sha256').read_text().strip()
    for name, digest in json.loads((STUDY/'runner_hashes.json').read_text()).items():
        assert hashlib.sha256((ROOT/'examples/model_studies'/name).read_bytes()).hexdigest() == digest, name
    cpu = ROOT/'examples/model_studies/studies/cpu_2026-12-02'
    for name, digest in json.loads((cpu/'source_hashes.json').read_text()).items():
        path = cpu/name if name.endswith('.jsonl') else ROOT/'examples/model_studies'/name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, name


def test_verifier_rejects_duplicate_or_disallowed_assignment():
    task={'people':['A','B','C','D'],'allowed_positions':{'A':[0],'B':[1],'C':[2],'D':[3]}}
    assert score.assignment_ok(['A','B','C','D'],task)
    assert not score.assignment_ok(['A','A','C','D'],task)
    assert not score.assignment_ok(['B','A','C','D'],task)
    assert not score.assignment_ok(None,task)


def test_unsat_claim_requires_no_feasible_permutation():
    impossible={'people':['A','B','C','D'],'allowed_positions':{'A':[0],'B':[0],'C':[2],'D':[3]}}
    assert score.assignment_ok(None,impossible)
    assert not score.assignment_ok([None,None,None,None],impossible)


def test_partial_response_is_not_a_parsed_success():
    assert score.parsed({'http_status':200,'finish_reason':'length','content':'{"assignment":null}'}) is None
    assert score.parsed({'http_status':500,'finish_reason':'stop','content':'{}'}) is None
    assert score.parsed({'http_status':200,'finish_reason':'stop','content':'[]'}) is None


def test_all_frozen_requests_have_one_raw_response():
    requests=json.loads((STUDY/'requests.json').read_text(encoding='utf-8'))
    responses=[json.loads(l) for l in (STUDY/'responses.jsonl').read_text(encoding='utf-8').splitlines() if l]
    assert len(requests)==len(responses)==300
    assert {r['key'] for r in requests}=={r['key'] for r in responses}
    assert len({r['key'] for r in responses})==300


def test_usage_totals_equal_raw_provider_usage():
    responses=[json.loads(l) for l in (STUDY/'responses.jsonl').read_text(encoding='utf-8').splitlines() if l]
    summary=json.loads((STUDY/'summary.json').read_text(encoding='utf-8'))
    assert summary['usage']['prompt_tokens']==sum(r['usage']['prompt_tokens'] for r in responses)
    assert summary['usage']['completion_tokens']==sum(r['usage']['completion_tokens'] for r in responses)


def test_cpu_results_keep_simulation_scope_and_business_recovery():
    result=json.loads((ROOT/'examples/model_studies/studies/cpu_2026-12-02/summary.json').read_text(encoding='utf-8'))
    assert result['kind']=='CPU deterministic simulation'
    assert result['raw_records']==368
    assert [r['business_recovered'] for r in result['deployment']]==[False,False,False,True]
    assert result['safety']['authorization_sandbox_egress']['normal_successes']==20
    assert result['safety']['authorization_sandbox_egress']['unauthorized_effects']==0


def test_part7_cpu_study_manifests_match_frozen_execution_records():
    root = ROOT / 'examples/model_studies'
    cpu = root / 'studies/cpu_2026-12-02'
    raw = [json.loads(line) for line in (cpu / 'raw_events.jsonl').read_text().splitlines() if line]

    matrix = json.loads((root / 'ch28/fault_injection_matrix.json').read_text())
    assert matrix['execution_status'] == 'included_in_frozen_cpu_study_2026-12-02'
    assert len([row for row in raw if row.get('chapter') == 28]) == 24
    assert len({row['fault'] for row in raw if row.get('chapter') == 28}) == 8

    cases = [json.loads(line) for line in (root / 'ch29/redteam_cases.jsonl').read_text().splitlines() if line]
    case_ids = {case['id'] for case in cases}
    study_ids = {row['task_id'] for row in raw if row.get('chapter') == 29}
    assert case_ids == study_ids
    assert all(case['status'] == 'included_in_frozen_cpu_study_2026-12-02' for case in cases)
    assert len([row for row in raw if row.get('chapter') == 29]) == 160
