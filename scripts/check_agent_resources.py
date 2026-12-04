#!/usr/bin/env python3
"""Check maintained agent resource links, fences and traceability IDs."""
from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = (
    'Agent_Integration_Workflow.md', 'Agent_Journey_Routing_Index.md',
    'Agent_Task_and_Handover_Template.md', 'Example_Use_and_Maturity.md',
    'agent-evaluation/README.md', 'agent-evaluation/filter-dialog.md',
    'agent-evaluation/expired-delivery.md', 'agent-evaluation/lost-payment.md',
    'agent-evaluation/guest-return.md', 'AGENTS.md', 'README.md',
    'Fair_Trade_Outcome_Led_QA_Matrix.md',
    'Section 3: Semantic Page Architecture.md', 'Section 4: Form Architecture Standards.md',
    'Section 7: Focus Management Standards.md', 'Section 10: Filter Standards.md',
)
LINK = re.compile(r'(?<!!)\[[^\]]+\]\(([^)]+)\)')
FENCE = re.compile(r'^\s{0,3}(`{3,}|~{3,})([^\n]*)$')


def anchors(text: str) -> set[str]:
    """Approximate GitHub's generated heading fragments, including duplicates."""
    seen: Counter[str] = Counter()
    result = set()
    in_fence = False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r'^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$', line)
        if not match:
            continue
        value = re.sub(r'<[^>]*>', '', match.group(1)).lower()
        value = re.sub(r'[^\w\- ]', '', value, flags=re.UNICODE).replace(' ', '-')
        n = seen[value]
        seen[value] += 1
        result.add(value if not n else f'{value}-{n}')
    return result


def check_links(root: Path, relative: str, content: str) -> list[str]:
    errors = []
    fence = None
    for no, line in enumerate(content.splitlines(), 1):
        m = FENCE.match(line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not m.group(2).strip():
                fence = None
            continue
        if fence:
            continue
        for raw in LINK.findall(line):
            target = urlsplit(raw.strip('<>'))
            if target.scheme or target.netloc:
                continue
            path = (root / relative).parent / unquote(target.path) if target.path else root / relative
            path = path.resolve()
            if not path.is_relative_to(root.resolve()):
                errors.append(f'{relative}:{no}: link leaves repository: {raw}')
            elif not path.is_file():
                errors.append(f'{relative}:{no}: missing file: {raw}')
            elif target.fragment and unquote(target.fragment) not in anchors(path.read_text(encoding='utf-8')):
                errors.append(f'{relative}:{no}: missing fragment: {raw}')
    if fence:
        errors.append(f'{relative}: unclosed code fence')
    return errors


def check_references(root: Path, text: str) -> list[str]:
    acceptance = (root / 'POURS-interaction-acceptance.md').read_text(encoding='utf-8')
    qa = (root / 'Fair_Trade_Outcome_Led_QA_Matrix.md').read_text(encoding='utf-8')
    known_ft = set(re.findall(r'\bFT-\d{2}\b', acceptance))
    known_qa = set(re.findall(r'\bFTQA-\d{2}-\d{2}\b', qa))
    used_ft = set(re.findall(r'\bFT-\d{2}\b', text))
    used_qa = set(re.findall(r'\bFTQA-\d{2}-\d{2}\b', text))
    errors = [f'Unknown FT ID: {x}' for x in sorted(used_ft - known_ft)]
    errors += [f'Unknown FTQA ID: {x}' for x in sorted(used_qa - known_qa)]
    errors += [f'Unrouted FT ID: {x}' for x in sorted(known_ft - used_ft)]
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    root = parser.parse_args().root.resolve()
    errors = []
    for relative in RESOURCES:
        path = root / relative
        if not path.is_file():
            errors.append(f'Missing resource: {relative}')
            continue
        errors.extend(check_links(root, relative, path.read_text(encoding='utf-8')))
    route = root / 'Agent_Journey_Routing_Index.md'
    if route.is_file():
        errors.extend(check_references(root, route.read_text(encoding='utf-8')))
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Agent resources: {len(RESOURCES)} files checked; local links, fragments, fences and routing IDs pass.')
    print('External links, Mermaid rendering, example behaviour and accessibility are not checked.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
