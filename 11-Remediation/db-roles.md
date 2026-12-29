# least privilege for reporting databases

Published 2026-12-29 · Slot 3

## Introduction

Reporting services typically need narrow read access.

## Technical explanation

Database grants constrain operations available to a service identity.

## Real-world relevance

A report renderer rarely needs schema modification privileges.

## Defensive example

Grant a dedicated reader access to a view containing approved columns.

## Prevention techniques

Remove inherited write privileges where unnecessary.

## Best practices

Verify effective grants with a disposable database fixture.

## Common mistakes

Sharing an administrator identity defeats service separation.

## Interview question

Why use a view? It can narrow visible columns and rows.

## Summary

Limit the consequence of an application defect.

## References

- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
