# session renewal after authentication

Published 2026-12-27 · Slot 3

## Introduction

Login changes a session's privilege level.

## Technical explanation

Rotation assigns a fresh identifier and invalidates its predecessor.

## Real-world relevance

An anonymous cart may become associated with saved addresses.

## Defensive example

Copy only approved cart fields into a new authenticated session.

## Prevention techniques

Retire the old identifier before granting account privileges.

## Best practices

Check that only the new session resolves to the account.

## Common mistakes

Reusing anonymous IDs carries old trust forward.

## Interview question

When else should IDs change? Renew them on privilege elevation.

## Summary

Bind elevated privileges to fresh sessions.

## References

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
