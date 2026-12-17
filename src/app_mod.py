def select_diverse_examples(examples: list[str], k: int) -> list[str]:
    if k <= 0 or not examples:
        return []
    selected = [examples[0]]
    pool = examples[1:]
    while len(selected) < k and pool:
        best = max(pool, key=lambda c: min(1.0 - len(set(c.lower().split()) & set(s.lower().split())) / max(1, len(set(c.lower().split()) | set(s.lower().split()))) for s in selected))
        selected.append(best)
        pool.remove(best)
    return selected
