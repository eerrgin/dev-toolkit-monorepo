"""Sliding-window algorithms for contiguous sequence problems."""

def max_window_sum(values: list[float], width: int) -> float:
    """Return the maximum sum among fixed-width contiguous windows."""
    if width<=0 or width>len(values): raise ValueError("width must be between 1 and len(values)")
    current=sum(values[:width]); best=current
    for i in range(width,len(values)):
        current+=values[i]-values[i-width]
        best=max(best,current)
    return best
