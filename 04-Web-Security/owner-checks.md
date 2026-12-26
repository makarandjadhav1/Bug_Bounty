# ownership checks in web handlers

Published 2026-12-26 · Slot 2

## Introduction

A record identifier selects data.

## Technical explanation

A server can constrain a lookup by both record ID and the authenticated account.

## Real-world relevance

An invoice URL may survive a change of account on a shared computer.

## Defensive example

Load invoices through the current account's invoice collection.

## Prevention techniques

Derive account membership on the server.

## Best practices

Test two accounts with disjoint invoice sets.

## Common mistakes

A hidden account field remains client input.

## Interview question

Can a random ID replace this check? It only reduces guessability.

## Summary

Scope every lookup to an authorized collection.

## References

- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
