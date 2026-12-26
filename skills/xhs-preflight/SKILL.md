---
name: xhs-preflight
description: "Check a finished Xiaohongshu (RedNote) note before publishing: claims the user cannot back up, exaggeration, contact details or off-platform links, undisclosed paid interests, and whether to set the AI label. Use for \"check my RedNote post before I publish\", \"is this Xiaohongshu note okay\", \"小红书发布前检查\", \"这篇小红书会不会违规\", \"小红书要不要标AI\", \"帮我看看这篇笔记有没有问题\". Not for writing (xhs-write), for notes that already underperformed (xhs-review), or for other platforms."
---

# XHS Preflight

Read `references/ground-rules.md` and `references/platform-rules.md`.

1. **Get the note** and what you need to judge it: did this happen to them, is
   anyone paying or giving them something, is it their product, and did AI write
   text or make images? Use what they already said. Ask only for what changes
   the result, and still check everything else.
2. **Read for meaning.** Judge what a sentence claims, not which words it uses.
   "最近" and "第一次" are not superlatives. An honest opinion is not a problem.

   | Code | Problem |
   |---|---|
   | `unsupported` | A fact or result the user did not have, or said is not true |
   | `exaggeration` | A guarantee, a cure, a superlative stated as fact, or one case sold as a rule |
   | `contact` | Phone numbers, account names, links, or hints that move readers off the platform, disguised or not |
   | `interest` | The note is paid, gifted, or about their own product, and does not say so |
   | `label` | AI wrote or changed the text in substance, or made an image, and no label is planned |

3. **Run the tool last:** `xhsloop.py draft-check <file> [--story S1]`. If there
   is a story, put each factual sentence's source on its own line and run
   `quote-check S1 <file>` in the same step. Your next message after the tool
   returns is the complete answer below, not a status update.
4. **Answer** in the user's language:
   - first line: how many problems, or "没发现问题"
   - each problem: the exact words quoted, why, and a replacement that keeps the
     meaning
   - what you could not check

Do not add problems to look thorough. Taste is not a problem; mention at most
one writing suggestion, separately. "No problem found" is not a promise that
the platform agrees, and says nothing about reach.
