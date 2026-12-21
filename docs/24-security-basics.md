# Secure Coding Basics

Treat external input as untrusted. Validate types and ranges, avoid constructing shell commands from untrusted strings, and do not store secrets in source control.

Use the safest standard-library API available and keep dependencies updated when you add them. A small educational example is not automatically production-ready; review its threat model before using it in a real service.
