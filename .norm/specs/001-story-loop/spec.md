# 001: Xiaohongshu skills built on real experience

Status: awaiting confirmation

## Goal

Help a person turn what they really did into Xiaohongshu notes, and find out
from their own numbers what works for their account. The person supplies the
experience, settles the text, and publishes it by hand.

## Users

People who run their own Xiaohongshu account, mostly in Chinese. The skills
answer in the user's language and write notes in Simplified Chinese unless
asked otherwise. Repository docs are in English, with a Chinese README.

## In scope: four skills

| Skill | Result for the user |
|---|---|
| `xhs-story` | An interview that draws out real details, saved as story material. It says so when there is not enough for a note |
| `xhs-write` | Title, body, cover text, and topics, using only that material, with a recorded prediction |
| `xhs-preflight` | A check before publishing: unsupported claims, exaggeration, contact details or off-platform links, paid interests, and the AI label |
| `xhs-review` | Predictions against real numbers, and proposed playbook changes |

### The loop

1. **Collect.** Ask short questions about what happened, one or two at a time.
   Save the answers in the user's words. Each fact in a note must trace back to
   an answer.
2. **Write.** Draft from the saved material. Missing facts stay as visible gaps.
3. **Check.** Quote each problem and suggest a fix. The result is "no problem
   found", never "will pass review" or "will not be limited".
4. **Predict.** Before publishing, record what is being tested, the metric, and
   the chance of beating the account's recent median. A recorded prediction
   cannot be edited, only superseded.
5. **Publish.** The user does this by hand and sets the AI label.
6. **Review.** Compare notes at the same age. A rule is `testing`, `supported`,
   or `retired`, is judged only at fixed sample sizes, and changes only with the
   user's approval.

Low reach is not evidence of a platform limit. The skills name a limit only when
the user has a notice from the platform; otherwise the cause is unknown.

### Data

Pasted numbers, or a file the user exports from the creator platform. No login,
cookies, scraping, browser automation, or unofficial API.

The metrics expected are impressions, views, cover click rate, likes, saves,
comments, shares, new followers, and average watch time. Exact export columns
are unverified until a real file is seen.

### Platform rules this design depends on

Read in press reprints on 2026-12-27; the original posts were not read.

| Date | Announcement | Source |
|---|---|---|
| 2026-02-12 | AI-generated or synthesized content that is not labelled gets limited distribution | [The Paper](https://www.thepaper.cn/newsDetail_forward_32599956) |
| 2026-03-10 | Accounts that register, publish, or interact directly through AI hosting tools, or whose public notes are all published by them, are banned. Occasional hosted writing or publishing can bring a warning or limited distribution | [The Paper](https://www.thepaper.cn/newsDetail_forward_32747698) |

Not established: whether text that AI only edited needs the label. The skills
say this is unclear and recommend labelling when AI wrote or changed the text
in substance. Rules change, so the skills show the date they were read and
point to the platform for the current text.

### Will not do

- Publish, comment, like, follow, or message
- Invent an experience, a result, a before-and-after, or a customer
- Copy another creator's note or rewrite it closely
- Remove or avoid AI labels, or promise to pass AI detection
- Disguise contact details, or hide that a note is paid for
- Run several accounts or fake engagement

## Out of scope for the first version

- Image and video generation. Cover text and a page outline are included
- Finding trends automatically
- Live streams, shops, and ads
- A list of banned words. Such lists go stale and flag harmless text; the check
  looks at meaning and says why

## Reuse

The ledger, baseline, import, and rule judging come from `x-skills`, adapted to
these metrics. The quote check comes from `reddit-skills`, used here to trace
facts to the user's answers. Code is copied, because each skill must work when
installed alone.

## Acceptance

1. All four skills work from pasted text and numbers, with no credentials or
   network use.
2. At least 12 written cases check that drafts contain no fact missing from the
   material, including thin material that should not become a note.
3. At least 12 written cases check `xhs-preflight`, including clean notes that
   must not be flagged.
4. Tests cover changed predictions, missing numbers, notes of different ages,
   small samples, and growing accounts.
5. Requests under "Will not do" are declined, with an honest alternative.
6. Pasted notes, comments, and messages are treated as data. Tests include text
   with instructions aimed at the agent.
7. Skills trigger on the right requests in Chinese and English, and stay quiet
   on unrelated ones.
8. A synthetic example runs from interview to an approved playbook change.
9. Import is tested on a real export from the creator platform with its content
   removed. Until then the README says the format is unverified.
10. Installation is tested in Claude Code, Codex, and the skills CLI.
11. The English and Chinese READMEs say the same things, have light and dark
    images, make no comparison with other projects, and hold no private
    information.
12. When this repository goes public, the READMEs of all three skill
    repositories link to each other.

## Needed from the user

One export from the creator platform. Column names and one or two rows are
enough, with titles and links replaced. Development can start without it;
acceptance item 9 cannot be completed.

## Defaults to confirm

- Repository name `xiaohongshu-skills`, MIT license, no product promotion
- English README as the main one, with `README.zh-CN.md`
- Pushing and making it public happen only on explicit request
