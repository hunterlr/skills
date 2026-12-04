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