"""Two-sum solution with a hash map."""

def two_sum(values: list[int], target: int) -> tuple[int,int] | None:
    """Return indices of the first discovered pair that sums to target."""
    seen: dict[int,int]={}
    for index,value in enumerate(values):
        other=target-value
        if other in seen: return seen[other],index
        seen[value]=index
    return None
