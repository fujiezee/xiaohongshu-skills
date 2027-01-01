# xiaohongshu-skills

English | [简体中文](README.zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <img src="assets/hero-light.png" alt="Your story first. Your numbers after. An answer from an interview becomes a title, an invented saving is cut, and 7 of 8 synthetic notes beat the usual views.">
</picture>

Agent skills for Xiaohongshu (RedNote). They ask what really happened, write
the note from your answers, and use your own numbers to find what works.

```text
/plugin marketplace add fujiezee/xiaohongshu-skills
/plugin install xiaohongshu-skills@xiaohongshu-skills
```

Then ask: *"Interview me for a RedNote post"*, or *"帮我写篇小红书：..."*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-dark.png">
  <img src="assets/loop-light.png" alt="Tell your story, get a note that uses only the facts you gave, publish it yourself, and learn from the numbers.">
</picture>

Run it yourself on made-up data: `python3 examples/demo.py`.

## Skills

| Skill | Ask it to |
|---|---|
| `xhs-story` | Interview you, and say so when there is no note in it yet |
| `xhs-write` | Write the title, body, cover text, and topics, and record a prediction |
| `xhs-preflight` | Check a note before you publish it |
| `xhs-review` | Compare predictions with your numbers and update your playbook |

Notes are written in Chinese. You can talk to the skills in Chinese or English.

## What it will not do

Publish, comment, or follow for you. Invent an experience. Rewrite someone
else's note. Hide a paid cooperation, disguise contact details, or help avoid
the AI label.

It makes no images. You get cover text and an outline of what each picture shows.

## Other ways to install

Codex:

```bash
codex plugin marketplace add fujiezee/xiaohongshu-skills
codex plugin add xiaohongshu-skills@xiaohongshu-skills
```

Any agent that reads `SKILL.md`, all skills or one:

```bash
npx skills add fujiezee/xiaohongshu-skills
npx skills add fujiezee/xiaohongshu-skills --skill xhs-write
```

The tool needs Python 3.9 or later and no packages.

## Data

Paste your numbers, or export them from the creator platform as Excel or CSV.
There is no login, scraping, or browser automation.

**The export format is unverified.** The import was tested on files we built,
not on a real export. If a column is not recognised, paste the numbers instead.

Your records stay in `~/.xhs-skills` (or `$XHS_SKILLS_HOME`). The text you share
is also seen by the AI agent you use.

## What it knows, and what it does not

- "No problem found" does not mean the platform agrees.
- Low views alone do not show that a note was limited. Without a notice from the
  platform, the skills say the cause is unknown.
- A rule is judged at 8, 16, and 24 results against your own median. A useless
  rule still passes about 7% of the time. Details: [method](shared/references/method.md).
- Platform rules come from press reprints, with dates: [platform rules](shared/references/platform-rules.md).
- It has not been used on a real account yet. Test cases and answers: [evals](evals).

## More skills

- [x-skills](https://github.com/fujiezee/x-skills): predict each X (Twitter)
  post, check the real numbers, and keep what works for your account.
- [reddit-skills](https://github.com/fujiezee/reddit-skills): check a
  community's rules before you post on Reddit, and learn from what gets removed.
- [launch-skills](https://github.com/fujiezee/launch-skills): decide whether a
  product is ready for Show HN or Product Hunt, prepare, and read the result.
- [interview-skills](https://github.com/fujiezee/interview-skills): plan customer
  interviews, keep quotes checked word for word, and count what people did.
- [appstore-skills](https://github.com/fujiezee/appstore-skills): check an app
  against Apple's review guidelines, and answer a rejection with checked quotes.
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme): turn
  a real run of your project into an animated README image, and help people find it.

## Development

```bash
python3 tools/sync.py                    # after editing shared/
python3 -m unittest discover -s tests
python3 evals/run.py write               # also: triggers, preflight, safety; uses your Claude account
python3 tools/render_images.py           # redraw the images, needs Chrome
```

MIT license.
