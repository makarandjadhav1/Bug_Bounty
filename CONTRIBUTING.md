# Contributing

Use a pull request. Review the [worksheet](Templates/review.md) before approving material. Write original defensive lessons and verify the linked OWASP guidance. Keep examples synthetic. Check the existing catalog and library for overlap.

Append one line to [reviewed.psv](Resources/reviewed.psv) only after review. Separate fields with a vertical bar. Follow this order.

1. Slot (1 foundations, 2 web defense, 3 remediation, 4 practice, 5 reference)
2. Directory number (00 for Resources), unique lowercase slug, unique title and source key
3. Introduction, technical explanation, real-world relevance, defensive example, prevention techniques, best practices, common mistakes, interview question with answer and summary

Use plain prose without pipes or line breaks. Source keys S, A, C, Q and L select session management, authorization, CSRF prevention, SQL injection prevention and logging. Add verified sources to SOURCES in the validator when expanding the curriculum. Preserve published rows, slugs and publication headers. Correct published notes directly. Avoid edits inside the generated README markers or to PROGRESS.md.

Run from the repository root with Python 3.11 or newer.

```sh
python3 -B scripts/progress_tracker.py
python3 -B scripts/content_validator.py
python3 -B -m unittest discover -s tests -v
```

Include the refreshed dashboard in the review. The validator checks a restricted Markdown style with inline links and simple heading anchors. Inspect rendering, external URLs and semantic overlap manually.
