"""Validate the piece-placement field of a FEN string (setup sanity check)."""

LIMITS = {"K": 1, "k": 1, "Q": 9, "q": 9, "R": 10, "r": 10, "B": 10, "b": 10,
          "N": 10, "n": 10, "P": 8, "p": 8}


def check_placement(placement):
    """Return a list of problems; an empty list means the setup is plausible."""
    problems = []
    ranks = placement.split("/")
    if len(ranks) != 8:
        return ["expected 8 ranks, found %d" % len(ranks)]
    counts = {}
    for i, rank in enumerate(ranks):
        width = 0
        for ch in rank:
            if ch.isdigit():
                width += int(ch)
            elif ch in LIMITS:
                width += 1
                counts[ch] = counts.get(ch, 0) + 1
            else:
                problems.append("rank %d: bad character %r" % (8 - i, ch))
        if width != 8:
            problems.append("rank %d: width %d, expected 8" % (8 - i, width))
    for king in "Kk":
        if counts.get(king, 0) != 1:
            problems.append("need exactly one %s" % king)
    for ch, limit in LIMITS.items():
        if counts.get(ch, 0) > limit:
            problems.append("too many %s: %d" % (ch, counts[ch]))
    for pawn_rank in (ranks[0], ranks[7]):
        if "P" in pawn_rank or "p" in pawn_rank:
            problems.append("pawn on first or eighth rank")
            break
    return problems
