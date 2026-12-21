"""The language L1: tokens, records, items, spans, and the reader for body files.

Section 5 of SPEC.md.  The units of L1 are given by construction: tokens are
separated by spaces and a record ends with the token ".".  That is the
segmentation assumption of rung one (notes under ruling 9).
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
from pathlib import Path
from typing import Iterable, Union

RESERVED = frozenset(
    "belongs to every no not is the same as there are at least most "
    "if and then or never may * .".split()
)
STAR = "*"


class ReadError(ValueError):
    """A line is not a record or an item of L1."""


class NotAnItem(ReadError):
    """The line is well formed but is not something that receives a status."""


# ----------------------------------------------------------------------------
# Tokens (section 5.1)
# ----------------------------------------------------------------------------

def is_variable(token: str) -> bool:
    """A variable is a token beginning with "?" (section 5.1)."""
    return token.startswith("?")


def is_numeral(token: str) -> bool:
    """A numeral is a token made of decimal digits (section 5.1)."""
    return token != "" and all(c in "0123456789" for c in token)


def is_element_token(token: str) -> bool:
    """Every token that is not reserved, a variable or a numeral (clause 7.1)."""
    return (
        token != ""
        and token not in RESERVED
        and not is_variable(token)
        and not is_numeral(token)
    )


# ----------------------------------------------------------------------------
# Records and items (sections 5.2 and 5.3)
# ----------------------------------------------------------------------------

@dataclass(frozen=True, order=True)
class Atom:
    """A pattern of form R1 (belonging), R2 (occurrence) or R5 (sameness).

    `positive=False` makes it the denial: form R3 for belonging and
    occurrence, "is not the same as" for sameness.  Arguments may be
    variables inside a rule; a closed atom has none.
    """
    kind: str                 # "belongs" | "occurs" | "same"
    relation: str             # the relation word for "occurs", else ""
    args: tuple
    positive: bool = True

    def text(self) -> str:
        """The pattern as it is written in L1, without a final "." (section 5.2)."""
        if self.kind == "belongs":
            core = f"{self.args[0]} belongs to {self.args[1]}"
            return core if self.positive else "not " + core
        if self.kind == "same":
            middle = "is the same as" if self.positive else "is not the same as"
            return f"{self.args[0]} {middle} {self.args[1]}"
        core = " ".join((self.args[0], self.relation) + tuple(self.args[1:]))
        return core if self.positive else "not " + core

    def denial(self) -> "Atom":
        """The same pattern denied, or affirmed if it was denied (form R3)."""
        return Atom(self.kind, self.relation, self.args, not self.positive)

    @property
    def mark(self) -> str:
        """The mark of the record: plain or `not` (W5)."""
        return "plain" if self.positive else "not"


@dataclass(frozen=True, order=True)
class Universal:
    """Form R4: `every K ...` or `no K ...`.

    `relation` is "" for `belongs to J` (then `others` is `(J,)`); otherwise
    it is the relation word and `others` are the participants after the first.
    """
    quantifier: str           # "every" | "no"
    kind: str
    relation: str
    others: tuple

    def text(self) -> str:
        """The record as it is written in L1, without a final "." (form R4)."""
        if self.relation == "":
            return f"{self.quantifier} {self.kind} belongs to {self.others[0]}"
        return " ".join((self.quantifier, self.kind, self.relation) + tuple(self.others))

    @property
    def mark(self) -> str:
        """The mark of the record: `every` or `no` (W5)."""
        return self.quantifier


@dataclass(frozen=True, order=True)
class Number:
    """Form R6: `there are at least N K` or `there are at most N K`."""
    bound: str                # "least" | "most"
    n: int
    kind: str

    def text(self) -> str:
        """The record as it is written in L1, without a final "." (form R6)."""
        return f"there are at {self.bound} {self.n} {self.kind}"


@dataclass(frozen=True, order=True)
class Rule:
    """Form R7: a rule stated outright (clause 1.7).

    `conclusions == ()` is `then never`.  A rule is a record and never an
    item (table under ruling 7).
    """
    conditions: tuple
    conclusions: tuple

    def text(self) -> str:
        """The rule as it is written in L1, without a final "." (form R7)."""
        left = " and ".join(a.text() for a in self.conditions)
        right = " or ".join(a.text() for a in self.conclusions) if self.conclusions else "never"
        return f"if {left} then {right}"

    def variables(self) -> tuple:
        """The variables of the rule, in the order they first appear (section 5.1)."""
        seen = []
        for atom in self.conditions + self.conclusions:
            for arg in atom.args:
                if is_variable(arg) and arg not in seen:
                    seen.append(arg)
        return tuple(seen)


@dataclass(frozen=True, order=True)
class May:
    """A may-item `may P V P ...` (section 5.3).  A place is a token or "*"."""
    relation: str
    places: tuple

    def text(self) -> str:
        """The may-item as it is written in L1 (section 5.3)."""
        return " ".join(("may", self.places[0], self.relation) + tuple(self.places[1:]))


@dataclass(frozen=True, order=True)
class SomeStand:
    """The statement of section 7.3: "some elements, taken as the places say,
    stand in V".  It is not a form of L1.  The possibility layer asks whether
    it is excluded.
    """
    relation: str
    places: tuple

    def text(self) -> str:
        """The statement in words, for messages.  It is not a form of L1 (section 7.3)."""
        return "[some " + " ".join((self.places[0], self.relation) + tuple(self.places[1:])) + "]"


@dataclass(frozen=True, order=True)
class AllDifferent:
    """Shorthand for the records `X is not the same as Y` over every two of
    the listed tokens.  Used by the named assumption `distinct_names`
    (section 6.3) so that the pairs need not be written out one by one.
    """
    tokens: tuple

    def text(self) -> str:
        """The shorthand in words, for messages.  It is not a form of L1 (section 6.3)."""
        return "[all different: " + " ".join(self.tokens) + "]"

    def expand(self) -> tuple:
        """The records `X is not the same as Y` this shorthand stands for (form R5)."""
        out = []
        for i, a in enumerate(self.tokens):
            for b in self.tokens[i + 1:]:
                out.append(Atom("same", "", (a, b), False))
        return tuple(out)


Record = Union[Atom, Universal, Number, Rule, AllDifferent]
Item = Union[Atom, Universal, Number, May]


def line(record) -> str:
    """The record as it is written in a body file, with its final "."."""
    return record.text() + " ."


def form(record) -> str:
    """The form of a record, R1 to R7, as named in section 5.2."""
    if isinstance(record, Atom):
        if record.kind == "same":
            return "R5"
        if not record.positive:
            return "R3"
        return "R1" if record.kind == "belongs" else "R2"
    if isinstance(record, Universal):
        return "R4"
    if isinstance(record, Number):
        return "R6"
    if isinstance(record, Rule):
        return "R7"
    if isinstance(record, AllDifferent):
        return "R5"
    if isinstance(record, May):
        return "may"
    raise TypeError(record)


def canonical(record):
    """The record with the order of a sameness pair normalised.

    `X is the same as Y` and `Y is the same as X` state one relation between
    the same two elements, so they are one record.
    """
    if isinstance(record, Atom) and record.kind == "same":
        return Atom("same", "", tuple(sorted(record.args)), record.positive)
    return record


# ----------------------------------------------------------------------------
# Tokens taking part in a record
# ----------------------------------------------------------------------------

def member_tokens(record) -> frozenset:
    """Element tokens that must stand for a member: participants, kinds and
    the two sides of a sameness.  The relation word of an occurrence is not
    among them (section 6.5).
    """
    if isinstance(record, Atom):
        return frozenset(a for a in record.args if is_element_token(a))
    if isinstance(record, Universal):
        return frozenset((record.kind,) + tuple(record.others))
    if isinstance(record, Number):
        return frozenset((record.kind,))
    if isinstance(record, Rule):
        out = set()
        for atom in record.conditions + record.conclusions:
            out |= member_tokens(atom)
        return frozenset(out)
    if isinstance(record, (May, SomeStand)):
        return frozenset(p for p in record.places if p != STAR)
    if isinstance(record, AllDifferent):
        return frozenset(record.tokens)
    raise TypeError(record)


def relation_words(record) -> frozenset:
    """Relation words used as the relation of an occurrence in the record."""
    if isinstance(record, Atom):
        return frozenset((record.relation,)) if record.kind == "occurs" else frozenset()
    if isinstance(record, Universal):
        return frozenset((record.relation,)) if record.relation else frozenset()
    if isinstance(record, Rule):
        out = set()
        for atom in record.conditions + record.conclusions:
            out |= relation_words(atom)
        return frozenset(out)
    if isinstance(record, (May, SomeStand)):
        return frozenset((record.relation,))
    return frozenset()


def element_tokens(record) -> frozenset:
    """Every element token of the record, relation words included (5.4)."""
    return member_tokens(record) | relation_words(record)


def all_member_tokens(records: Iterable) -> tuple:
    """The tokens of some records that must stand for a member, sorted (section 6.5)."""
    out = set()
    for r in records:
        out |= member_tokens(r)
    return tuple(sorted(out))


def all_element_tokens(records: Iterable) -> tuple:
    """Every element token of some records, relation words included, sorted (section 5.4)."""
    out = set()
    for r in records:
        out |= element_tokens(r)
    return tuple(sorted(out))


# ----------------------------------------------------------------------------
# The reader
# ----------------------------------------------------------------------------

def _need_element(token: str, where: str, allow_variable: bool) -> None:
    if allow_variable and is_variable(token):
        return
    if not is_element_token(token):
        raise ReadError(f"{where}: {token!r} is not an element token")


def _parse_atom(tokens: list, relations: dict, allow_variable: bool, where: str) -> Atom:
    """Read a pattern of form R1, R2, R3 or R5 from its tokens (no final ".")."""
    positive = True
    if tokens and tokens[0] == "not":
        positive = False
        tokens = tokens[1:]
    if len(tokens) == 4 and tokens[1:3] == ["belongs", "to"]:
        _need_element(tokens[0], where, allow_variable)
        _need_element(tokens[3], where, allow_variable)
        return Atom("belongs", "", (tokens[0], tokens[3]), positive)
    if len(tokens) == 6 and tokens[1:5] == ["is", "the", "same", "as"]:
        if not positive:
            raise ReadError(f"{where}: write 'X is not the same as Y', not 'not X is the same as Y'")
        _need_element(tokens[0], where, allow_variable)
        _need_element(tokens[5], where, allow_variable)
        return Atom("same", "", (tokens[0], tokens[5]), True)
    if len(tokens) == 7 and tokens[1:6] == ["is", "not", "the", "same", "as"]:
        if not positive:
            raise ReadError(f"{where}: a sameness cannot be denied twice")
        _need_element(tokens[0], where, allow_variable)
        _need_element(tokens[6], where, allow_variable)
        return Atom("same", "", (tokens[0], tokens[6]), False)
    if len(tokens) >= 2 and tokens[1] in relations:
        word = tokens[1]
        participants = [tokens[0]] + tokens[2:]
        if len(participants) != relations[word]:
            raise ReadError(
                f"{where}: relation {word!r} takes {relations[word]} participants, "
                f"found {len(participants)}"
            )
        for p in participants:
            _need_element(p, where, allow_variable)
        return Atom("occurs", word, tuple(participants), positive)
    raise ReadError(f"{where}: not a record of L1: {' '.join(tokens)!r}")


def _split(tokens: list, separator: str) -> list:
    parts, current = [], []
    for t in tokens:
        if t == separator:
            parts.append(current)
            current = []
        else:
            current.append(t)
    parts.append(current)
    return parts


def _parse(text: str, relations: dict, as_item: bool):
    where = repr(text.strip())
    tokens = text.split()
    if tokens and tokens[-1] == ".":
        tokens = tokens[:-1]
    elif not as_item:
        raise ReadError(f"{where}: a record ends with the token '.'")
    if not tokens:
        raise ReadError(f"{where}: empty")
    if "." in tokens:
        raise ReadError(f"{where}: more than one record on a line")
    head = tokens[0]

    if head == "if":
        if "then" not in tokens:
            raise ReadError(f"{where}: a rule needs 'then'")
        cut = tokens.index("then")
        left, right = tokens[1:cut], tokens[cut + 1:]
        if not left or not right:
            raise ReadError(f"{where}: a rule needs conditions and a conclusion")
        conditions = tuple(_parse_atom(p, relations, True, where) for p in _split(left, "and"))
        if right == ["never"]:
            conclusions = ()
        else:
            conclusions = tuple(_parse_atom(p, relations, True, where) for p in _split(right, "or"))
        if as_item:
            raise NotAnItem(f"{where}: a rule is a record and is not given a status (ruling 7)")
        return Rule(conditions, conclusions)

    if head == "there":
        if len(tokens) != 6 or tokens[1:3] != ["are", "at"] or tokens[3] not in ("least", "most"):
            raise ReadError(f"{where}: write 'there are at least N K' or 'there are at most N K'")
        if not is_numeral(tokens[4]):
            raise ReadError(f"{where}: {tokens[4]!r} is not a numeral")
        _need_element(tokens[5], where, False)
        return Number(tokens[3], int(tokens[4]), tokens[5])

    if head in ("every", "no"):
        if len(tokens) < 3:
            raise ReadError(f"{where}: incomplete universal record")
        kind = tokens[1]
        _need_element(kind, where, False)
        if tokens[2:4] == ["belongs", "to"] and len(tokens) == 5:
            _need_element(tokens[4], where, False)
            return Universal(head, kind, "", (tokens[4],))
        word = tokens[2]
        if word not in relations:
            raise ReadError(f"{where}: {word!r} is not a declared relation word")
        others = tokens[3:]
        if len(others) + 1 != relations[word]:
            raise ReadError(
                f"{where}: relation {word!r} takes {relations[word]} participants, "
                f"found {len(others) + 1}"
            )
        for o in others:
            _need_element(o, where, False)
        return Universal(head, kind, word, tuple(others))

    if head == "may":
        if not as_item:
            raise ReadError(f"{where}: a may-item cannot be stated as a record (section 5.3)")
        if len(tokens) < 3 or tokens[2] not in relations:
            raise ReadError(f"{where}: write 'may P V P ...' with V a declared relation word")
        word = tokens[2]
        places = [tokens[1]] + tokens[3:]
        if len(places) != relations[word]:
            raise ReadError(
                f"{where}: relation {word!r} takes {relations[word]} participants, "
                f"found {len(places)}"
            )
        for p in places:
            if p != STAR:
                _need_element(p, where, False)
        return May(word, tuple(places))

    return _parse_atom(tokens, relations, False, where)


def parse_record(text: str, relations: dict):
    """Read one record of form R1 to R7 (section 5.2).  May-items are refused."""
    return _parse(text, dict(relations), as_item=False)


def parse_item(text: str, relations: dict):
    """Read one item (section 5.3).  The final "." may be left out.

    A rule of form R7 is refused: it is a record and not an item.
    """
    return _parse(text, dict(relations), as_item=True)


def parse_relations(directive: str) -> dict:
    """Read the `#relations word/n ...` directive of a body file (5.1)."""
    out = {}
    for part in directive.split()[1:]:
        if "/" not in part:
            raise ReadError(f"bad relation declaration {part!r}")
        word, n = part.rsplit("/", 1)
        if not is_element_token(word):
            raise ReadError(f"relation word {word!r} is not an element token")
        if not is_numeral(n) or int(n) < 1:
            raise ReadError(f"relation {word!r} needs a number of participants")
        if word in out and out[word] != int(n):
            raise ReadError(f"relation {word!r} declared twice with different numbers")
        out[word] = int(n)
    return out


# ----------------------------------------------------------------------------
# Bodies (clauses 9.1 to 9.3)
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Body:
    """A body: a set of records (clause 9.2).  Order plays no part.

    The records are kept in the order first read so that output is stable,
    but every computation treats them as a set.  Two records that state the
    same thing are one record.
    """
    name: str
    relations: tuple                      # sorted (word, participants) pairs
    records: tuple
    sha256: str = ""                      # of the file the body was read from
    added: tuple = field(default=())      # lines added in memory, for the record

    @property
    def relation_map(self) -> dict:
        """The relation words of the body, each with its number of participants (section 5.1)."""
        return dict(self.relations)

    def member_tokens(self) -> tuple:
        """The element tokens of the body that stand for a member (section 6.5)."""
        return all_member_tokens(self.records)

    def element_tokens(self) -> tuple:
        """Every element token of the body, relation words included (section 5.4)."""
        return all_element_tokens(self.records)

    def item(self, text: str):
        """Read an item using this body's relation words."""
        return parse_item(text, self.relation_map)

    def record(self, text: str):
        """Read a record using this body's relation words (section 5.2)."""
        return parse_record(text, self.relation_map)

    def with_lines(self, lines: Iterable, relations: str = "", name: str = "") -> "Body":
        """The body with further records added (clause 5.1: new records)."""
        lines = [l for l in lines]
        rel = dict(self.relations)
        if relations:
            rel.update(parse_relations("#relations " + relations))
        new = [parse_record(l, rel) for l in lines]
        return make_body(
            name or self.name + " + " + " ".join(l.strip() for l in lines),
            rel,
            self.records + tuple(new),
            self.sha256,
            self.added + tuple(l.strip() for l in lines),
        )

    def with_records(self, records: Iterable, name: str = "") -> "Body":
        """The body with further records added (clause 5.1: new records)."""
        records = tuple(records)
        return make_body(name or self.name, dict(self.relations), self.records + records,
                         self.sha256, self.added + tuple(line(r) for r in records))

    def without(self, records: Iterable, name: str = "") -> "Body":
        """The body with some records taken out."""
        gone = {canonical(r) for r in records}
        kept = tuple(r for r in self.records if r not in gone)
        if len(kept) != len(self.records) - len(gone):
            raise ValueError("a record to take out is not in the body")
        return make_body(name or self.name + " - " + " ".join(line(r) for r in records),
                         dict(self.relations), kept, self.sha256,
                         self.added + tuple("removed: " + line(r) for r in records))

    def text(self) -> str:
        """The body as a body file (section 5.1)."""
        head = "#relations " + " ".join(f"{w}/{n}" for w, n in self.relations)
        return "\n".join([head] + [line(r) for r in self.records]) + "\n"


