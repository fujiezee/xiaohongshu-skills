---
name: xhs-review
description: "Review how the user's Xiaohongshu (RedNote) notes performed: import numbers from the creator platform, compare them with recorded predictions, explain low reach honestly, and propose playbook changes. Use for \"how did my RedNote posts do\", \"review my Xiaohongshu data\", \"am I shadowbanned on Xiaohongshu\", \"复盘我的小红书\", \"小红书数据怎么样\", \"小红书没流量\", \"是不是被限流了\". Not for writing (xhs-write), checking a note before publishing (xhs-preflight), or other platforms' data."
---

# XHS Review

Read `references/ground-rules.md` and `references/method.md`.

1. **Get numbers.** Ask for the export from the creator platform (Excel or CSV),
   or write pasted numbers to JSON:
   `[{"title": "...", "posted_at": "2026-05-10 12:30", "views": 1200, "saves": 40}]`.
   Then `xhsloop.py import <file> --as-of <when it was exported>`. Ask when that
   was if it is unclear; it decides which notes can be compared. The export
   format has not been checked against a real file yet: tell the user which
   metrics were read, and report skipped rows.
2. **Run** `xhsloop.py review`, and `xhsloop.py baseline --metric <metric>` when
   the question is about something other than views.
3. **Report**, shortest useful version first:
   - each prediction: expected, result, and the median it was compared with
   - accuracy: `brier` is better when lower, and 0.25 is what guessing 50% every
     time scores. Say plainly when the predictions are no better than that
   - `due`: an export is needed now. `missed`: the window passed
4. **Low reach.** Call it a limit only when the user has a notice or status from
   the platform, and quote it. Otherwise the cause is unknown: say that low
   numbers alone cannot show a limit, compare with their usual range, and tell
   them to look for a notice or the note's status in the app. Offer other causes
   as guesses.
5. **Read numbers with care.** Low cover click rate points at the cover or title;
   high clicks with short watch time points at the body. These are hints. Say
   "notes with this did better", never "this caused".
6. **Playbook.** Only the tool decides what the evidence supports. For a rule
   with a `proposal`, show results, hits, and the comparison rate, then ask. On a
   yes: `xhsloop.py rule-set R1 supported --approved`. Without a proposal, say
   how many results it has and when it is checked next (`next_check_at`).
7. **Next.** Suggest one thing to test, as a rule that could turn out wrong. Add
   it with `xhsloop.py rule-add` if the user agrees.

No predictions yet? Describe the top and bottom few notes and turn one pattern
into the first rule to test. Patterns found by looking back are ideas, not
evidence.
