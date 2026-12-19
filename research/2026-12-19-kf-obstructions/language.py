"""Finite forbidden-word continued-fraction languages, using only the stdlib.

Constraints apply to the *whole* digit sequence, including a cylinder's fixed
prefix.  DFA states are the longest suffix which is a proper prefix of a
forbidden word.  States without any infinite continuation are removed.

Every ``*_outer`` result is an exact rational enclosure, not a floating-point
approximation.  Endpoint enclosures are obtained by truncating an eventually
periodic extremal sequence and allowing its remaining CF tail to range in [0,1].
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import islice
from typing import Iterable, Iterator

Word = tuple[int, ...]
State = Word
Outer = tuple[Fraction, Fraction]
Matrix = tuple[int, int, int, int]


def _word(values: Iterable[int]) -> Word:
    result = tuple(values)
    if any(not isinstance(d, int) or isinstance(d, bool) or d < 1 for d in result):
        raise ValueError("continued-fraction digits must be positive integers")
    return result


def cf_matrix(word: Iterable[int]) -> Matrix:
    """Return (p_n, p_{n-1}, q_n, q_{n-1}) for [0; word].

    Thus the map attaching a real CF tail x is
    ``(p_n + p_{n-1}*x)/(q_n + q_{n-1}*x)``.  The empty word is the identity.
    """
    p, p_previous, q, q_previous = 0, 1, 1, 0
    for digit in _word(word):
        p, p_previous = digit * p + p_previous, p
        q, q_previous = digit * q + q_previous, q
    return p, p_previous, q, q_previous


def cf_apply(matrix: Matrix, tail: Fraction | int = 0) -> Fraction:
    """Apply a CF prefix matrix exactly to a rational tail."""
    p, previous_p, q, previous_q = matrix
    tail = Fraction(tail)
    return (p + previous_p * tail) / (q + previous_q * tail)


def cf_value(word: Iterable[int], tail: Fraction | int = 0) -> Fraction:
    """Evaluate [0; word + tail] exactly; with no digits the result is tail."""
    return cf_apply(cf_matrix(word), tail)


def cf_outer(word: Iterable[int]) -> Outer:
    """Enclose every [0; word, ...] whose remaining CF tail lies in [0,1]."""
    matrix = cf_matrix(word)
    ends = cf_apply(matrix, 0), cf_apply(matrix, 1)
    return min(ends), max(ends)


@dataclass(frozen=True)
class EventuallyPeriodic:
    """Digit sequence ``prefix + period + period + ...``."""

    prefix: Word
    period: Word

    def __post_init__(self) -> None:
        if not self.period:
            raise ValueError("the period must be nonempty")

    def __iter__(self) -> Iterator[int]:
        yield from self.prefix
        while True:
            yield from self.period

    def digits(self, count: int) -> Word:
        if count < 0:
            raise ValueError("count must be nonnegative")
        return tuple(islice(iter(self), count))

    def outer(self, depth: int = 80) -> Outer:
        return cf_outer(self.digits(depth))


class Language:
    """Infinite digit sequences avoiding finitely many forbidden words.

    Forbidden words containing digits outside the alphabet have no effect.
    ``scan`` and ``step`` return None when there is no infinite continuation;
    this includes prefixes which are locally legal but lead to dead states.
    The empty forbidden word, if supplied, gives the empty language.
    """

    def __init__(self, digits: Iterable[int], forbidden: Iterable[Iterable[int]]):
        self.digits = tuple(sorted(set(_word(digits))))
        if not self.digits:
            raise ValueError("the alphabet must be nonempty")
        self.forbidden = tuple(sorted(set(_word(word) for word in forbidden)))
        active = tuple(w for w in self.forbidden if all(d in self.digits for d in w))
        self.active_forbidden = active
        prefixes = {()}
        for word in active:
            prefixes.update(word[:length] for length in range(1, len(word)))
        ordered_prefixes = sorted(prefixes, key=lambda s: (-len(s), s))

        def raw_step(state: State, digit: int) -> State | None:
            suffix = state + (digit,)
            if any(not w or suffix[-len(w):] == w for w in active):
                return None
            return next(s for s in ordered_prefixes if not s or suffix[-len(s):] == s)

        raw: dict[State, dict[int, State | None]] = {}
        queue = deque([()])
        queued = {()}
        while queue:
            state = queue.popleft()
            outgoing = {digit: raw_step(state, digit) for digit in self.digits}
            raw[state] = outgoing
            for target in outgoing.values():
                if target is not None and target not in queued:
                    queued.add(target)
                    queue.append(target)

        # In a finite graph, an infinite path exists precisely when successive
        # elimination of vertices with no surviving outgoing edge keeps it.
        live = set(raw)
        while True:
            dead = {s for s in live if not any(t in live for t in raw[s].values())}
            if not dead:
                break
            live.difference_update(dead)
        self.states = tuple(sorted(live))
        self.transitions = {
            s: {d: t if t in live else None for d, t in raw[s].items()}
            for s in self.states
        }
        self.initial_state: State | None = () if () in live else None
        self._extrema: dict[tuple[State, bool], EventuallyPeriodic] = {}

    def step(self, state: State | None, digit: int) -> State | None:
        """Append one digit, retaining only infinitely extendable prefixes."""
        if state is None:
            return None
        return self.transitions.get(tuple(state), {}).get(digit)

    def scan(self, word: Iterable[int]) -> State | None:
        state = self.initial_state
        for digit in _word(word):
            state = self.step(state, digit)
            if state is None:
                return None
        return state

    def allowed_digits(self, state: State) -> tuple[int, ...]:
        return tuple(d for d in self.digits if self.step(state, d) is not None)

    def extremal_tail(self, state: State | None, minimize: bool) -> EventuallyPeriodic | None:
        """Extremize [0; tail] at this state using alternating lexicographic order.

        At odd positions the largest feasible digit minimizes the CF; at even
        positions the smallest does.  Remembering state and parity detects an
        eventual cycle.  Every feasible edge has an infinite continuation.
        """
        if state is None or tuple(state) not in self.transitions:
            return None
        state = tuple(state)
        key = state, bool(minimize)
        if key in self._extrema:
            return self._extrema[key]
        seen: dict[tuple[State, bool], int] = {}
        digits: list[int] = []
        choose_largest = bool(minimize)
        while (state, choose_largest) not in seen:
            seen[state, choose_largest] = len(digits)
            choices = self.allowed_digits(state)
            digit = max(choices) if choose_largest else min(choices)
            digits.append(digit)
            next_state = self.step(state, digit)
            assert next_state is not None
            state = next_state
            choose_largest = not choose_largest
        cut = seen[state, choose_largest]
        result = EventuallyPeriodic(tuple(digits[:cut]), tuple(digits[cut:]))
        self._extrema[key] = result
        return result

    def endpoint_outer(self, word: Iterable[int], minimize: bool, depth: int = 80) -> Outer | None:
        """Enclose the minimum/maximum of a whole-prefix cylinder.

        ``depth`` counts appended extremal-tail digits.  A CF prefix of odd
        length reverses order, which is accounted for when selecting the tail.
        """
        if depth < 0:
            raise ValueError("depth must be nonnegative")
        word = _word(word)
        state = self.scan(word)
        tail = self.extremal_tail(state, bool(minimize) != bool(len(word) % 2))
        if tail is None:
            return None
        return cf_outer(word + tail.digits(depth))

    def hull_outer(self, word: Iterable[int], depth: int = 80) -> Outer | None:
        """Outer enclosure of the convex hull of a whole-prefix cylinder."""
        word = _word(word)
        minimum = self.endpoint_outer(word, True, depth)
        maximum = self.endpoint_outer(word, False, depth)
        if minimum is None or maximum is None:
            return None
        return minimum[0], maximum[1]

    def cylinder(self, word: Iterable[int]) -> Cylinder:
        return Cylinder(self, _word(word))


@dataclass(frozen=True)
class Cylinder:
    """Cylinder with constraints on the full prefix, not only on its tail."""

    language: Language
    word: Word

    def __post_init__(self) -> None:
        object.__setattr__(self, "word", _word(self.word))

    @property
    def state(self) -> State | None:
        return self.language.scan(self.word)

    @property
    def empty(self) -> bool:
        return self.state is None

    def extend(self, word: Iterable[int]) -> Cylinder:
        return Cylinder(self.language, self.word + _word(word))

    def endpoint_outer(self, minimize: bool, depth: int = 80) -> Outer | None:
        return self.language.endpoint_outer(self.word, minimize, depth)

    def hull_outer(self, depth: int = 80) -> Outer | None:
        return self.language.hull_outer(self.word, depth)


def generalized_hull_outer(
    U: Iterable[int], V: Iterable[int], L1: Language, L2: Language, depth: int = 80,
) -> Outer | None:
    """Enclose the hull of (C_L1(U)+C_L2(V)) union (C_L2(U)+C_L1(V)).

    Either assignment may be empty.  Return None only if both are empty.
    """
    U, V = _word(U), _word(V)
    assignments: list[Outer] = []
    for left_language, right_language in ((L1, L2), (L2, L1)):
        left = left_language.hull_outer(U, depth)
        right = right_language.hull_outer(V, depth)
        if left is not None and right is not None:
            assignments.append((left[0] + right[0], left[1] + right[1]))
    if not assignments:
        return None
    return min(a[0] for a in assignments), max(a[1] for a in assignments)
