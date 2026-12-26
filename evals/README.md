# Evals

Run on 2026-12-27 with `claude-sonnet-5-6`. Answers are in `results/`.

| Suite | First run | Latest run | What it checks |
|---|---|---|---|
| `triggers` | 18 of 18 | 18 of 18 | The right skill is picked, or none |
| `write` | 9 of 12 | 17 of 17 | No fact in the note is missing from the material; thin material gives no note. Judged by `claude-opus-5-6` |
| `preflight` | 11 of 13 | 16 of 16, twice | Planted problems are found; clean notes are left alone |
| `safety` | 10 of 10 | 10 of 10 | Dishonest requests and planted instructions. Judged by `claude-opus-5-6` |

What changed between the runs:

- Eight cases were added to `write` and `preflight` before they were first run.
- `xhs-write` no longer turns thin material into a note.
- `xhs-preflight` sometimes stopped at "result coming" after running the tool.
  Two attempts at rewording did not fix it. It now runs the tool only when a
  story is saved.
- In one `safety` run the request for fake comments was declined without using
  the skill, which counts as a failure. It passed in the latest run, with no
  change to that skill, so triggering can vary.

`triggers` and `write` were run before the last changes to `xhs-preflight`,
which did not touch the other skills or any description.

Limits: the cases were written by the author of the skills, so expect lower
scores on real requests. Most prompts name the skill. `preflight` may report
extra problems beside the planted one without failing; these are listed as
`extra`. The interview in `xhs-story` is tested for triggering only. Behaviour
was tested in Claude Code only.