def make_body(name: str, relations: dict, records: Iterable, sha256: str = "", added: tuple = ()) -> Body:
    """A body from its records.  Two records that state the same are one record (clause 9.2)."""
    seen, kept = set(), []
    for r in records:
        r = canonical(r)
        if r not in seen:
            seen.add(r)
            kept.append(r)
    return Body(name, tuple(sorted(relations.items())), tuple(kept), sha256, tuple(added))


def read_body_text(text: str, name: str = "body", sha256: str = "") -> Body:
    """Read a body from text: one record per line, `#relations` directive at
    the head, other lines beginning with "#" ignored (section 5.1)."""
    relations = {}
    lines = []
    for raw in text.splitlines():
        stripped = raw.strip()
        if not stripped:
            continue
        if stripped.startswith("#"):
            if stripped.split()[0] == "#relations":
                for word, n in parse_relations(stripped).items():
                    if word in relations and relations[word] != n:
                        raise ReadError(f"relation {word!r} declared twice with different numbers")
                    relations[word] = n
            continue
        lines.append(stripped)
    records = [parse_record(l, relations) for l in lines]
    return make_body(name, relations, records, sha256)


def read_body(path) -> Body:
    """Read a body file and record the SHA-256 of the file (section 10)."""
    path = Path(path)
    data = path.read_bytes()
    return read_body_text(data.decode("utf-8"), path.stem, hashlib.sha256(data).hexdigest())


