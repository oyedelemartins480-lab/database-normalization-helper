"""Attribute closure, candidate keys and normal-form checks from functional dependencies."""
from itertools import combinations


def parse(text):
    """'A,B->C; C->D' into [(frozenset, frozenset)]."""
    side = lambda s: frozenset(x.strip() for x in s.split(",") if x.strip())
    return [tuple(map(side, fd.split("->"))) for fd in text.split(";") if fd.strip()]


def closure(attrs, fds):
    result = set(attrs)
    while True:
        added = {a for lhs, rhs in fds if lhs <= result for a in rhs} - result
        if not added:
            return frozenset(result)
        result |= added


def candidate_keys(relation, fds):
    keys = []
    for size in range(1, len(relation) + 1):
        for combo in map(frozenset, combinations(sorted(relation), size)):
            if not any(k <= combo for k in keys) and closure(combo, fds) >= relation:
                keys.append(combo)
    return keys


def normal_form(relation, fds):
    keys = candidate_keys(relation, fds)
    prime = set().union(*keys)
    nontrivial = [(l, r - l) for l, r in fds if r - l]
    for lhs, rhs in nontrivial:
        if any(lhs < k for k in keys) and rhs - prime:
            return "1NF"
    superkey = lambda x: closure(x, fds) >= relation
    if any(not superkey(l) and r - prime for l, r in nontrivial):
        return "2NF"
    if any(not superkey(l) for l, _ in nontrivial):
        return "3NF"
    return "BCNF"


if __name__ == "__main__":
    relation = frozenset({"student", "course", "lecturer", "office"})
    fds = parse("student,course->lecturer; lecturer->office")
    print("keys:", [sorted(k) for k in candidate_keys(relation, fds)])
    print("highest normal form:", normal_form(relation, fds))
