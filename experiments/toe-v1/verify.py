"""Verify the archive and independently recount the four-role model (Python 3.11)."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile
import csv
import json

ROOT = Path(__file__).resolve().parent


def require(condition, label):
    if not condition:
        raise ValueError(label)


def check_files():
    entries = (ROOT / 'SHA256SUMS').read_text().splitlines()
    require(len(entries) == 120, 'manifest length')
    paths = set()
    for entry in entries:
        digest, name = entry.split('  ', 1)
        p = ROOT / name
        require(p.resolve().is_relative_to(ROOT), name)
        require(sha256(p.read_bytes()).hexdigest() == digest, name)
        paths.add(name)
    for i in range(1, 61):
        html = f'viewers/GV-Sandbox-{i:02}.html'
        archive = f'reproduction/GV{i:02}-Reproduction.zip'
        require({html, archive} <= paths, archive)
        with ZipFile(ROOT / archive) as z:
            require(z.testzip() is None, archive)
            for name in z.namelist():
                require(not Path(name).is_absolute() and '..' not in Path(name).parts, name)
                if name.endswith('.py'):
                    compile(z.read(name), name, 'exec')
    print('60 HTML files and 60 archives match. ZIP checks and Python parsing passed.')


def grouping(word):
    return frozenset(frozenset(i for i, x in enumerate(word) if x == v) for v in set(word))


def combine(a, b):
    parts = []
    for block in a | b:
        for other in parts[:]:
            if block & other:
                parts.remove(other)
                block = block | other
        parts.append(block)
    return frozenset(parts)


def recount():
    partitions = {grouping(w) for w in product(range(4), repeat=4) if 1 < len(set(w)) < 4}
    rules = {}
    for a, b in combinations(partitions, 2):
        shared = frozenset(x & y for x in a for y in b if x & y)
        rules[a, b] = {shared, combine(a, b)} & partitions
    families = []
    for n in range(len(partitions) + 1):
        for seq in combinations(partitions, n):
            f = frozenset(seq)
            if any(not required <= f for (a, b), required in rules.items() if a in f and b in f):
                continue
            if all(any(not any(i in s and j in s for s in p) for p in f)
                   for i, j in combinations(range(4), 2)):
                families.append(f)
    require(len(families) == 275, 'family census')
    fragments = Counter()
    for f in families:
        for k in range(len(f) + 1):
            fragments.update(frozenset(t) for t in combinations(f, k))
    require(len(fragments) == 8192 and sum(n == 1 for n in fragments.values()) == 5832, 'switch')
    edges = sum(fragments[g - {x}] > 1 for g, n in fragments.items() if n == 1 for x in g)
    require(edges == 8760, 'boundary')
    with ZipFile(ROOT / 'reproduction/GV58-Reproduction.zip') as z:
        for row in csv.DictReader(z.read('spectrum.csv').decode().splitlines()):
            counts = [n for g, n in fragments.items() if len(g) == 13 - int(row['omitted'])]
            require(counts.count(1) == int(row['unique']) and
                    len(counts) - counts.count(1) == int(row['ambiguous']), 'loss spectrum')
    print('275 families, 8192 fragments, 5832 unique, 2360 ambiguous, 8760 boundary edges.')


def check_witness():
    with ZipFile(ROOT / 'reproduction/GV60-Reproduction.zip') as z:
        labels, loop, edges = json.loads(z.read('data.json'))
    links = {tuple(sorted(edge)) for edge in edges}
    require(len(labels) == 331 and len(links) == len(edges) == 1139, 'network')
    require(len(loop) == len(set(loop)) == 5 and all(
        tuple(sorted((a, b))) in links for a, b in zip(loop, loop[1:] + loop[:1])), 'odd cycle')
    require(set(labels) == {0, 1, 2} and all(0 <= i < j < 331 and labels[i] != labels[j]
                                           for i, j in links), 'static witness')
    print('GV60 five-cycle and static three-label witness verified on all 1139 archived links.')


if __name__ == '__main__':
    check_files()
    recount()
    check_witness()
