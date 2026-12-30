# a logging outage exercise

Published 2026-12-30 · Slot 4

## Introduction

Explore how a service behaves when telemetry is unavailable.

## Technical explanation

Synchronous logging may block request processing if the sink stalls.

## Real-world relevance

A collector outage can affect otherwise healthy applications.

## Defensive example

Use a fake sink that times out and observe a local fixture.

## Prevention techniques

Bound buffering and define overflow behavior.

## Best practices

Alert on dropped records through an independent signal.

## Common mistakes

Unlimited retry queues can consume application memory.

## Interview question

Should requests continue? Decide according to audit requirements and service risk.

## Summary

Specify failure behavior before an outage.

## References

- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
