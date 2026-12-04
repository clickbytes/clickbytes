You are reading the research repository "{{name}}" in the current directory ({{description}}).
It is a research project, not peer reviewed. Read README.md first, then whatever files hold its hypothesis,
claims, results, clues, cards or open questions (look for folders such as claims/, registry/, cards/, research/,
analysis/, and files such as HYPOTHESIS.md, RESEARCH_PROGRAM.md, EVIDENCE_GAPS.md, OPEN_QUESTIONS.md).
Do not modify any file.

Report only what the repository itself states. Do not add outside knowledge, do not upgrade a conjecture into a
result, and do not praise. If the repository says a result is preliminary, unchecked or refuted, say so in the
status. Write in English.

Answer with one JSON object and nothing else, in a ```json fence, of this shape:

```json
{
  "title": "the project's name as the repository gives it",
  "hypothesis": "what the project proposes, in at most three sentences",
  "findings": [
    {
      "id": "the repository's own identifier for it, if it has one, else empty",
      "path": "the file it is recorded in, relative to the repository root",
      "title": "the finding in one line that can stand alone",
      "statement": "one to three sentences: what was found, with its numbers and their denominators",
      "status": "supported | refuted | open | reported"
    }
  ],
  "open_questions": ["at most five, one line each"]
}
```

At most twelve findings, the most substantive first. `supported` means the repository shows evidence it
checked; `reported` means it is stated or taken from a source without a check; `open` means it is posed and not
settled; `refuted` means the repository itself records it as wrong.
