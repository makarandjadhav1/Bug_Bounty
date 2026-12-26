# SYSTEM SHIELD

![System Shield · Defensive security field notes by Makarand Jadhav](Resources/shield.svg)

[![Daily learning](https://github.com/makarandjadhav1/Bug_Bounty/actions/workflows/daily-learning.yml/badge.svg)](https://github.com/makarandjadhav1/Bug_Bounty/actions/workflows/daily-learning.yml)
![Focus](https://img.shields.io/badge/focus-defensive_security-00FF9D?labelColor=10251E)
![Runtime](https://img.shields.io/badge/Python-3.11%2B-FFF7E9?labelColor=10251E)

**Makarand Jadhav** · A study library for engineers learning how to protect applications, review changes and explain security decisions.

[Study map](#study-map) · [Daily assignments](ROADMAP.md) · [Library](PROGRESS.md) · [Operations](Resources/OPERATIONS.md) · [Contribute](CONTRIBUTING.md) · [Disclosure](SECURITY.md)

## Library status

<!-- library:start -->
**4** lessons published · **21** reviewed lessons waiting · **0 / 365** complete sets

Latest publication · [an interview exercise on role changes](12-Interview-Preparation/role-change.md)
<!-- library:end -->

GitHub Actions publishes reviewed notes at 09:00, 12:00, 15:00, 18:00 and 21:00 IST when material is available. Statistics measure publications only. Personal study, practical experience and findings are never inferred.

## Study map

Start with a fictional document portal. For each topic, trace one decision from a requirement through a control to evidence that it works. Use the [review template](Templates/review.md) to record uncertainties.

| Days | Collection | Focus |
| --- | --- | --- |
| 1–35 | [Fundamentals](01-Fundamentals/) | Authorization boundaries · Session lifecycle · Browser request intent · SQL safety · Security telemetry |
| 36–63 | [Networking](02-Networking/) | DNS resolution · TLS trust · Network segmentation · Firewall policy |
| 64–91 | [Linux](03-Linux/) | Filesystem permissions · Service isolation · Package provenance · Local audit records |
| 92–119 | [Web Security](04-Web-Security/) | Browser origins · Content security policy · Cache privacy · File uploads |
| 120–147 | [OWASP](05-OWASP/) | Access control review · Configuration baselines · Dependency inventory · Design review |
| 148–175 | [Secure Coding](06-Secure-Coding/) | Input contracts · Output encoding · Error handling · Secret storage |
| 176–203 | [API Security](07-API-Security/) | Object permissions · Request schemas · Rate budgets · API version retirement |
| 204–231 | [Cloud Security](08-Cloud-Security/) | Workload identity · Storage permissions · Encryption key lifecycle · Backup isolation |
| 232–252 | [Digital Forensics](09-Digital-Forensics/) | Evidence handling · Clock alignment · File metadata |
| 253–280 | [Incident Response](10-Incident-Response/) | Incident triage · Containment criteria · Service restoration · Post-incident review |
| 281–308 | [Remediation](11-Remediation/) | Patch prioritization · Regression coverage · Configuration drift · Rollback planning |
| 309–329 | [Interview Preparation](12-Interview-Preparation/) | Architecture interviews · Code review interviews · Incident communication |
| 330–350 | [Responsible Disclosure](13-Responsible-Disclosure/) | Scope agreements · Private reporting · Coordinated publication |
| 351–364 | [Security Checklists](14-Security-Checklists/) | Launch review · Access recertification |

## Responsible disclosure

Work in local fixtures or explicitly authorized environments. Keep sensitive evidence private and follow the [disclosure process](SECURITY.md).

[Reviewed catalog](Resources/reviewed.psv) · [Historical activity log](daily-log/activity.md)
