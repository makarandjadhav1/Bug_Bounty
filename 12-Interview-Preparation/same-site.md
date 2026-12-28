# a SameSite interview case

Published 2026-12-28 · Slot 4

## Introduction

Two sibling subdomains may share a site.

## Technical explanation

Site boundaries can include several origins under one registrable domain and scheme.

## Real-world relevance

A hosted blog and a payroll portal might be same-site.

## Defensive example

Draw separate origin boxes inside one site boundary.

## Prevention techniques

Retain CSRF defenses for sensitive portal requests.

## Best practices

Inventory services sharing the parent domain.

## Common mistakes

Treating same-site as same-origin hides trust differences.

## Interview question

Is SameSite alone sufficient here? Sibling origins can remain same-site.

## Summary

Use layered defenses across sibling services.

## References

- [OWASP Cross Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Request_Forgery_Prevention_Cheat_Sheet.html)
