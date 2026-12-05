# AI Writing Sucks

An agent skill for **Antigravity**, **Claude Code**, **Claude Desktop**, and **Codex** that strips AI slop, ChatGPT tells, and robotic cadence—while adapting to **your own communication style**.

## What's Inside

- `SKILL.md` — 5-pass anti-AI rewrite workflow, platform guardrails (Email, LinkedIn, YouTube, Blog, Chat/Slack), and voice calibration.
- `references/patterns-guide.md` — Comprehensive 9-section taxonomy (Tier 1/2/3 AI words, sentence patterns, email & YouTube habits, weak intros/outros, human alternatives, natural rhythm, and Before/After conversational examples).
- `references/fake-feel-notes.md` — Research notes on why AI writing feels fake and the limits of AI detectors.
- `references/voice-profile-template.md` — Fill-in template for adding your own communication style.
- `scripts/lint_ai_tells.py` — Zero-dependency Python linter for Tier-1/2 words, stock phrases, em dashes, and sentence burstiness.
- `scripts/calibrate_voice.py` — Generates your personal voice profile from any `.txt`/`.md` files, folder of notes/emails/drafts, or pasted stdin (no Wispr Flow required).
- `scripts/extract_wispr_voice.py` — Optional local, read-only Wispr Flow (`flow.sqlite`) analyzer for Wispr Flow users.

## Install

### Antigravity / Codex
Copy this folder to:
- **Global:** `~/.agents/skills/ai-writing-sucks/`
- **Project:** `<your-repo>/.agents/skills/ai-writing-sucks/`

### Claude Code
Copy this folder to:
- **Global:** `~/.claude/skills/ai-writing-sucks/`

### Claude Desktop
Upload `ai-writing-sucks-public.zip` under **Settings / Customize → Capabilities → Skills**.

## Add Your Own Communication Style

Once installed, any user can personalize the skill (with or without Wispr Flow):

1. **Paste 3–5 writing samples** in chat and ask:
   > *"Calibrate ai-writing-sucks to my communication style using these samples."*
2. **Run `calibrate_voice.py` on any folder of `.txt`/`.md` files** (emails, notes, drafts, scripts):
   ```bash
   python scripts/calibrate_voice.py --dir path/to/your-writing --out references/my-voice-profile.md
   ```
3. **Answer 5 quick questions** in chat if you don't have samples handy (*"Run the 5-question voice interview in ai-writing-sucks"*).
4. **Use Wispr Flow (optional):**
   ```bash
   python scripts/extract_wispr_voice.py --out references/my-voice-profile.md
   ```
5. **Edit manually:** Copy `references/voice-profile-template.md` to `references/my-voice-profile.md` and fill in your preferences.
