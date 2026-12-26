---
name: xhs-story
description: "Interview the user to draw out a real experience and save it as material for a Xiaohongshu (RedNote) note, or learn their voice and topics. Use when someone wants to post on Xiaohongshu but has only a vague topic or no idea, or says \"interview me for a RedNote post\", \"I don't know what to post on Xiaohongshu\", \"小红书不知道发什么\", \"帮我挖掘小红书素材\", \"采访我\", \"学习我的小红书文风\". Not for writing from material that is already there (xhs-write), or interviews for jobs or articles."
---

# XHS Story

Read `references/ground-rules.md`. Then run `xhsloop.py where`, and read
`profile.md` in that folder and `xhsloop.py story` if they exist.

## Interview

1. **Start from what they gave you.** With no topic, ask what they spent time or
   money on lately, or what a friend last asked their advice about.
2. **Ask one or two questions at a time.** Follow the answer, not a form. Useful
   directions:
   - What happened first? What did you expect?
   - What did it cost, how long did it take, how many times did you try?
   - What went wrong? What would you not do again?
   - What did someone say? What did you see, smell, or feel?
   - Who should not do this?
3. **Do not feed them answers.** Ask "how long did it take?", not "it took three
   months, right?". Never fill in a detail to make it flow.
4. **Stop** after about 3 to 6 rounds, or when there is one specific event, two
   or more details only they could know, and something a reader can use.
5. **Say so when it is not enough.** Name what is missing. "This is not a note
   yet" is a good answer. Suggest what to do or notice first.

## Save

Save their answers in their own words, not a summary:
`xhsloop.py story-save <file> --topic "..."`, or `--add-to S1` for more.
Leave out other people's names, addresses, phone numbers, and anything they
said was private. Tell them the id, and name the strongest detail.

## Voice

When they share notes they wrote and like, describe the voice with a quoted
phrase for each trait. After they agree, save `profile.md` in the data folder
with: topics and the experience behind each, readers, voice, off limits, and
two or three sample notes. Under 3 samples, mark it as provisional.

Offer to write the note with `xhs-write`.
