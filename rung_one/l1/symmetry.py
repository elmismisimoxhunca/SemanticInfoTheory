"""Symmetry, recoding, counterparts, anchors and grades (rulings 4, 5 and 6;
section 7.7 of SPEC.md).

4.2  What records fix is unchanged by recoding.  Which element answers to
     which across two encodings is fixed only for elements that no symmetry
     of the body moves.
5.2  The records always leave open whom "I" names among elements that a
     symmetry of the body exchanges.
6.1  Two elements may have all the same relations and be two.

By working convention W7, a symmetry of a body is a way of exchanging element
tokens, relation words included, that maps the set of the body's records onto
itself and maps each relation word to one with the same number of
participants.  Reserved words are never exchanged.  Under a named assumption,
the assumption's records must be mapped onto themselves as well.

A body is drawn as a graph: one node for each token, one for each record, and
one for each place of a record, joined record - place - token.  A symmetry of
the body is then a way of mapping that graph onto itself, which the graph
library networkx searches for.
"""
from __future__ import annotations

from dataclasses import dataclass
import random

import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

from .language import (AllDifferent, Atom, Body, May, Number, Rule, SomeStand, Universal,
                       all_element_tokens, is_variable, make_body)
from .status import (Analysis, CONVENTIONS, Conventions, DEFAULT, DERIVABLE, EXCLUDED, INDEPENDENT,
                     Space)


# ----------------------------------------------------------------------------
# The graph of a set of records
# ----------------------------------------------------------------------------

def _add_atom(g, owner, atom: Atom, key, variables):
    """Nodes for the places of one pattern of form R1, R2, R3 or R5."""
    places = []
    if atom.kind == "occurs":
        places.append(("relation word", atom.relation))
        places += [(i, a) for i, a in enumerate(atom.args)]
    elif atom.kind == "belongs":
        places += [("member", atom.args[0]), ("kind", atom.args[1])]
    else:
        places += [("side", atom.args[0]), ("side", atom.args[1])]   # sameness has no order
    for n, (role, token) in enumerate(places):
        place = ("place",) + key + (n,)
        g.add_node(place, c=("place", role))
        g.add_edge(owner, place)
        if is_variable(token):
            g.add_edge(place, variables[token])
        else:
            g.add_edge(place, ("token", token))


def build_graph(groups, relations: dict, exchange_relation_words: bool = True) -> nx.Graph:
    """The graph of some records.  `groups` is a list of (label, records):
    records of different groups are never mapped onto one another."""
    g = nx.Graph()
    tokens = set()
    for _, records in groups:
        tokens |= set(all_element_tokens(records))
    for t in sorted(tokens):
        if t in relations and not exchange_relation_words:
            colour = ("relation word kept", t)
        else:
            colour = ("token", relations.get(t))
        g.add_node(("token", t), c=colour)
    for label, records in groups:
        for i, r in enumerate(records):
            node = ("record", label, i)
            key = (label, i)
            if isinstance(r, Atom):
                g.add_node(node, c=("record", label, r.kind, r.positive, len(r.args)))
                _add_atom(g, node, r, key, {})
            elif isinstance(r, Universal):
                g.add_node(node, c=("record", label, r.quantifier, r.relation == "", len(r.others)))
                places = [("kind", r.kind)]
                if r.relation:
                    places.append(("relation word", r.relation))
                places += [(j + 1, o) for j, o in enumerate(r.others)]
                for n, (role, token) in enumerate(places):
                    place = ("place",) + key + (n,)
                    g.add_node(place, c=("place", role))
                    g.add_edge(node, place)
                    g.add_edge(place, ("token", token))
            elif isinstance(r, Number):
                g.add_node(node, c=("record", label, "number", r.bound, r.n))
                place = ("place",) + key + (0,)
                g.add_node(place, c=("place", "kind"))
                g.add_edge(node, place)
                g.add_edge(place, ("token", r.kind))
            elif isinstance(r, Rule):
                g.add_node(node, c=("record", label, "rule", len(r.conditions), len(r.conclusions)))
                variables = {}
                for v in r.variables():
                    variables[v] = ("variable",) + key + (v,)
                    g.add_node(variables[v], c=("variable",))
                    g.add_edge(node, variables[v])
                for side, atoms in (("condition", r.conditions), ("conclusion", r.conclusions)):
                    for j, atom in enumerate(atoms):
                        part = ("part",) + key + (side, j)
                        g.add_node(part, c=(side, atom.kind, atom.positive, len(atom.args)))
                        g.add_edge(node, part)
                        _add_atom(g, part, atom, key + (side, j), variables)
            elif isinstance(r, AllDifferent):
                g.add_node(node, c=("record", label, "all different", len(r.tokens)))
                for t in r.tokens:
                    g.add_edge(node, ("token", t))
            else:
                raise TypeError(f"no graph for {r!r}")
    return g


