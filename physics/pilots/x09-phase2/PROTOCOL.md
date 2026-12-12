# X09 phase 2 · frozen comparison · 2026-12-12

Question: do the public LINKZ prototype publisher and its local delivery
simulation preserve the selected MATTER provenance fields for two independent
decoder implementations? A separate arm uses explicit in-memory tube
construction before the same simulation. Neither arm is a network test.

The hand-transcribed expected fixture uses three different MATTER claim
headers at one revision and one common q0002 result. These are three records,
one evidence root, no independent replications. Titles are tested verbatim,
not the full claim bodies. Use pinned research-boilerplate records.parse to
read the actual headers, check the artifact digest, and resolve referenced tests.
Block on missing objects, runtimes, inconsistent source fixture or schema.

For each claim set source MATTER, domain knowledge, topic provenance, kind
result, checked status, shared fixture lineage, and the original title.
Run unmodified LINKZ E.publish and E.simulate at delivery step 3. In the
second arm replace the generated record identifiers, origin revision, assumed
claim IDs, evidence, artifact test reference and lineage graph before simulation.
Use ID "MATTER/" plus claim ID and root "sha256:" plus result hash. Supply
only the resulting draft v2 tube and epistemic assessment to two subprocess
decoders, Python and JavaScript. No fixture, Git access or outer sidecar in
either decoder. The comparator accesses the independent expected fixture.

Each arm passes only with three schema-valid tubes, simulated receipt by
LAMB and MOSAIC for all three records, and exact agreement for every pair
of claim and decoder across all ten readouts: tube ID, source cell, local
record ID, origin revision, title, assumption IDs, test reference, evidence
address, complete known root list and epistemic status. Require three unique
tube IDs and one shared artifact root. Report both arms separately. An adapter
pass does not change a native failure.

For each adapted record independently remove the second assumption, change
the origin revision to forty zeros, or replace the root address by a different
valid-looking digest. Each mutation must still validate against the draft
tube schema and both readouts must differ from the expected reference.
Negative results are retained. The test runner exits successfully when the
observations match the archived result, even if a study arm was negative.

No experiment acceptance, release, scientific promotion, or repo creation.
