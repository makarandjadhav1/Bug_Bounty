# identity and permission boundaries

Published 2026-12-26 · Slot 1

## Introduction

Signing in establishes identity.

## Technical explanation

Authorization evaluates a requested action against the resource and current policy.

## Real-world relevance

Two accountants may see different payroll records.

## Defensive example

Give a reviewer read access to assigned reports only.

## Prevention techniques

Require an explicit grant before returning a record.

## Best practices

Document which relationship grants access.

## Common mistakes

Treating every employee as trusted exposes private data.

## Interview question

Does a valid login permit editing? The edit needs its own grant.

## Summary

Separate identity checks from permission decisions.

## References

- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
