# Editing the site without breaking anybody's progress

People study on this site every day. Their answers and flags live on their own phones, under the **id** of each question (`C5`, `A12`). An edit is safe as long as the ids stay what they are.

## Every edit, in this order

1. Change the files.
2. `python3 tools/release.py` checks everything, gives the site a new version and rewrites `sw.js`. If it says STOPPED, fix what it lists. Nothing is published half done.
3. `python3 tools/test.py` opens every question at every step, tries the filters, links and codes, then updates a pretend phone from the last commit to this version and checks that its progress is still there.
4. Commit and push to `main`. GitHub Pages publishes it in about a minute.

Phones take the update by themselves: at once on the first pages, and at the next page change if the reader is inside a question. Only the files that changed are downloaded.

## Rules that never change

- An id that was published stays forever and keeps asking the same thing. Rewording is fine.
- A new question gets the next free number in its chapter, and can sit anywhere in the file. The order on the page is the order in the file.
- Never give an old id to a different question.
- To rename or merge an id, add it to `MOVED` in `app.js` (`{ im: { C12: 'C70' } }`). Its progress moves with it.
- Never change the `key` of a subject in `SUBS`, the meaning of the saved values, or the address of the site. New saved things get new names beside the old ones.

## Where things are

| File | What it holds |
|---|---|
| `questions.json`, `topics.json` | Obstetrics: questions, linked topics |
| `im.json`, `im_topics.json` | Internal Medicine: questions and cases, linked topics |
| `app.js` | The pages, the saved progress, the 3D scene |
| `index.html` | Markup and colours |
| `engine.js`, `womb.js`, `props.js`, `bodies.js`, `extra.js` | 3D engine and the shared models |
| `im.js` | Models of Internal Medicine, loaded only with that subject |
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
- Text: `**bold**`, `~~story word~~`, `==highlight==`, `[[C7|link to a question]]`.
- Models: `name+small one beside it#TEXT`, with `~` between two models. `node tools/models.js` prints every name, `python3 tools/sheet.py out.jpg H.mi A.copd` draws the ones you name.
- `python3 tools/suggest.py h "**Respiratory failure** • cor pulmonale"` writes such a line from plain text and picks the models from the words. Look at them before you keep them.
- `tools/book/parse_im.py` and `parse_cases.py` read a Written Qs PDF with the same layout as the Internal Medicine book, for comparing a newer edition with the site.
- Cases also have `sc` (the scene with the clues), `sl` (its names), `gp` (0 final, 1 other exams, 2 department and lecture, 3 not asked yet) and `rf` (written questions to review). Each line of `it` is one small question, `sq`, with its answer.

## A new subject

1. Add its files: questions, topics, an `art-xx.png` picture (360 × 300) and, if it needs new models, a `.js` file like `im.js`.
2. Add one line to `SUBS` in `app.js` with a new two-letter name and a new `key`.
3. Add its colours in `index.html` (`.s-xx`, `body[data-s=xx]`).
4. Release and test as above. The first page shows it by itself, with its own progress.
