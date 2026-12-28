# origin validation behind a proxy

Published 2026-12-28 · Slot 3

## Introduction

A proxy can change the host seen by an application.

## Technical explanation

Origin checks compare scheme, host and port against a trusted target origin.

## Real-world relevance

Externally secure traffic may reach the application over an internal hop.

## Defensive example

Configure the canonical public origin per environment.

## Prevention techniques

Reject unexpected origins and define a safe missing-header policy.

## Best practices

Trust forwarded metadata only from managed proxies.

## Common mistakes

Substring comparison can accept unrelated hosts.

## Interview question

What if Origin is absent? Consider validated Referer fallback or reject.

## Summary

Compare complete origins against trusted configuration.

## References

- [OWASP Cross Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Request_Forgery_Prevention_Cheat_Sheet.html)
