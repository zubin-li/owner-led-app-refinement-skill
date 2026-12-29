"""Offline check of the skill package structure and doc links; does not claim to test model behaviour."""
from pathlib import Path
import re
import sys
if not __debug__:
    sys.exit('checks must not run with python -O')
root = Path(__file__).resolve().parents[1]
text = (root / 'SKILL.md').read_text(encoding='utf-8')
front, body = text.split('\n---\n', 1)
assert front.startswith('---\n') and body.strip()
def field(key):
    match = re.search(rf'^{key}: (.+)$', front, re.M)
    assert match is not None, f'missing frontmatter field: {key}'
    if match.group(1).strip() in ('>-', '>', '|'):  # YAML 折叠块：拼接后续缩进行
        rest = front[match.end():].split('\n')[1:]
        return ' '.join(l.strip() for l in __import__('itertools').takewhile(lambda l: l.startswith('  '), rest))
    return match.group(1)
name = field('name')
assert name == root.name and len(name) <= 64 and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name)
assert 1 <= len(field('description')) <= 1024
for doc in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf-8')):
        if link.startswith('https://'): continue
        dest = (doc.parent / link).resolve()
        assert root in dest.parents and dest.is_file(), (doc.name, link)
refs = root / 'references'
pages = sorted(refs.glob('*.md'))
assert [p.name for p in pages] == ['cases.md', 'delivery.md', 'guiding.md', 'judgement.md'], [p.name for p in pages]
# Progressive disclosure: every reference page is linked from SKILL.md and links no further .md page (one level deep).
for page in pages:
    assert f'references/{page.name}' in body, page.name
    assert not [l for l in re.findall(r'\]\(([^)]+\.md)\)', page.read_text(encoding='utf-8')) if not l.startswith('https://')], page.name
# Size budget: the entry stays short; the whole package stays readable in one sitting.
assert len(text.encode()) <= 15000 and sum(len(p.read_bytes()) for p in pages) + len(text.encode()) <= 50000
# No private setup leaks into the public package.
leak = re.compile(r'/Users/|@gmail|Hermes|Hydrogen|wrangler|Cloudflare|developer-fleet|ponytail', re.I)
for doc in [root / 'SKILL.md', *pages]:
    assert not leak.search(doc.read_text(encoding='utf-8')), (doc.name, leak.search(doc.read_text(encoding='utf-8')).group())
version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', front, re.M)
assert version and f"{name} · {version[1]}" in (root / 'README.md').read_text(encoding='utf-8')
# Both public guides must work offline after unpacking, without mixing languages.
for filename, lang in [('README.md', 'en'), ('README.zh-CN.md', 'zh')]:
    page = (root / filename).read_text(encoding='utf-8')
    assert f"{name} · {version[1]}" in page and f"/releases/download/v{version[1]}/{name}-{version[1]}.zip" in page, filename
    images = re.findall(r'<img [^>]*src="(assets/[^"/]+)"', page)
    for asset in (f'assets/exception.{lang}.svg', f'assets/cards.{lang}.png'):
        assert asset in images and (root / asset).is_file(), asset
    assert all(f'.{lang}.' in img and (root / img).is_file() for img in images), filename
assert 'last approved state' in body and 'observed result' in body
desc = field('description')
assert len(desc) <= 1024 and "can't say" in desc and 'numbers' in desc and 'Use when' in desc and "owner's language" in desc and 'Not for' in desc, 'description must cover triggers, exclusions and language'
# Key instructions of the guide.
for key in ("owner's language", 'Step aside when triggered by mistake', 'uninstalling', '**Guide**', '**Builder**',
            'at most one', 'Look before you invent', '1% version', 'Protect the baseline', 'undo only what broke B',
            'Only claim what you saw', 'what stays', 'You guessed wrong', 'One-off', 'New rule', 'Conflict', 'Not decided',
            'Stand on existing skills', 'show before you ask', 'Ship to every agreed platform', 'one short page the owner can read'):
    assert key in body, f'SKILL.md is missing: {key}'
guiding = (refs / 'guiding.md').read_text(encoding='utf-8')
assert len(re.findall(r'^## \d+\. ', guiding, re.M)) >= 6 and all(k in guiding for k in ('Not decided yet', 'You guessed wrong', 'Only this once', 'Explicit replacement', "Can't both be met"))
assert 'empty, error, loading' in body and 'Missing is not zero' in (refs / 'judgement.md').read_text(encoding='utf-8')
cases = (refs / 'cases.md').read_text(encoding='utf-8').split('\n## ')[1:]
numbered = [c for c in cases if re.match(r'\d+\. ', c)]
assert len(numbered) >= 10
for number, rules in {5: ('order', 'size', 'hidden'), 7: ('transfer', 'still 30 spent'), 10: ('copy', 'reopening')}.items():
    block = next(c for c in numbered if c.startswith(f'{number}. '))
    for rule in rules:
        assert rule in block, f'case {number} is missing guard: {rule}'
for case in numbered:
    assert all(k in case for k in ('**Clue |**', '**Trade-off |**', '**Check first |**', '**Elsewhere |**')), case[:40]
# Every Chinese quote carries an English translation next to it.
for doc in [root / 'SKILL.md', *pages]:
    for line in doc.read_text(encoding='utf-8').splitlines():
        if re.search(r'“[^”]*[\u4e00-\u9fff]', line):
            assert ' — *' in line, (doc.name, line[:60])
rounds = (root / 'evals/rounds.md').read_text(encoding='utf-8').split('\n## ')[1:]
scoring = (root / 'evals/score.md').read_text(encoding='utf-8')
assert [r[0] for r in rounds] == list('ABCDEFGHIJKL')
for r in rounds:
    assert re.findall(r'^(\d+)\. ', r, re.M) == ['1','2'] and scoring.count('| '+r[0]+' |') == 1, r[:40]
routing = [line.split('\t') for line in (root / 'evals/routes.tsv').read_text(encoding='utf-8').splitlines()]
assert len(routing) == len({q for _, _, q in routing}) >= 40
assert {label for label, _, _ in routing} == {'+', '-', '?'}
# A–H 是固定路由基线。I–K 首轮相同，只在用户补充后才应分叉。
assert [r[2] for r in routing if r[1] == '对话首句'] == [re.findall(r'^1\. (.+)$', item, re.M)[0] for item in rounds[:8]]
branches = [re.findall(r'^[12]\. (.+)$', r, re.M) for r in rounds[8:11]]
assert len({a for a, _ in branches}) == 1 and len({b for _, b in branches}) == 3, '同题分叉条件失效'
for key, boundary in [('I', '不改变'), ('J', '本次'), ('K', '今后'), ('L', '冲突')]:
    assert boundary in next(l for l in scoring.splitlines() if l.startswith(f'| {key} |')), key
print(f'Static checks passed: entry constraints, doc links, size budget, {len(numbered)} cases, {len(rounds)} multi-turn scenarios, {len(pages)} reference pages. No model was evaluated.')
