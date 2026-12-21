"""String algorithms commonly used in coding exercises."""

def longest_common_prefix(values: list[str]) -> str:
    """Return the longest prefix shared by every string."""
    if not values: return ""
    prefix=values[0]
    for value in values[1:]:
        while not value.startswith(prefix) and prefix: prefix=prefix[:-1]
        if not prefix: break
    return prefix

def run_length_encode(value: str) -> list[tuple[str,int]]:
    """Encode adjacent repeated characters as character/count pairs."""
    if not value: return []
    result=[]; current=value[0]; count=1
    for char in value[1:]:
        if char==current: count+=1
        else: result.append((current,count)); current=char; count=1
    result.append((current,count)); return result
