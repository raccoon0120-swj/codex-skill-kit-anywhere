---
name: counterexample-hunter
description: "Use after a solution passes the task's examples, when hidden tests decide the score - compares it to a brute-force oracle on many small random inputs, shrinks any mismatch and keeps it as a test. Do NOT use when no slow-but-sure reference or checker can be written."
---

# Counterexample Hunter

Example tests only show that the solution works on the cases you already thought of. Look for an input that breaks it before the hidden tests do.

## Steps

1. **Start green.** The task's examples and the `test-driven-development` tests must pass first. If they fail, use `systematic-debugging` instead.
2. **Write the oracle.** In a scratch folder `stress/` in the workspace, write `brute`: the simplest version that is obviously correct (try every option, simulate step by step). It may be exponential; it only sees tiny inputs. Do not copy code or helper functions from the solution, or both can share the same bug.
   - If no brute force exists, write a `check(input, output)` that tests the properties of a valid answer (sorted, a permutation, the sum matches, the path exists and has the claimed length).
3. **Write the generator.** `gen(seed)` returns one valid input: small sizes (n from 1 to about 8), small value ranges, and the statement's special values when they are allowed (0, negatives, duplicates, equal elements, n = 1). Never generate inputs the statement rules out.
4. **Run the stress loop** with fixed seeds, stopping at the first mismatch:

```python
for seed in range(2000):
    case = gen(seed)
    if solve(case) != brute(case):
        print("seed", seed, case, solve(case), brute(case))
        break
else:
    print("no counterexample in 2000 cases")
```

   For a program that reads stdin, run both sides with `subprocess` and compare the text output. For other languages see `../test-driven-development/references/languages.md`.
5. **Shrink.** Lower the maximum n and value range and run again until the failing input is as small as you can get. Small inputs make the cause visible.
6. **Decide who is wrong.** Work the shrunk input out by hand against the statement. If `brute` or `gen` is wrong, fix it and go back to step 4.
7. **Keep it.** Add the shrunk input as a regression test with the hand-checked answer, fix the cause with `systematic-debugging`, then re-run the same seeds and 2000 new ones.
8. **Record.** Append `- counterexample <input> -> <cause> -> <test name>` to the Decision log in `TASK_BRIEF.md`. If none was found, record the seed range and sizes tried.

## Rules

- "No counterexample" is evidence for the tried sizes only. Report the seed range and maximum n, not "correct".
- Never change a test's expected value to match the solution's output.
- Keep a run under about 30 s. Large-input speed is `benchmark`'s job.
- Delete `stress/` before submitting, or leave it out of the deliverable.

## Kit additions: counterexample review (requirements first)

The aim is to expose wrong assumptions in the implementation, not to add tests. Run this for
every important function, and before submitting a C-grade task (`kit task submit` refuses a
C task without a record for its requirements, or with one still PROPOSED).

1. **Black box first.** Before reading the implementation, derive counterexamples from the
   requirements only (`TASK_BRIEF.md` `## Requirements`, `kit req list`).
   - Claude Code: delegate to the `counterexample-blackbox` subagent
     (`.claude/agents/counterexample-blackbox.md`; it has no file tools). Put only the
     requirements and the signature in its prompt, never source code.
   - Codex: no subagent here. Start a separate session that is given only the requirements,
     or do an explicit black-box pass before opening any source file. Record that its
     independence is weaker.
2. **White box.** Read the implementation, list what it relies on (sorted, unique keys, not
   empty, fixed types, fits in memory, ...) and build one input that breaks each assumption.
3. **Drop duplicates.** An input an existing test already covers is rejected with the reason:
   `kit ce reject CE-007 --reason "covered by TC-012"`.
4. **Select.** Keep 5 to 10 high-value items per important function. An item whose
   `--would-catch` (the wrong implementation it exposes) you cannot write is not recorded.
5. **Ask, do not guess.** If the requirements do not decide the expected result, mark it
   `kit ce needs-spec CE-004 --question "..."` and ask the reviewer. Only the reviewer's
   answer resolves it: `kit ce resolve CE-004 --expected "..." --quote "<their words>"`.
6. **Convert and run.** Turn each ACCEPTED item into a test, link it with
   `kit trace link TC-031 --req REQ-004 --locator <file>::<test> --case counterexample`, then
   `kit ce convert CE-004 --test TC-031`. Run it, record `kit ce result CE-004 --result
   "FAIL -> fixed -> PASS"`, and include it in `kit report tests`.

Record every item with `kit ce add`:

```text
kit ce add CE-004 --function "dedupe_records()" --req REQ-004 --category duplicate
  --origin black-box|white-box --assumption "keys compare case-insensitively"
  --input "[{'id':'A1'},{'id':'a1'}]" --expected "kept as two records (REQ-004)"
  --would-catch "an implementation that merges after lower()" --rationale "REQ-004: compare IDs as given"
```

Leave out `--expected` when the requirements do not decide it; such an item can only go to
NEEDS_SPEC or be rejected. States: PROPOSED -> ACCEPTED | REJECTED | NEEDS_SPEC;
NEEDS_SPEC -> ACCEPTED (reviewer quote) | REJECTED; ACCEPTED -> CONVERTED.

For a C-grade task also flip one key condition in a scratch copy of the implementation and
check that the counterexample tests fail; report the result only and keep no mutant in the
repository.
