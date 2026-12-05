# Agent skills

A small collection of skills used with Codex-style coding agents — a `SKILL.md` entry point plus
whatever scripts and reference notes the task needs.

| Skill | What it does |
|---|---|
| [`imagegen-agnes`](imagegen-agnes/SKILL.md) | Thin client for the Agnes image API: build a prompt, request an image, save the returned base64 to disk |
| [`playwright-cli`](playwright-cli/SKILL.md) | Reference notes for driving the `@playwright/cli` package: sessions, storage state, request mocking, tracing, video |

## imagegen-agnes

Wraps one HTTP endpoint (`/v1/images/generations`) and exists to keep image generation out of the
agent's context budget — the skill passes a prompt and a target filename, the script does the
request and writes the file.

```bash
export AGNES_API_KEY=...        # set AGNES_API_KEY=... on Windows
python imagegen-agnes/scripts/generate.py "a low-poly isometric coffee shop" --size 1024x1024 --out shop.png
```

The key is read from the environment. Nothing is written into the script.

## playwright-cli

Notes collected while using `@playwright/cli` for browser automation: how sessions persist, how to
save and reuse storage state, how to mock requests, and how to record a trace when a run fails.
The reference files sit next to `SKILL.md` and are loaded on demand.

```bash
npm install -g @playwright/cli@latest
```

## Layout

```
imagegen-agnes/
  SKILL.md              when to use it, arguments, failure modes
  scripts/generate.py   the API call
playwright-cli/
  SKILL.md              entry point and when to read which reference
  references/*.md       one file per topic, loaded only when needed
```

The reference files are deliberately separate from `SKILL.md`: an agent that only needs to click a
button should not pay for the tracing documentation.

---

## 中文

一套配合 Codex 类编码智能体使用的技能集：每个技能一个 `SKILL.md` 入口，外加脚本和参考资料。

| 技能 | 作用 |
|---|---|
| `imagegen-agnes` | Agnes 生图接口的薄封装：拼提示词、发请求、把返回的 base64 落盘 |
| `playwright-cli` | `@playwright/cli` 的使用笔记：会话、storage state、请求 mock、trace、录屏 |

**imagegen-agnes** 只包一个接口（`/v1/images/generations`），存在的意义是把生图从智能体的
上下文预算里拿出来——技能只传提示词和目标文件名，脚本负责请求和写文件。

```bash
export AGNES_API_KEY=...        # Windows 用 set AGNES_API_KEY=...
python imagegen-agnes/scripts/generate.py "a low-poly isometric coffee shop" --size 1024x1024 --out shop.png
```

**Key 只从环境变量读，仓库里没有，也不该有。** 如果这段代码曾经推送过带明文 key 的版本，
要到服务商后台吊销重发——改代码不等于吊销。

**playwright-cli** 是把 `@playwright/cli` 用起来的经验整理：会话怎么保持、storage state 怎么
存取复用、请求怎么 mock、跑挂了怎么抓 trace。参考文件放在 `SKILL.md` 旁边按需加载，避免只点个
按钮的智能体也要为 trace 文档付费。
