"""Vérifie les exercices d'entraînement de data.json (arbres et électrophorèses).

Arbres : pour chaque hypothèse (RA, DA, RX, DX, Y), on cherche par force brute
une attribution de génotypes compatible avec les phénotypes, la transmission
mendélienne et les données (« ne possède pas l'allèle »). La clé « ok » de
chaque hypothèse doit correspondre au résultat.

Électrophorèses : les génotypes attendus doivent redonner les bandes, les
phénotypes (selon l'allèle, la dominance et la localisation) et la transmission
père/mère → enfants.

Usage : python tools/check_train.py   (lancé aussi par build_site.py)
"""
import itertools
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = json.load(open(R / 'tools/content/data.json', encoding='utf-8'))

# Allèles : 'N' normal, 'm' maladie. Génotype = tuple trié (autosome, X chez la femme),
# ('x',) chez l'homme pour X (son X), ('y',) chez l'homme pour Y ; femme Y : ().
def genotypes(h, sex):
    if h in ('RA', 'DA'):
        return [('N', 'N'), ('N', 'm'), ('m', 'm')]
    if h in ('RX', 'DX'):
        return [('N', 'N'), ('N', 'm'), ('m', 'm')] if sex == 'f' else [('N',), ('m',)]
    return [()] if sex == 'f' else [('N',), ('m',)]


def affected(h, sex, g):
    n = g.count('m')
    if h == 'RA':
        return n == 2
    if h == 'DA':
        return n >= 1
    if h == 'RX':
        return n == 2 if sex == 'f' else n == 1
    if h == 'DX':
        return n >= 1
    return sex == 'm' and n == 1


def child_ok(h, fa, mo, ch, sex):
    """fa, mo : génotypes du père et de la mère ; ch : génotype de l'enfant."""
    if h in ('RA', 'DA'):
        return any(tuple(sorted((a, b))) == ch for a in fa for b in mo)
    if h in ('RX', 'DX'):
        if sex == 'm':
            return ch[0] in mo
        return any(tuple(sorted((fa[0], b))) == ch for b in mo)
    return ch == () if sex == 'f' else ch == fa


def solvable(p, h):
    ind = {i['id']: i for i in p['ind']}
    ids = list(ind)
    par = {}
    for c in p['cp']:
        a, b = (ind[c['p'][0]], ind[c['p'][1]])
        fa, mo = (a, b) if a['s'] == 'm' else (b, a)
        for k in c['c']:
            par[k] = (fa['id'], mo['id'])
    choices = []
    for k in ids:
        i = ind[k]
        opts = [g for g in genotypes(h, i['s']) if affected(h, i['s'], g) == bool(i['a'])]
        if i.get('na'):
            opts = [g for g in opts if 'm' not in g]
        choices.append(opts)
    for combo in itertools.product(*choices):
        G = dict(zip(ids, combo))
        if all(child_ok(h, G[f], G[m], G[k], ind[k]['s']) for k, (f, m) in par.items()):
            return True
    return False


def check_peds():
    bad = 0
    for n, p in enumerate(D['peds'], 1):
        for h in ('RA', 'DA', 'RX', 'DX', 'Y'):
            got = solvable(p, h)
            want = bool(p['r'][h]['ok'])
            if got != want:
                print(f'ARBRE {n} « {p["t"]} » : {h} attendu {"possible" if want else "rejeté"}, calcul : {"possible" if got else "rejeté"}')
                bad += 1
            ids = {i['id'] for i in p['ind']}
            for x in p['r'][h].get('hl', []):
                if x not in ids:
                    print(f'ARBRE {n} : individu inconnu {x}')
                    bad += 1
    return bad


def check_electro():
    bad = 0
    for n, e in enumerate(D['electro'], 1):
        a = e['ans']
        loc, dom, dis = a['loc'], a.get('dom'), a['allele']
        G = []
        for m, g in zip(e['mem'], e['geno']):
            alleles = [] if g == '-' else [x for x in g.split('/') if x != 'Y']
            if sorted(set(alleles)) != sorted(m['b']):
                print(f'ÉLECTRO {n} {m["n"]} : bandes {m["b"]} ≠ génotype {g}')
                bad += 1
            if loc == 'A' and len(alleles) != 2 or loc in ('X', 'Y') and m['s'] == 'm' and len(alleles) != 1 \
                    or loc == 'X' and m['s'] == 'f' and len(alleles) != 2 or loc == 'Y' and m['s'] == 'f' and alleles:
                print(f'ÉLECTRO {n} {m["n"]} : nombre d’exemplaires incohérent ({g})')
                bad += 1
            k = alleles.count(dis)
            sick = (k >= 1) if (dom == 'D' or loc == 'Y' or (loc == 'X' and m['s'] == 'm')) else (k == len(alleles) and k > 0)
            if m['a'] is not None and sick != bool(m['a']):
                print(f'ÉLECTRO {n} {m["n"]} : phénotype incohérent avec {g}')
                bad += 1
            G.append((m, alleles))
        fa = next(al for m, al in G if m['n'] == 'père')
        mo = next(al for m, al in G if m['n'] == 'mère')
        for m, al in G:
            if m['n'] in ('père', 'mère'):
                continue
            if loc == 'A':
                ok = any(sorted([x, y]) == sorted(al) for x in fa for y in mo)
            elif loc == 'X':
                ok = (len(al) == 1 and al[0] in mo) if m['s'] == 'm' else any(sorted([fa[0], y]) == sorted(al) for y in mo)
            else:
                ok = al == fa if m['s'] == 'm' else al == []
            if not ok:
                print(f'ÉLECTRO {n} {m["n"]} : transmission impossible ({al} de {fa} × {mo})')
                bad += 1
    return bad


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    b = check_peds() + check_electro()
    print(f'Entraînement : {len(D["peds"])} arbres, {len(D["electro"])} électrophorèses, {b} erreur(s)')
    sys.exit(1 if b else 0)
