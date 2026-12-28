---
name: shabaka-carousel-ar
description: قالب «شبكة» لتصميم كاروسيل إنستغرام عربي (1080×1350) وتصديره صور PNG وملف PDF. Designs Arabic RTL Instagram carousels in the approved Shabaka style (navy / light / lime grid slides, IBM Plex Sans Arabic, flat outlined illustrations, one visual metaphor running through the post) and exports PNG + PDF. Use whenever the user asks for a كاروسيل, منشور, بوست, شرائح إنستغرام or carousel, says «قالب شبكة», «نفس القالب», «نفس الستايل», or hands over Arabic content to turn into a post, even without naming the template. Not for video, reels or PowerPoint decks.
---

# شبكة: كاروسيل عربي

The output is a finished post: `png/slide-N.png` (2160×2700), `carousel.pdf` (vector, one page per slide) and `overview.png` for your own review. Talk to the user in Arabic.

Look at `assets/preview.png` first: it is the approved post, and the quality bar.

## Workflow

1. **Find the metaphor.** Before any layout, look for one physical image already hiding in the user's words, and let it run through every slide. «الهوك» means a fishing hook, so that whole post became bait, hooks and a fish. An idea that stops halfway became a word that is only half drawn. This is what makes the posts feel designed; without it the template is only colours. Pick a new image each time: do not bring back the metaphor or the key phrase of an earlier post.
2. **Write the story** in 5 to 7 slides, usually: cover → problem as a scene → what is behind it → solution → practical use → tool for the reader → closing line. Use what the content needs, and respect a slide count the user gives. Put the user's own words first; mark what you added when you report.
3. **Build.** Copy `assets/template.py` to the output folder as `post.py`, replace text and scenes, then run `SHABAKA_KIT=<skill>/scripts python3 post.py OUT_DIR`. `assets/example/example.py` is the full source of the approved post: borrow from it. Read `references/style.md` for coordinates, sizes and the component list before placing things by hand.
4. **Look at every slide** (`overview.png`, then the PNG of any dense slide) and fix what you see. The kit shrinks text that is too wide and prints `shrunk`; if a headline shrank a lot, reword or rebreak it instead. It cannot see collisions, so check: diacritics touching the line above, dots of ي near a card edge, art over text, text off the canvas.
5. **Deliver** the PNGs and the PDF, with a short table of the slides and the list of what you added or reworded. After later edits, resend only the changed slides plus the PDF.

## House rules

These come from the user's own corrections.

- Write a comma «،» where you might write two dots «..». Never use «..» or «…», in slides or captions.
- Do not ask readers to comment. End by addressing the reader, or with an invitation to share or save.
- Creatures have no features: no eyes, mouth or face, and no mark that could read as one.
- The handle on every slide is `@iabdullahamdan`, unless the user gives another (set `kit.HANDLE`).
- Correct spelling and grammar slips in supplied text, and say what you corrected.
- When the user marks a phrase as the most important, make it the largest thing on its slide.
- Do not name the source of a quote if the user asked to leave it out. Never invent statistics or testimonials.
- If the text is too long to read on a phone, split it across two slides instead of shrinking it, and say so.
- Use Arabic-Indic digits (٣٠). Keep product names in Latin letters (Claude, Notion).

## Caption (وصف المنشور)

Offer it after delivery, or write it when asked. Open with a line or question that works before «المزيد», match the final slide wording, keep short paragraphs, end with share or save, and add 3 to 5 hashtags. Give one full version and one short version.

## Requirements

Python 3 and Chromium through Playwright (Python or Node; the kit tries both). `pypdf` trims the PDF page and `Pillow` makes the overview; both are optional. Fonts are bundled.
