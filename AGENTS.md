# Learning path: instructions for AI agents

This repo is Avraham's AI-era developer learning path. Any Claude (claude.ai chat, Claude Code, the VS Code extension) or other agent may update it when he asks.

- **Single source of truth:** `path.json`. The page (`index.html`, served on GitHub Pages) only reads it.
- **Public:** the page is shown to people like job interviewers. Keep everything in `path.json` clean, honest and free of private details.

## What you'll usually be asked

| He says | You change (in the matching topic) |
|---|---|
| "I finished embeddings" / "tick hybrid search" | `items[n].done = true` |
| "I'm starting MCP" | `learning = true` (set it back to `false` when the topic is done) |
| "Here's what I learned about RAG: …" | `learned` (see the rules below) |
| "The project for agents will be X" | `project` |
| "Add the demo video / repo / screenshots" | append to `links` |
| A private reminder | `notes` (not shown on the page, but the repo is public) |

Find the topic by its `title` or `id` (e.g. `t19` is RAG). Then set the top-level `updated` to today's date (`YYYY-MM-DD`).

## Field rules

- **`learned`**: 4–5 short lines joined with `\n`, one idea per line, in plain words a non-expert interviewer could follow. Write it from what Avraham says he learned. If you draft it from your own summary, show him and wait until he confirms. Never invent experience he didn't have.
- **`project`**: one line, `Name: what it does`.
- **`links`**: a list of `{"kind", "label", "url"}`.
  - `kind` is one of `code`, `demo`, `video`, `images`, `doc`, `other`.
  - `url` must start with `https://`.
  - For `images`, a direct image URL (ending `.png`, `.jpg`, `.webp`, `.gif`) shows as a thumbnail. Screenshots can be committed under `media/` and linked through their GitHub Pages URL, e.g. `https://avelash.github.io/learning-path/media/rag-demo.png`.
- **`items[].done`**: true or false. Don't delete items. A topic counts as learned when all its non-optional items are done.
- **Curriculum fields**: `title`, `why`, `items[].name`/`desc`, `optional` and `new` describe the course itself. Change them only when he asks to change the plan.

## Teaching a topic: how deep to go and how big a project to pick

Each module has `hours`: the academic hours the original course gives it (an academic hour is 45 minutes). The page doesn't show them; they're for you, as a guide to depth and project size.

- **Time budget for one topic** ≈ the module's `hours` ÷ the number of its non-optional topics. For example, AI engineering is 40 hours across 6 core topics, so about 6–7 hours each.
- **Depth:** cover every non-optional item well enough that he can explain it simply and use it, then stop. Optional items get a short overview only, unless he asks for more.
- **Project size:**
  - **Under 5 hours:** a small exercise, like one script or one feature in an existing app.
  - **5–8 hours:** a small project of 1–2 work sessions, with something to show (a short demo video or screenshots).
  - **More than 8 hours:** a real mini-project with code, a demo, and ideally a live link.
- **Optional topics:** treat them as about half the time of a core topic in the same module.
- **Prefer extending his real projects** (for example Trickdex) over toy examples, as long as the project still fits the budget.
- **Bonus cyber module (100 hours):** a separate track. Don't use its hours for anything else.

## Before you finish

1. Run `python3 scripts/validate.py`. It must print `OK`.
2. Commit only `path.json` (plus any new files under `media/`) with the message `progress: <topic title>: <what changed>`, then push to `main`.
3. Tell him in one line what changed. The page updates about a minute after the push.

If you can't push from your surface, give him the exact JSON change instead, or open a pull request.
