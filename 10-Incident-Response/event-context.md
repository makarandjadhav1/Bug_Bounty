# context in security events

Published 2026-12-30 · Slot 1

## Introduction

A useful event explains a decision.

## Technical explanation

Actor, action, object and outcome connect a request to its result.

## Real-world relevance

Responders need to distinguish denied changes from completed ones.

## Defensive example

Record a policy denial with a pseudonymous actor and resource class.

## Prevention techniques

Exclude unnecessary personal fields from the schema.

## Best practices

Use stable codes for outcomes.

## Common mistakes

A generic error message loses the decision context.

## Interview question

Why record the outcome? An attempt and a successful change demand different responses.

## Summary

Design events around questions responders need answered.

## References

- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
