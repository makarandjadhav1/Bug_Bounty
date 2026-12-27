# a guide to session timeout terminology

Published 2026-12-27 · Slot 5

## Introduction

Timeouts limit different kinds of exposure.

## Technical explanation

Idle limits measure inactivity while absolute limits measure total session age.

## Real-world relevance

A continuously used dashboard may never hit an idle limit.

## Defensive example

Model a session active every minute until its fixed lifetime ends.

## Prevention techniques

Enforce both clocks on the server.

## Best practices

Document when users must authenticate again.

## Common mistakes

Client timers alone can drift or disappear.

## Interview question

Can activity extend an absolute limit? A fixed deadline persists.

## Summary

Choose both limits according to application risk.

## References

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
