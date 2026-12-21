# Recursion

A recursive function calls itself on a smaller problem. Every recursive design needs a base case and progress toward that base case.

Factorial is a simple example: `factorial(0)` is one, and `factorial(n)` is `n * factorial(n - 1)`. Deep recursion can exceed Python's recursion limit, so loops are often safer for large inputs.