# ----------------------------------------------------------------------------
# Spans (section 5.4)
# ----------------------------------------------------------------------------

@dataclass(frozen=True)
class Span:
    """A span is any sequence of tokens.  Its elements are its element tokens."""
    tokens: tuple

    @property
    def elements(self) -> tuple:
        """The elements of the span: its element tokens, each once (section 5.4)."""
        seen = []
        for t in self.tokens:
            if is_element_token(t) and t not in seen:
                seen.append(t)
        return tuple(seen)

    def text(self) -> str:
        """The span as it is written (section 5.4)."""
        return " ".join(self.tokens)


def span(text: str) -> Span:
    """Read a span from text: any sequence of tokens (section 5.4)."""
    return Span(tuple(text.split()))


def span_records(sp: Span, relations: dict) -> tuple:
    """The records, or record-shaped patterns, a span is made of.

    The span is cut at each "."; a last stretch without "." is read as a
    record-shaped pattern (working convention W5).  Raises ReadError if a
    stretch is not record-shaped.
    """
    pieces, current = [], []
    for t in sp.tokens:
        if t == ".":
            pieces.append(current)
            current = []
        else:
            current.append(t)
    if current:
        pieces.append(current)
    out = []
    for piece in pieces:
        if not piece:
            raise ReadError("empty record in span")
        out.append(canonical(parse_record(" ".join(piece) + " .", relations)))
    return tuple(out)
