# ADR 0001: The LLM extracts, deterministic rules decide

**Status:** accepted

## Context

Approving a pump that cannot meet a requirement is the most expensive error this system can make. LLM output is probabilistic, and embedding similarity barely separates "12 bar" from "16 bar".

## Decision

- The LLM only turns an RFQ into structured requirements, each with page and quote evidence.
- Pure Python rules compare each requirement with the product and return `PASS`, `FAIL` or `UNKNOWN`.
- Any critical `FAIL` rejects the product. With no `FAIL`, any `UNKNOWN` sends it to human review.
- Vector search only ranks products that were not rejected. It never changes a verdict.

## Consequences

- Verdicts are reproducible, testable and explainable.
- Every new requirement type needs an explicit rule.
- Extraction errors can still cause wrong verdicts, so extraction is evaluated separately from the rules.
