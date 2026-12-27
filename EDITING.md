# Editing the site without breaking anybody's progress

People study on this site every day. Their answers and flags live on their own phones, under the **id** of each question (`C5`, `A12`). An edit is safe as long as the ids stay what they are.

## Every edit, in this order

1. Change the files.
2. `python3 tools/release.py` checks everything, gives the site a new version and rewrites `sw.js`. If it says STOPPED, fix what it lists. Nothing is published half done.
3. `python3 tools/test.py` opens every question at every step, tries the filters, links and codes, then updates a pretend phone from the last commit to this version and checks that its progress is still there.
4. Commit and push to `main`. GitHub Pages publishes it in about a minute.

Phones take the update by themselves: at once on the first pages, and at the next page change if the reader is inside a question. Only the files that changed are downloaded.

## Looking at it before publishing

- `python3 tools/look.py out.jpg 390x844 "oo/q-T4@1" "oo"` takes phone pictures of any page or step; `python3 tools/look.py stations out oo MD` shows every station of a chapter with its words. Look at every new question this way: tests cannot tell a wrong model from a right one.
- `tools/test.py` reports `label cut` for about 110 long names in the last overview of old obstetrics and medicine questions on a phone. That is known and harmless. Anything else is new.
- Sizes worth testing: `390x844`, `820x1180 dark`, `1180x820`, `844x390` (a phone held sideways). Without internet or a graphics card everything still works, only slower.
- After a push: `gh api "repos/boehab122-cpu/w-beast/actions/runs?per_page=1"` shows when Pages has finished. A copy of the old version can live up to ten minutes between GitHub and the reader; `sw.js?z=anything` in the address shows the new one at once.
- `tools/art.py` draws the picture of a subject's card, `tools/cover/beast.py` the picture that shows when the link is sent.

## Rules that never change

- An id that was published stays forever and keeps asking the same thing. Rewording is fine.
- A new question gets the next free number in its chapter, and can sit anywhere in the file. The order on the page is the order in the file.
- Never give an old id to a different question.
- To rename or merge an id, add it to `MOVED` in `app.js` (`{ im: { C12: 'C70' } }`). Its progress moves with it.
- Never change the `key` of a subject in `SUBS`, the meaning of the saved values, or the address of the site. New saved things get new names beside the old ones.

## Getting around

- **القايمة** stands at the top of every page: main page, subjects, chapters, questions. It is built from `SUBS` and each subject's own file, so a new subject or chapter appears in it by itself. **رجوع** sits beside it. Both must stay visible at every scroll position; readers were once trapped because they were not.
- `history.state.s` holds the pages under the present one. `move(x, true)` opens a page on top, `move(x)` takes the present one's place, and `up(x)` steps back out. Going from question to question takes the place of the last one, so one swipe always leaves a question to its list. Never set `location.hash` in the code: it adds a page the reader then has to swipe through.
- `python3 tools/test.py moving` walks these ways with real presses and swipes.

## Search

- One search (`search()` in `app.js`) serves five boxes: the first page and the menu look in every subject, a subject's page in that subject, a chapter in that chapter, the flags page in the flags. A new subject or chapter gets it by itself.
- Words found in a question, its mnemonic or the name of its topic come first; words found only in the answer come under their own heading.
- `SAME` lists different names of one thing (`pph|postpartum hemorrhage`), and `OWN` those that hold in one subject only (`ms` is mitral stenosis in medicine). Add a line there when a common name finds nothing.
- `python3 tools/test.py searching` tries all five.

## Where things are

| File | What it holds |
|---|---|
| `questions.json`, `topics.json` | Obstetrics: questions, linked topics |
| `im.json`, `im_topics.json` | Internal Medicine: questions and cases, linked topics |
| `oo.json`, `oo_topics.json` | Obstetrics OSCE: questions, linked topics and the stars of each chapter (`st`) |
| `app.js` | The pages, the saved progress, the 3D scene |
| `index.html` | Markup and colours |
| `engine.js`, `womb.js`, `props.js`, `bodies.js`, `extra.js` | 3D engine and the shared models |
| `im.js` | Models of Internal Medicine, loaded with that subject and with the OSCE |
| `mv.js` | The moving scenes: mother, baby and hands posed step by step |
| `oo.js` | Scenes (`Y.`) and still models (`J.`) of the OSCE subject |
| `pg.js` | Partograms drawn from their numbers |
| `install.js`, `sw.js` | Home-screen card, offline use |
| `tools/` | Release, tests, the list of published ids, and helpers for writing questions |

