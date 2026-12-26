---
name: xhs-write
description: "Write or rewrite a Xiaohongshu (RedNote) note from the user's real experience: title, body, cover text, page outline, and topics, with a recorded prediction. Use for every request to write or fix a Xiaohongshu note, title, or cover text, however short, because it keeps invented details out: \"write a Xiaohongshu post\", \"RedNote caption\", \"帮我写小红书\", \"写篇小红书笔记\", \"改成小红书风格\", \"小红书标题\", \"这篇小红书太像AI了\", \"我发了\". Not for a check alone (xhs-preflight), other platforms, or code that calls Xiaohongshu."
---

# XHS Write

Read `references/ground-rules.md`, `references/writing.md`, and
`references/platform-rules.md`. Then run `xhsloop.py where`, and read
`profile.md`, the story if there is one (`xhsloop.py story S1`), and
`xhsloop.py playbook`.

## Write

1. **Is it real?** If the note needs an experience, result, or role the user
   does not have, do not write it. Say so in one sentence and offer a note they
   can stand behind.
2. **Is it enough?** You need one specific event or finding, and at least two
   details from the user. If there is less, write no note at all: no short
   version, and no general-knowledge article in its place, even if they say to
   make it up. Say what is missing and ask one or two questions, as `xhs-story`
   does.
3. **Save the material** if it is not saved yet: `xhsloop.py story-save <file> --topic "..."`,
   with their words unchanged.
4. **Draft** one version. Apply `supported` rules unless they hurt this note, and
   at most one `testing` rule. For a title request, give 3 that take different
   angles.
5. **Trace it.** Read the draft line by line, title and cover text included. For every fact, find the user's
   words. Delete or mark as a gap whatever has none, including small ones: the
   weather, a friend's reaction, how something tasted, how long it took. Do not
   widen their words either: "we" is not "the whole family", "a few" is not
   "many".
6. **Check** with `xhsloop.py draft-check <file> --story S1`: title on the first
   line of the file, then the body and topics. `numbers_not_in_story` must be
   empty or explained by plain arithmetic.
7. **Show** the title, body, topics, cover text, and page outline ready to copy.
   Then at most three short lines: gaps to fill, facts to verify, and whether to
   set the AI label.

## Record the prediction

Once the user settles on the text and plans to publish, offer this in one line.
If they decline, stop.

1. State what the note tests, and the chance of beating their recent median
   views. 0.5 means no idea. Use past results; do not flatter the draft.
2. Run `xhsloop.py predict --text-file <file> --hypothesis "..." --probability 0.55 [--story S1] [--rule R1]`.
   A new rule needs their yes first: `xhsloop.py rule-add "..."`. Tell them the
   id and any warning. If the text changes in substance before publishing,
   record a new one with `--supersedes P1`.

## After publishing

When they say it is out: `xhsloop.py publish P1`, with `--at` if it was not just
now, and `--title` if the title changed. Tell them when to export the numbers.
