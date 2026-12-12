# X09 · Protocol fixed before execution · 2026-12-12

Question from registry/integrations.json: can one claim travel between these
tools while retaining its context, assumptions and evidence provenance?
This is a local adapter pilot with one record. It does not test network delivery,
general semantic equivalence, or the correctness of the underlying computation.

Inputs at lab revision f102215888f3ec8e2939b34ae440862398f358e3:

* MATTER 4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7, claim C-0003, its two
  assumptions C-0001 and C-0002, the q0002 result, test and manifest.
* research-boilerplate 6a4b5c47813bae2562486289996d2f348b4a77fe, tools/records.py.
* LINKZ 6bb4ebf0248f96c51084122420a3de337b0a9f01, prototype/engine.js
  and draft spec/v2/knowledge-graph.schema.json.

The independent readout is direct Git blob access using a separate fixed-format
reader for the selected MATTER record. It does not call either project's parser,
the transport adapter or LINKZ. This is a separate implementation of the
readout, not independent evidence for C-0003.

Run the pinned parser, construct a model and evidence envelope using the lab
contracts, and pass the support relation through LINKZ graphProjection. Exchange
the payload by JSON and reconstruct the readout without consulting Git at the
receiving end. Validate both contracts and the LINKZ graph schema. Retain the
original claim status, exact statement, evidence text, assumption identifiers
and titles, source revision/path, test reference, result SHA-256 and NOVA
revision. Require zero differences across these fields. A graph alone is not
expected to carry the claim body.

Four required controls:

1. Remove C-0002 from the received model. Reject the resulting readout.
2. Replace the evidence source revision with another syntactically valid
   SHA. Reject the readout.
3. Remove the evidence node. LINKZ traceRoots must report incomplete ancestry.
4. Duplicate the report in the lineage view. LINKZ assessLineage must identify
   one shared evidence root, not two independent observations.

Pass only if the positive case and all four controls succeed. Preserve a
negative outcome as a result. Missing tools, schemas or Git objects block the
run. Do not count them as evidence against the hypothesis. No commit, release,
scientific claim promotion or changes to upstream repositories in this pilot.
