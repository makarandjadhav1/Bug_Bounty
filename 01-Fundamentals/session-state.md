# session state across requests

Published 2026-12-27 · Slot 1

## Introduction

HTTP requests can arrive independently.

## Technical explanation

An opaque session ID lets the server retrieve state associated with a browser.

## Real-world relevance

A shopping basket can survive navigation between pages.

## Defensive example

Keep the customer record in a server-side session store.

## Prevention techniques

Generate unpredictable identifiers with the framework session manager.

## Best practices

Treat the identifier as a secret.

## Common mistakes

Embedding personal details in an ID leaks context.

## Interview question

Why protect an opaque value? Possession may confer access.

## Summary

Keep session meaning on the server.

## References

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
