# structured logging at web boundaries

Published 2026-12-30 · Slot 2

## Introduction

Request metadata can contain unexpected characters.

## Technical explanation

A format-aware serializer encodes reserved delimiters inside field values.

## Real-world relevance

A multiline customer label can confuse line-oriented collectors.

## Defensive example

Send named fields through a JSON logger and parse the output in a test.

## Prevention techniques

Normalize disallowed controls before export.

## Best practices

Test the complete serialization and ingestion path.

## Common mistakes

Concatenating raw strings can break record boundaries.

## Interview question

Why parse the emitted record? It confirms the collector sees the intended fields.

## Summary

Preserve one logical event per record.

## References

- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
