import unittest
from algorithms.gcd import gcd,lcm
from algorithms.fibonacci import fibonacci_iterative
from algorithms.prime import is_prime,primes_up_to
class NumberTests(unittest.TestCase):
 def test_gcd_signs(self): self.assertEqual(gcd(-18,12),6)
 def test_lcm_zero(self): self.assertEqual(lcm(0,5),0)
 def test_fibonacci(self): self.assertEqual([fibonacci_iterative(i) for i in range(7)],[0,1,1,2,3,5,8])
 def test_prime(self): self.assertTrue(is_prime(97)); self.assertFalse(is_prime(1))
 def test_sieve(self): self.assertEqual(primes_up_to(10),[2,3,5,7])
if __name__=="__main__": unittest.main()
