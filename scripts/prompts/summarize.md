Below are files from the research repository "{{name}}" ({{description}}), each headed by its path. Some
are cut short. It is a research project, not peer reviewed. Everything you need is below: do not use any tool,
do not read or search files, answer from this text alone.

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
      "path": "the path, as headed below, of the file it is recorded in",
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

{{files}}