## One question

One question is one line of the json file.

```
{"id":"C6","c":"C","ch":"Complications","sec":"Pneumonia","br":"h","q":"Enumerate the complications of **pneumonia**.",
 "src":["Exam ×3"],"fl":"","ar":"short hint in Egyptian Arabic","mn":"PADS","mt":"its sentence",
 "it":[ {"b":"P","t":["**Pleural effusion**, empyema"],"v":["A.eff~A.empy"],"l":[["effusion","empyema"]]} ]}
```

- `c` chapter letter, `ch` its name, `sec` the heading in the list, `br` branch: `h` chest, `c` cardiology, `n` nephrology.
- `fl` contains `M` when the doctor confirmed the question (the yellow star).
- `it` is the answer. A line has its steps in `t`, a model for each step in `v`, a small name for each model in `l`, and its letter in `b`. A table is `{"h":[headings]}` followed by `{"r":[cells],"v":[model]}`.
- A question with choices also has `op`, the five choices, and `an`, the place of the right one counted from 0. `it` then says why. `src` `61.5` and `E` in `fl` mark the exam of batch 61.5 (red word, star, own filter `b615`).
- Text: `**bold**`, `~~story word~~`, `==highlight==`, `[[C7|link to a question]]`.
- Models: `name+small one beside it#TEXT`, with `~` between two models. `node tools/models.js` prints every name, `python3 tools/sheet.py out.jpg H.mi A.copd` draws the ones you name.
- `python3 tools/suggest.py h "**Respiratory failure** • cor pulmonale"` writes such a line from plain text and picks the models from the words. Look at them before you keep them.
- `tools/book/parse_im.py` and `parse_cases.py` read a Written Qs PDF with the same layout as the Internal Medicine book, for comparing a newer edition with the site.
- Cases also have `sc` (the scene with the clues), `sl` (its names), `gp` (0 final, 1 other exams, 2 department and lecture, 3 not asked yet) and `rf` (written questions to review). Each line of `it` is one small question, `sq`, with its answer.

## What the OSCE subject adds

- Ids and chapters may have two letters (`QR5`), and `order` in `SUBS` is a list.
- `br` is the kind of station: `hi` history, `ex` examination, `pi` picture, `ca` case, `op` operative, `mo` the Models booklet (chapters `MD`, `IN`, `US`), which has its own button in the filter. `rp` says how many times it was asked; the filters use it.
- **Words only.** A question whose lines have no `v` at all shows no stage: only the question and its answer. In a question with models, a single line may stay without one, a table row may not.
- **Moving scenes.** `Y.msv3` is one step of a manoeuvre. When it stands alone it moves and carries its own labels, so it needs no `l`. Beside other models it would be too wide: give it a step of its own.
- **Name what you see.** `"see":8` shows the first 8 models with the question, without their names; `"b":"1"` … puts a number beside each.
- **Instruments.** `tool('cus', draw, parts, names)` in `oo.js` makes a `Y.` model that turns once and then points to its parts. It may stand beside other models.
- `ld` in the topics file is a line shown at the top of a chapter.
- **Several steps for one line.** `"v":["Y.rit1","Y.rit2"]` with one text shows them one after the other.
- **Partograms.** `"fig":"Z12"` shows a chart from `pg.js`, `"f0"` is what shows with the question, and every line says where to look: `"f":"cx@4"` is the dilatation up to hour 4, `"f":"Z18:ct"` the contractions of another chart. The parts are listed at the top of `pg.js`.
- Notes at the end: `"nt":[["warn","…"],["ar","…"]]`, the second kind is Egyptian Arabic.
- Arabic cells and notes read from right to left by themselves.

## A new subject

1. Add its files: questions, topics, an `art-xx.png` picture (360 × 300) and, if it needs new models, a `.js` file like `im.js`.
2. Add one line to `SUBS` in `app.js` with a new two-letter name and a new `key`.
3. Add its colours in `index.html` (`.s-xx`, `body[data-s=xx]`).
4. Release and test as above. The first page shows it by itself, with its own progress.
