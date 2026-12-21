# Designing Command-Line Tools

A command-line program should provide clear help, validate arguments, and return useful exit codes. Keep argument parsing separate from reusable business logic so functions can be tested without launching a process.

For production tools, Python's `argparse` module is a good standard-library starting point.
