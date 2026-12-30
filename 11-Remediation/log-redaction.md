# credential redaction in diagnostics

Published 2026-12-30 · Slot 3

## Introduction

Debug output can carry authentication secrets.

## Technical explanation

Request headers and exception context may flow into several sinks.

## Real-world relevance

A support bundle may outlive the original session.

## Defensive example

Allow only request ID, route template and response status in a diagnostic event.

## Prevention techniques

Exclude authorization headers and cookies before serialization.

## Best practices

Use synthetic markers to test every sink.

## Common mistakes

Redacting only the console misses exported traces.

## Interview question

Where should filtering happen? Filter before events fan out.

## Summary

Keep secrets out of the logging pipeline.

## References

- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