def _refine(graphs):
    """Give every node of the graphs a colour that also reflects its
    surroundings (colour refinement), so that the search has less to try.
    Nodes that some mapping sends onto one another end with the same colour."""
    colour = [{n: ("0", repr(d["c"])) for n, d in g.nodes(data=True)} for g in graphs]
    count = -1
    while True:
        signatures = [
            {n: (colour[k][n], tuple(sorted(colour[k][m] for m in g[n]))) for n in g.nodes}
            for k, g in enumerate(graphs)
        ]
        names = {s: i for i, s in enumerate(sorted({s for sig in signatures for s in sig.values()},
                                                   key=repr))}
        colour = [{n: names[s] for n, s in sig.items()} for sig in signatures]
        if len(names) == count:
            return colour
        count = len(names)


def _mappings(g1, g2, send: dict, fix=(), every: bool = False):
    """Mappings of the tokens of g1 onto the tokens of g2 that carry records
    onto records, send each token of `send` to its given image, and keep the
    tokens of `fix` in place.  Yields dictionaries token -> token."""
    a, b = g1.copy(), g2.copy()
    for i, (t, u) in enumerate(sorted(send.items())):
        if ("token", t) not in a or ("token", u) not in b:
            return
        a.nodes[("token", t)]["c"] = ("sent", i, a.nodes[("token", t)]["c"])
        b.nodes[("token", u)]["c"] = ("sent", i, b.nodes[("token", u)]["c"])
    for t in fix:
        if t in send:
            continue
        a.nodes[("token", t)]["c"] = ("kept", t)
        b.nodes[("token", t)]["c"] = ("kept", t)
    ca, cb = _refine([a, b])
    if sorted(ca.values()) != sorted(cb.values()):
        return
    nx.set_node_attributes(a, ca, "k")
    nx.set_node_attributes(b, cb, "k")
    matcher = GraphMatcher(a, b, node_match=lambda x, y: x["k"] == y["k"])
    for mapping in matcher.isomorphisms_iter():
        yield {n[1]: m[1] for n, m in mapping.items() if n[0] == "token"}
        if not every:
            return


# ----------------------------------------------------------------------------
# Symmetries of a body (W7)
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Anchors:
    """The least number of tokens that, once their counterparts are given,
    leave every other counterpart fixed (section 7.7)."""
    value: int                  # the number found
    exact: bool                 # True: least possible.  False: an upper bound
    at_least: int               # a lower bound shown by the symmetries found
    tokens: tuple               # one choice of that many tokens
    method: str

    def as_json(self) -> dict:
        """What a result file records of the anchors (section 10; clause 4.2)."""
        return {"anchors": self.value, "exact": self.exact, "at_least": self.at_least,
                "one_choice_of_tokens": list(self.tokens), "method": self.method}


