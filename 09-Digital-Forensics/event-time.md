# a timeline glossary for investigators

Published 2026-12-30 · Slot 5

## Introduction

Timeline reconstruction needs more than one clock.

## Technical explanation

Event time describes occurrence while ingestion time describes collection.

## Real-world relevance

A disconnected endpoint can send old events after reconnecting.

## Defensive example

Label both times in a fictional incident table with UTC offsets.

## Prevention techniques

Synchronize clocks and preserve original timestamps.

## Best practices

Record known clock uncertainty during analysis.

## Common mistakes

Sorting only by arrival time can reverse causality.

## Interview question

What explains a large gap? Check buffering and clock drift before inferring delay.

## Summary

Preserve timing context when correlating records.

## References

- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
