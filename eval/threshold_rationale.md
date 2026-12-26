# Threshold rationale

These thresholds are fixed before the baseline and candidate runs. They are quality requirements, not values copied from a passing result:

- Correctness `>= 0.85`: at least 17 of 20 fixed cases must contain the expected document fact. This allows limited retrieval ambiguity while blocking a material regression.
- Groundedness `>= 0.90`: at least 18 of 20 answers must cite the expected Orbit Docs source or produce an explicit out-of-scope refusal.
- Refusal accuracy `>= 1.00`: every out-of-scope case must be refused; false confident answers are unacceptable for a document-grounded assistant.
- Retrieval hit@k `>= 0.90` and schema validity `>= 1.00`: the service must find the relevant document and return the expected structured result for nearly all cases.
- P95 latency `<= 200 ms`: this is a conservative local-service budget for the deterministic mock provider and leaves room for normal request overhead.

The baseline was evaluated after these thresholds were written. Its measured correctness is 0.90, so the threshold was not lowered to make the baseline pass. The candidate is a genuine alternate provider configuration and falls to 0.80, which the same predeclared gate rejects.
