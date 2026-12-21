def _valid(pair):
    return (
        isinstance(pair, (list, tuple))
        and len(pair) == 2
        and all(isinstance(value, int) and not isinstance(value, bool) for value in pair)
        and pair[0] <= pair[1]
    )


def merge_ranges(ranges):
    merged = []
    for start, end in sorted(([p[0], p[1]] for p in ranges if _valid(p))):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
