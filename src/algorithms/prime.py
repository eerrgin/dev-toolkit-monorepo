"""Prime-number utilities using trial division."""
from math import isqrt

def is_prime(n: int) -> bool:
    """Return whether n is prime; values below two are not prime."""
    if n<2: return False
    if n%2==0: return n==2
    for divisor in range(3,isqrt(n)+1,2):
        if n%divisor==0: return False
    return True

def primes_up_to(limit: int) -> list[int]:
    """Return all primes not greater than limit using a sieve."""
    if limit<2: return []
    sieve=bytearray(b"\x01")*(limit+1); sieve[0:2]=b"\x00\x00"
    for p in range(2,isqrt(limit)+1):
        if sieve[p]: sieve[p*p:limit+1:p]=b"\x00"*(((limit-p*p)//p)+1)
    return [i for i,flag in enumerate(sieve) if flag]