class Symmetries:
    """The symmetries of a body, in the default space or under assumptions."""

    def __init__(self, body: Body, space_: Space = DEFAULT, conventions: Conventions = CONVENTIONS):
        self.body = body
        self.space = space_
        relations = dict(body.relations)
        for a in space_.assumptions:
            relations.update(dict(a.relations))
        groups = [("body", body.records)]
        if space_.records:
            groups.append(("assumption", space_.records))
        self.graph = build_graph(groups, relations, conventions.w7_relation_words_exchanged)
        self.tokens = tuple(sorted(n[1] for n in self.graph.nodes if n[0] == "token"))
        self._orbits = {}

    def find(self, send=None, fix=()):
        """A symmetry that sends each token of `send` to its image and keeps
        the tokens of `fix` in place, or None."""
        for mapping in _mappings(self.graph, self.graph, dict(send or {}), tuple(fix)):
            return mapping
        return None

    def all(self, limit: int = 20000):
        """Every symmetry, as a list, and whether the list is complete."""
        out = []
        for mapping in _mappings(self.graph, self.graph, {}, (), every=True):
            out.append(mapping)
            if len(out) >= limit:
                return out, False
        return out, True

    def exchanges(self, a: str, b: str, fix=()) -> bool:
        """Whether some symmetry sends token a to token b."""
        if a == b:
            return True
        return self.find({a: b}, fix) is not None

    def swaps(self, a: str, b: str) -> bool:
        """Whether some symmetry sends a to b and b to a."""
        return self.find({a: b, b: a}) is not None

    def groups(self, fix=()) -> list:
        """The tokens gathered into groups that symmetries exchange among
        themselves (keeping the tokens of `fix` in place).  A token no
        symmetry moves is in a group of its own."""
        key = tuple(sorted(fix))
        if key in self._orbits:
            return self._orbits[key]
        hint = _refine([self.graph])[0]
        groups = []
        for t in self.tokens:
            if t in key:
                groups.append([t])
                continue
            for group in groups:
                first = group[0]
                if first in key or hint[("token", first)] != hint[("token", t)]:
                    continue
                if self.exchanges(first, t, key):
                    group.append(t)
                    break
            else:
                groups.append([t])
        self._orbits[key] = [tuple(g) for g in groups]
        return self._orbits[key]

    def exchanged_groups(self) -> list:
        """Only the groups with more than one token."""
        return [g for g in self.groups() if len(g) > 1]

    def moved(self) -> tuple:
        """The tokens that some symmetry moves."""
        return tuple(t for g in self.exchanged_groups() for t in g)

    # -- anchors ------------------------------------------------------------------

    def anchors(self, exact_up_to: int = 12) -> Anchors:
        """Section 7.7.  A set of tokens is enough when no symmetry other than
        "leave everything in place" keeps all of them in place.

        Upper bound: tokens are fixed one at a time, each from the largest
        group still exchanged.  Lower bound: every symmetry found moves some
        tokens, and a set that is enough must contain one of the tokens each
        symmetry moves.  When the two bounds meet the number is exact.  If
        they do not meet and at most `exact_up_to` tokens are exchanged, every
        smaller set is tried.
        """
        moved = self.moved()
        if not moved:
            return Anchors(0, True, 0, (), "no symmetry moves any token")
        chosen = []
        while True:
            groups = [g for g in self.groups(chosen) if len(g) > 1]
            if not groups:
                break
            groups.sort(key=lambda g: (-len(g), g[0]))
            chosen.append(groups[0][0])
        supports = self._small_symmetries()
        lower = 0
        while not _can_hit(supports, lower):
            lower += 1
        if lower == len(chosen):
            return Anchors(len(chosen), True, lower, tuple(chosen),
                           "upper and lower bounds meet")
        if len(moved) <= exact_up_to:
            from itertools import combinations
            for size in range(lower, len(chosen)):
                for subset in combinations(moved, size):
                    if not any(len(g) > 1 for g in self.groups(subset)):
                        return Anchors(size, True, size, subset, "every smaller set tried")
            return Anchors(len(chosen), True, len(chosen), tuple(chosen), "every smaller set tried")
        return Anchors(len(chosen), False, lower, tuple(chosen),
                       f"upper bound: {len(moved)} tokens are exchanged, more than {exact_up_to}")

    def _small_symmetries(self) -> list:
        """For every two tokens of one group, a symmetry that sends one to the
        other and moves as few other tokens as a simple search finds.  Returns
        the sets of tokens these symmetries move."""
        moved = self.moved()
        supports = []
        for group in self.exchanged_groups():
            for i, a in enumerate(group):
                for b in group[i + 1:]:
                    if any(a in s and b in s for s in supports):
                        continue
                    send = {a: b, b: a} if self.swaps(a, b) else {a: b}
                    kept = []
                    for t in moved:
                        if t in send:
                            continue
                        if self.find(send, kept + [t]) is not None:
                            kept.append(t)
                    mapping = self.find(send, kept)
                    supports.append(frozenset(t for t, u in mapping.items() if t != u))
        return supports


def _can_hit(supports, k: int) -> bool:
    """Whether some k tokens include at least one token of every set."""
    if not supports:
        return True
    if k == 0:
        return False
    first = supports[0]
    for token in sorted(first):
        if _can_hit([s for s in supports if token not in s], k - 1):
            return True
    return False


# ----------------------------------------------------------------------------
# Recoding and counterparts (clause 4.2)
# ----------------------------------------------------------------------------

def _recode_atom(atom: Atom, m: dict) -> Atom:
    return Atom(atom.kind, m.get(atom.relation, atom.relation),
                tuple(a if is_variable(a) else m[a] for a in atom.args), atom.positive)


