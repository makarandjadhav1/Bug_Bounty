# safe sorting in data tables

Published 2026-12-29 · Slot 2

## Introduction

Column selection affects query structure.

## Technical explanation

Most drivers cannot bind column identifiers as ordinary values.

## Real-world relevance

A report page may offer sorting by date or total.

## Defensive example

Map the choice “recent” to a fixed creation-date expression.

## Prevention techniques

Reject options absent from the server map.

## Best practices

Keep sort direction in a separate closed set.

## Common mistakes

Quoting arbitrary input can introduce dialect-specific errors.

## Interview question

Why use a map? Only reviewed SQL fragments reach the statement.

## Summary

Expose named sorting options with fixed meanings.

## References

- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
