# session cookie security attributes

Published 2026-12-27 · Slot 2

## Introduction

Cookie attributes restrict browser behavior.

## Technical explanation

Secure limits transmission to secure connections and HttpOnly restricts script access.

## Real-world relevance

A browser may hold a session across many page loads.

## Defensive example

For an HTTPS application use Secure, HttpOnly and an appropriate SameSite policy.

## Prevention techniques

Avoid a broad Domain attribute when host scope suffices.

## Best practices

Inspect the actual Set-Cookie response in a fixture.

## Common mistakes

HttpOnly still allows cookies on script-initiated requests.

## Interview question

Does Secure encrypt storage? It governs transport.

## Summary

Set each attribute for a specific boundary.

## References

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
