# Style reference

Canvas 1080×1350. Text margins: right edge x=988, left edge x=92. For Arabic text, x is the right edge and y the baseline.

## Colours
| Name | Hex | Use |
|---|---|---|
| NAVY | #082A37 | cover, closing slide, scene bands |
| TEAL | #18799A | second headline line, bubbles, secondary fill |
| LIME | #C3E66E | the key word, main illustration fill, tool slide |
| SKY | #F3F5F5 | light slides |
| INK | #111418 | text and every outline |
| GREY / MUTE | #4A5660 / #BFDCE5 | secondary text on light / on navy |

Lime text only on navy: it is unreadable on light slides.

## Slide types
| Background | Role |
|---|---|
| `navy(body)` | cover and closing |
| `light(body)` | most slides; `on_navy=True` when a scene runs to the bottom edge, so the handle stays readable |
| `lime(body)` | one slide a post: the tool, card or questions the reader keeps |

## Type (IBM Plex Sans Arabic)
| Element | Size / weight | Baselines |
|---|---|---|
| Cover, 3 lines | 196/700 white, key word 264/700 lime | 295, 520, 850; subline 1090, `swipe(1080)` |
| Cover, 2 lines | 170–240/700, key word 224–276 | 384–404, 740–750; subline 980–1000, swipe 10 above it |
| Headline | 92/700, ink then teal: `headline(a, c)` | 199, 316 |
| Lime slide headline | 118/700, or 82/700 with a dense card | 196, 352 or 166, 272 |
| Body rows | 46, bold lead + grey rest | `rows()` |
| Smallest text | 34 | |
| Handle | 32/500 | 1279 (automatic) |

Keep content above y≈1210. Leave at least 24px between dots or diacritics and any edge.

## Components (`scripts/kit.py`)
- Text: `t` (right-aligned), `tc` (centred), `b` (bold span), `chip` (rounded label), `headline`, `rows`, `swipe`
- Containers: `bubble(lines)` prompt to an AI, `reply(title, lines)` its answer, `card(y, h, inner)`, `questions([(q_lines, why_lines)])`
- Scene: `below(y, y2)` wavy band, `trail(path)` dotted route, `wave`, `bubbles`, `rule`, `dash`
- Objects: `hook`, `fish`, `play`, `bob`, `flag`, `pencil`, `shovel`, `train`

## Drawing new objects
Draw them as SVG for each metaphor. Flat fills from the palette, 6px INK outline, round joins and caps, small tilts (2–8°). On navy, use white or lime strokes for thin lines, since ink disappears. Keep an object recognisable from its outline alone: if it needs a label, simplify it.

Ideas for a key word that acts out its meaning: dissolves into pixels, is half filled and half dashed outline, hangs from something, sinks, is cut, casts a different shadow.
