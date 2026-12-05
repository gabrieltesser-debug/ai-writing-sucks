# What Makes AI-Generated Writing Feel Fake — Notes & Sources

### Tone & Voice
* **No consistent character:** AI writing lacks personal mannerisms or a steady authorial voice; it shifts tone from one post to the next and "speaks at the reader, rather than to them" [1].
* **Inflated, generic tone ("regression to the mean"):** Language models favor common, predictable descriptions over rare, specific facts, making subjects sound "less specific and more exaggerated" [2].
* **Unwillingness to commit:** AI over-hedges with qualifiers like *always*, *may*, *some*, and *can* instead of making direct claims [3].
* **Chatbot leftovers:** Unedited AI text often retains assistant artifacts such as chat greetings, Markdown formatting, AI edit summaries, and hedging disclaimers about sources [4, 5].

### Structure & Rhythm
* **Uniform, overly long sentences:** AI tends to produce sentences of roughly the same length (sometimes averaging around 27 words), whereas human writers mix short, punchy sentences with longer ones [6].
* **Rigid, list-heavy organization:** AI falls back on repetitive structural templates and overuses bulleted or numbered lists in ways that still feel unnatural even if the list formatting is removed [7, 8].
* **Constant parallelism:** It frequently repeats contrastive templates such as *"It's not about X, it's about Y"* [9].
* **Trailing `-ing` clauses & predicate padding:** Closing participial phrases that add no new facts (e.g., *"...marking a pivotal moment for the town"*) and inflated verbs like *"serves as"* or *"boasts"* in place of *"is"* or *"has"* are common structural tells [5, 10].
* **Punctuation & title tells:** Heavy use of em dashes (`—`) in long-form output and frequent colons in article titles are recurring patterns [3, 9].
* **High predictability:** AI prose exhibits unusually consistent grammar and selects words from near the top of a model's predicted distribution (lower perplexity), whereas human writing draws from a wider, less predictable range of words [11].

### Vocabulary & Clichés
* **Overused "AI vocabulary":** Words such as *delves*, *underscores*, *showcasing*, *intricate*, and *tapestry* appear disproportionately [12, 13]; in one 2025 study, GPT-4o and GPT-4o Mini used *camaraderie* and *tapestry* at over 100 times the human rate [14]. However, individual words are weak signals on their own, and overused word lists shift across model eras [13, 15].
* **Stock AI phrases & transitions:** Overused openers and connectors include *"Dive into"*, *"It's important to note/remember"*, *"Certainly, here is..."*, *"Navigating the landscape/complexities of"*, *"Delving into the intricacies of"*, and *"Based on the information provided"* [7].
* **Blogging clichés:** Because models are trained on common web patterns, they rely heavily on phrases like *"Everyone wants to ____"*, *"It goes without saying"*, *"If you have ever wondered"*, *"Without further ado…"*, *"Have you ever wondered why ____?"*, *"However, for most people, this isn't realistic"*, *"Ah, yes, ___"*, *"You have the power to change _____"*, and *"Now, this might make you wonder"* [16].

### Lack of Specificity
* **Generic fluff:** Because predictive text draws from massive datasets dominated by SEO fluff, it tends to generate vague, surface-level advice [17].
* **Shallow depth & few stats:** LLMs often avoid sharing many specific statistics because they frequently get them wrong [8].
* **Vague attribution:** Claims are routinely credited to unnamed authorities (e.g., *"Experts agree..."* or vague *"associated with"* statements) instead of naming specific sources [2, 4, 5].
* **Fabricated or mismatched citations:** AI drafts often include citations that do not support the attached claim, dead links, non-resolving DOIs, or invalid ISBN checksums [18].

### Detection Limits
* **Tells are indicators, not proof:** Human writers use all of these words, patterns, and em dashes too, so writing style alone cannot prove AI authorship [12, 15]. While frequent AI users detect AI nonfiction accurately, readers who rarely use AI spot it at about the rate of random chance and often misclassify neutral tones as AI [2, 19].
* **Unreliable detection tools:** A 2023 study of 14 detectors (including Turnitin and GPTZero) found that all scored below 80% accuracy and only 5 scored above 70% [20]. OpenAI withdrew its own text classifier in July 2023 due to low accuracy [21].
* **False-positive bias:** Detectors disproportionately flag non-native English writers—one 2023 study of seven detectors found a 61.3% average false positive rate on non-native English essays (flagging over half of 91 TOEFL essays due to lower perplexity/simpler phrasing) while scoring US eighth-graders almost perfectly [14, 19, 22]. Studies also report higher false-positive rates for neurodivergent writers and for Black (20%) and Latino (10%) students compared to White students (7%) [23, 24].
* **Easy evasion:** Light human editing, paraphrasing, or adversarial tools (such as Undetectable.ai, which dropped Originality.AI's GPT-4 detection accuracy from 91.3% to 27.8%) sharply reduce detector accuracy [21, 25]. Digital text watermarking offers a more reliable signal, though it still faces challenges with adversarial edits and cross-model compatibility [24].
* **Better verification:** Treating style tells as a prompt to check drafts, version history, and a writer's ability to explain their editorial choices is far more reliable than relying on detector scores alone [15, 26].

---

📋 I can turn these notes into a quick editing checklist you can run against drafts before publishing, if that would be useful.

---

### Saved Source Links

| Source | Type | In NotebookLM | Link |
| :--- | :--- | :--- | :--- |
| **Artificial intelligence content detection** | Wikipedia | Yes (25678fe9) | https://en.wikipedia.org/wiki/Artificial_intelligence_content_detection |
| **13 Signs You Used ChatGPT To Write That** (Sean Kernan) | Article (Substack) | Yes (f9f8d80) | https://seanjkernan.substack.com/p/13-signs-you-used-chatgpt-to-write |
| **Signs of AI Writing: 9 Common Tells and How to Fix Them** | Article (Humaniser) | Yes (df9e25a3) | https://humaniser.com/blog/signs-of-ai-writing |
| **Wikipedia:Signs of AI writing** (WikiProject AI Cleanup) | Wikipedia Guide | External link* | https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing |
| **AI slop** | Wikipedia | External link* | https://en.wikipedia.org/wiki/AI_slop |
| **Why Writing Gets Flagged as AI** | Article (GPTZero) | External link* | https://gptzero.me/news/why-writing-flagged-ai |

> *Note: Those 3 URLs returned server transport errors from NotebookLM's web fetcher, so they are saved here as verified external reference links.*
