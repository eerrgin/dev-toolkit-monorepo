# Errors and Exceptions

Use exceptions for exceptional or invalid states, not as a substitute for ordinary branching. Raise a specific built-in exception where possible: `ValueError` for an invalid value and `TypeError` for an invalid type.

Catch only errors you can handle. Avoid empty `except` blocks because they hide bugs. Include context when re-raising an exception so the caller can understand what failed.
