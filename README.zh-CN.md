# xiaohongshu-skills

[English](README.md) | 简体中文

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.png">
  <img src="assets/hero-zh-light.png" alt="先有真实经历，再写笔记，最后看数据。采访里的一句话成了标题，编出来的“省了 3000 块”被删掉，8 篇模拟笔记里有 7 篇超过平时的观看量。">
</picture>

小红书 Agent Skills。先问出你真实的经历，用你的回答写成笔记，再用你自己的数据找出什么有效。

```text
/plugin marketplace add fujiezee/xiaohongshu-skills
/plugin install xiaohongshu-skills@xiaohongshu-skills
```

然后说：“采访我一下，帮我找小红书素材”，或者“帮我写篇小红书：……”

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-zh-dark.png">
  <img src="assets/loop-zh-light.png" alt="讲出你的经历，得到只用你说过的事实写成的笔记，自己发布，再从数据里学习。">
</picture>

想先看效果，可以用模拟数据跑一遍：`python3 examples/demo.py`。

## 有哪些 skill

| Skill | 让它做什么 |
|---|---|
| `xhs-story` | 采访你；素材还不够写一篇时，直接告诉你 |
| `xhs-write` | 写标题、正文、封面文字和话题，并记录预测 |
| `xhs-preflight` | 发布前检查笔记 |
| `xhs-review` | 对比预测和真实数据，更新你的打法 |

笔记用中文写，你可以用中文或英文跟它说话。

## 它不会做的事

不会替你发布、评论或关注，不编造经历，不改写别人的笔记，不隐瞒商业合作，不伪装联系方式，也不帮你逃避 AI 标识。

它不生成图片，只给封面文字和每张图的内容大纲。

## 其他安装方式

Codex：

```bash
codex plugin marketplace add fujiezee/xiaohongshu-skills
codex plugin add xiaohongshu-skills@xiaohongshu-skills
```

其他支持 `SKILL.md` 的智能体，可以全部安装，也可以只装一个：

```bash
npx skills add fujiezee/xiaohongshu-skills
npx skills add fujiezee/xiaohongshu-skills --skill xhs-write
```

需要 Python 3.9 或更高版本，不用装其他依赖。

## 数据

直接粘贴数字，或从创作服务平台导出 Excel 或 CSV。不需要登录，不抓取，也不操作浏览器。

**导出格式还没有验证。** 导入功能只用我们自己做的文件测过，没有用真实的导出文件测过。如果有列没认出来，请改为粘贴数字。

记录保存在 `~/.xhs-skills`（或 `$XHS_SKILLS_HOME`）。你提供的内容，你使用的 AI 智能体也会看到。

## 它知道什么，不知道什么

- “没发现问题”不代表平台也这么认为。
- 只看观看量低，不能说明被限流。没有平台通知时，它会说原因不明。
- 一条打法在有 8、16、24 次结果时才判断，对比的是你自己的中位数。没用的打法仍有约 7% 的概率通过。详见[判断方法](shared/references/method.md)（英文）。
- 平台规则来自媒体转载，并注明日期：[平台规则](shared/references/platform-rules.md)（英文）。
- 还没有在真实账号上用过。测试题和回答见 [evals](evals)。

## 更多 skills

- [x-skills](https://github.com/fujiezee/x-skills)：发 X（Twitter）前先预测，再看真实数据，留下对你账号有效的做法。
- [reddit-skills](https://github.com/fujiezee/reddit-skills)：在 Reddit 发帖前先查版规，并从被删的帖子里学经验。
- [launch-skills](https://github.com/fujiezee/launch-skills)：判断产品适不适合在 Show HN 或 Product Hunt 首发，帮你做准备，再如实看结果。
- [interview-skills](https://github.com/fujiezee/interview-skills)：规划用户访谈，逐字核对原话，按人数统计大家真正做过什么。
- [appstore-skills](https://github.com/fujiezee/appstore-skills)：提交前对照苹果审核指南检查 App，被拒后写出引用准确的回复。
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme)：把项目真实的运行结果做成会动的 README 首图，并让别人搜得到它。

## 开发

```bash
python3 tools/sync.py                    # 修改 shared/ 之后运行
python3 -m unittest discover -s tests
python3 evals/run.py write               # 还有 triggers、preflight、safety；会使用你的 Claude 账号
python3 tools/render_images.py           # 重新画图，需要 Chrome
```

MIT 许可证。
