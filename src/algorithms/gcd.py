"""Number theory helpers based on Euclid's algorithm."""
def gcd(a: int, b: int) -> int:
    """Return the non-negative greatest common divisor."""
    a,b=abs(a),abs(b)
    while b: a,b=b,a%b
    return a

def lcm(a: int, b: int) -> int:
    """Return the least common multiple; zero if either input is zero."""
    return 0 if not a or not b else abs(a//gcd(a,b)*b)
