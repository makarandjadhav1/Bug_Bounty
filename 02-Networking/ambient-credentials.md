# browser credentials and request intent

Published 2026-12-28 · Slot 1

## Introduction

Browsers can attach credentials automatically.

## Technical explanation

Cookie inclusion depends on destination and cookie policy, independently of user intent.

## Real-world relevance

A settings change needs stronger evidence than a recognized browser.

## Defensive example

Require a valid anti-forgery token for a preference update.

## Prevention techniques

Keep state changes out of GET handlers.

## Best practices

Map every browser-authenticated write path.

## Common mistakes

Assuming a cookie proves consent confuses two decisions.

## Interview question

Why review forms separately? Browsers can submit forms across origins.

## Summary

Establish request legitimacy for authenticated writes.

## References

- [OWASP Cross Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Request_Forgery_Prevention_Cheat_Sheet.html)