def recode_record(record, m: dict):
    """A record, or an item, with every element token replaced under `m`."""
    if isinstance(record, Atom):
        return _recode_atom(record, m)
    if isinstance(record, Universal):
        return Universal(record.quantifier, m[record.kind], m.get(record.relation, record.relation),
                         tuple(m[o] for o in record.others))
    if isinstance(record, Number):
        return Number(record.bound, record.n, m[record.kind])
    if isinstance(record, Rule):
        return Rule(tuple(_recode_atom(a, m) for a in record.conditions),
                    tuple(_recode_atom(a, m) for a in record.conclusions))
    if isinstance(record, (May, SomeStand)):
        return type(record)(m[record.relation], tuple(p if p == "*" else m[p] for p in record.places))
    if isinstance(record, AllDifferent):
        return AllDifferent(tuple(m[t] for t in record.tokens))
    raise TypeError(record)


def recoding(body: Body, seed: int, extra_tokens=()) -> dict:
    """A one-to-one map from the element tokens of a body, relation words
    included, to new tokens, drawn with a fixed seed."""
    tokens = sorted(set(body.element_tokens()) | {w for w, _ in body.relations} | set(extra_tokens))
    names = [f"u{i:03d}" for i in range(len(tokens))]
    random.Random(seed).shuffle(names)
    return dict(zip(tokens, names))


def recode(body: Body, mapping: dict) -> Body:
    """The body written with other tokens (clause 4.2)."""
    relations = {mapping[w]: n for w, n in body.relations}
    return make_body(body.name + " (recoded)", relations,
                     [recode_record(r, mapping) for r in body.records], body.sha256, body.added)


def counterparts(first: Body, second: Body, conventions: Conventions = CONVENTIONS) -> dict:
    """For each token of the first body, every token of the second it can be
    sent to by a one-to-one map of tokens that carries the first body's
    records onto the second's.  A token's counterpart is fixed when there is
    exactly one (clause 4.2).  An empty answer for every token means that no
    such map exists."""
    g1 = build_graph([("body", first.records)], dict(first.relations),
                     conventions.w7_relation_words_exchanged)
    g2 = build_graph([("body", second.records)], dict(second.relations),
                     conventions.w7_relation_words_exchanged)
    c1, c2 = _refine([g1, g2])
    out = {}
    for t in sorted(n[1] for n in g1.nodes if n[0] == "token"):
        images = []
        for u in sorted(n[1] for n in g2.nodes if n[0] == "token"):
            if c1[("token", t)] != c2[("token", u)]:
                continue
            if any(True for _ in _mappings(g1, g2, {t: u})):
                images.append(u)
        out[t] = tuple(images)
    return out


# ----------------------------------------------------------------------------
# Grades of a pair, whom "I" names (table under ruling 6; clause 5.2)
# ----------------------------------------------------------------------------

def grade(body: Body, a: str, b: str, space_: Space = DEFAULT, engine: str = "both",
          conventions: Conventions = CONVENTIONS, analysis: Analysis = None) -> dict:
    """The grade of a pair of tokens (table under ruling 6):

      one             "a is the same as b" is derivable;
      told apart      it is excluded;
      not told apart  it is independent.

    For a pair told apart, also whether a symmetry sends one to the other:
    if so no description fits one alone, and they are told apart only as a
    pair.
    """
    analysis = analysis or Analysis(body, space_, engine, conventions)
    result = analysis.status(Atom("same", "", tuple(sorted((a, b)))))
    out = {"pair": [a, b], "sameness": result.text(), "engine": result.engine,
           "cross_checked": result.cross_checked}
    if result.value == DERIVABLE:
        out["grade"] = "one"
    elif result.value == EXCLUDED:
        symmetries = Symmetries(body, space_, conventions)
        out["a_symmetry_sends_one_to_the_other"] = symmetries.exchanges(a, b)
        out["a_symmetry_swaps_them"] = symmetries.swaps(a, b)
        out["grade"] = ("told apart only as a pair" if out["a_symmetry_sends_one_to_the_other"]
                        else "told apart, and singled out")
    elif result.value == INDEPENDENT:
        out["grade"] = "not told apart"
    else:
        out["grade"] = result.text()
    return out


def whom_i_names(body: Body, candidates, space_: Space = DEFAULT, engine: str = "both",
                 i: str = "I", analysis: Analysis = None) -> dict:
    """Clause 5.2: `I` is an element token like any other.  For each
    candidate, the status of `I is the same as X`."""
    analysis = analysis or Analysis(body, space_, engine)
    return {x: analysis.status(Atom("same", "", tuple(sorted((i, x))))).text() for x in candidates}
