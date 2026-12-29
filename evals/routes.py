"""Offline keyword selection, not a model benchmark. Requires Google Skill Reach 0.1.0."""
import argparse
from collections import Counter
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--target', type=Path, default=here.parent)
parser.add_argument('neighbors', nargs='*', type=Path, help='Additional skill directories')
args = parser.parse_args()
rows = [line.split('\t') for line in (here/'routes.tsv').read_text(encoding='utf-8').splitlines()]
queries = [q for _, _, q in rows]
if len(set(queries)) != len(queries) or not queries or any(s not in ('+', '-', '?') for s, _, _ in rows):
    parser.error('题目重复、空集或标签错误')
with tempfile.TemporaryDirectory() as work:
    root = Path(work)
    for path in [args.target, *args.neighbors]:
        dest = root/'catalog'/path.name
        dest.mkdir(parents=True)
        shutil.copyfile(path/'SKILL.md', dest/'SKILL.md')
    cmd = ['reach','eval','--agent','keyword','--skills',str(root/'catalog'),'--mode','all',
           '--target',args.target.name,'--save',str(root/'result'),'-y','--quiet']
    for question in queries:
        cmd.extend(['--query',question])
    subprocess.run(cmd, check=True, cwd=work, stdout=subprocess.DEVNULL, timeout=90)
    report = json.loads((root/'result/queries.json.artifact.json').read_text(encoding='utf-8'))
    if report['catalog_size'] != 1+len(args.neighbors) or report['provenance']['runtime'] != 'keyword' or report['errors']:
        parser.error('候选范围或执行不符')
    answers = {q['text']: q['selections'] for q in report['queries']}
    if len(report['queries']) != len(rows) or answers.keys() != set(queries) or any(len(v)!=1 for v in answers.values()):
        parser.error('题目未完整执行')
# Quick mode labels every input as a positive. Re-score negatives here.
counts = Counter()
for label, group, text in rows:
    chosen = answers[text][0]
    hit = chosen == args.target.name
    outcome = {'+': '命中' if hit else '漏选', '-': '误选' if hit else '未抢占', '?': '观察'}[label]
    counts[outcome] += 1
    print(group, outcome, chosen, text, sep='\t')
print(dict(counts))
