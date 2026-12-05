---
name: ai-writing-sucks
description: >-
  Audit, rewrite, or draft emails, LinkedIn posts, YouTube scripts, blog articles,
  chat messages, and general prose so they sound genuinely human instead of AI-generated.
  Use when the user asks to humanize text, remove AI slop or ChatGPT tells, fix robotic
  rhythm, write natural copy without AI clichés, or calibrate the skill to their personal
  communication style.
---

# AI Writing Sucks

Strip predictable LLM vocabulary, rigid symmetry, chatbot politeness, and metronomic cadence from drafts—or avoid them from the first word—while matching the user's own voice.

## Modes

- **Mode 1 — Audit & Rewrite:** User provides a draft to humanize, polish, or check for AI tells.
- **Mode 2 — Draft from Scratch:** User asks for an email, LinkedIn post, YouTube script, blog post, or message that does not sound like AI.
- **Mode 3 — Calibrate Your Voice (Optional):** User wants the skill to learn and match their personal communication style.

For the full taxonomy of banned words, sentence patterns, platform habits, and before/after conversational examples, read [patterns-guide.md](./references/patterns-guide.md). For why AI prose feels fake and the limits of AI detectors, read [fake-feel-notes.md](./references/fake-feel-notes.md). If `./references/my-voice-profile.md` exists, read and match it whenever writing or rewriting as the user.

---

## Mode 1: The 5-Pass Anti-AI Rewrite

Run these five passes in order when editing a draft:

1. **Strip Tier 1 & Tier 2 AI Vocabulary**
   - Cut or replace *delve, underscore, showcase, tapestry, realm, testament, beacon, interplay, intricacies, landscape, myriad, plethora, cornerstone, paradigm shift, pivotal, meticulous, multifaceted, nuanced, commendable, paramount, burgeoning, quintessential, groundbreaking*.
   - Replace corporate/SEO fluff (*leverage, utilize, facilitate, foster, enhance, bolster, streamline, spearhead, supercharge, unleash, seamless, robust, holistic, cutting-edge, game-changer*) with plain verbs (*use, help, build, speed up, cut, lead*).
   - Drop sentence-initial transition crutches (*Additionally, Furthermore, Moreover, Consequently, Nevertheless, Notably, Indeed, Thus*) unless a real logical pivot requires one.

2. **Break Structural & Punctuation Tells**
   - **Contrastive negation:** Rewrite *"Not just X, but Y"* / *"It's not about X; it's about Y"* into a direct claim.
   - **Compulsive triplets:** Break 3-item adjective/noun lists (*"clear, concise, and compelling"*) and 3-beat staccato (*"Start now. Stay sharp. Win big."*) into 1–2 concrete specifics or uneven lists.
   - **Trailing `-ing` clauses:** Cut tacked-on participial summaries (*"...marking a pivotal moment for..."*).
   - **Em-dash & bolding bloat:** Keep em dashes rare (or zero if the user's voice profile avoids them); remove bolded inline-header bullets (`**Benefit:** ...`) in prose.

3. **Cut Weak Introductions & Conclusions**
   - **Intros:** Delete throat-clearing (*"In today's fast-paced world..."*, *"Have you ever wondered..."*, *"In the ever-evolving landscape of..."*). Start with the actual point, tension, or a concrete detail.
   - **Outros:** Delete *"In conclusion"*, *"Ultimately"*, *"Only time will tell"*, and neat summary-recap paragraphs. End on the last real thought, a specific next step, or a sharp question.

4. **Fix Sentence Rhythm (Burstiness)**
   - Break up uniform 14–22 word sentences. Mix short punches (<8 words) with longer, flowing thoughts.
   - Use natural contractions (*don't, it's, we're*), occasional fragments where they fit, concessives (*though, although*), and conversational markers (*well, honestly, anyway*).
   - Do not fear repeating a plain noun (*"the parser"*) if repeating it is clearer than forcing an awkward synonym.

5. **Restore Specificity & Voice**
   - Replace vague authority (*"Experts agree..."*) and abstract metaphors (*"rich tapestry"*) with real numbers, named examples, mixed feelings, or an actual opinion.
   - Match the user's `./references/my-voice-profile.md` if present.

---

## Mode 2: Platform Guardrails (Drafting Clean)

- **Emails:** Skip *"I hope this email finds you well"*, *"Just circling back"*, and *"Please do not hesitate to reach out"*. Lead with why you're writing, stay under ~90 words when possible, and end with one clear ask.
- **LinkedIn:** No single-sentence bro-etry stacks, no *"Unpopular opinion:"* + 3-beat cliché, no humblebrag *"I'm humbled to announce..."*. Share one specific observation or lesson in plain language.
- **YouTube Scripts:** Write for the ear, not the eye. Cut *"Welcome back to the channel"* and *"Without further ado, let's dive right in"*. Open with immediate stakes/curiosity and use spoken transitions.
- **Blog Articles:** Skip macro-sweeps and *Top X* filler. Take a clear point of view, include concrete examples or trade-offs, and stop when the point is made.
- **Chat / Slack / DMs:** Strip chatbot sycophancy (*"Great question!"*, *"I'd be happy to help!"*). Answer directly like a teammate.

---

## Mode 3: Calibrate Your Own Communication Style

If `./references/my-voice-profile.md` does not exist yet—or the user asks to add/update their style—guide them through whichever option fits best (no Wispr Flow required):

1. **From Writing Samples in Chat (Fastest):** Ask the user to paste 3–5 real messages, emails, posts, or scripts they wrote. Measure their sentence-length range, contraction rate, punctuation habits (em dashes, `!`, `?`), common openers/closers, and tone, then save the result to `./references/my-voice-profile.md` using [voice-profile-template.md](./references/voice-profile-template.md).
2. **From Local Files or Folders (`calibrate_voice.py`):** If the user has exported emails, notes, Slack/WhatsApp logs, or blog drafts as `.txt`/`.md` files:
   ```bash
   python scripts/calibrate_voice.py --dir path/to/samples --out references/my-voice-profile.md
   ```
3. **5-Question Voice Interview (No Samples Needed):** If the user has no samples handy, ask 5 quick questions (languages, formality, em-dash/contraction preference, typical openers/closers, and words/habits they hate) and write `./references/my-voice-profile.md` from their answers.
4. **From Local Wispr Flow History (Optional):** If the user uses Wispr Flow locally:
   ```bash
   python scripts/extract_wispr_voice.py --out references/my-voice-profile.md
   ```
5. **Manual Template:** Point the user to [voice-profile-template.md](./references/voice-profile-template.md) to fill in their preferences directly.

---

## Optional Automated Check

Before and after rewriting, you can run the included zero-dependency linter on any text file:

```bash
python scripts/lint_ai_tells.py path/to/draft.md
```

Use it as a signal check—never strip a valid word or em dash mechanically if it genuinely fits the writer's voice.
