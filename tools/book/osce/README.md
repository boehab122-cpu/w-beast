# Reading an OSCE book (PDF) of this design

These read the text of a two-column A4 landscape book with the house design of the Obstetrics OSCE book, keep **bold** and ==highlight==, and put Arabic back in reading order.

```
mkdir /tmp/book && cd /tmp/book && cp THE_BOOK.pdf book.pdf
python3 REPO/tools/book/osce/raw.py      # every block in order: topic, section, question, bullet, table, note, caption -> raw.json
python3 REPO/tools/book/osce/mkraw.py    # one entry for each question -> oo_raw.json
```

They were written for one book: colours and headings are matched in `parse.py` and `raw.py`, so look at the pages first and compare the result with them. After that, each entry still needs its id, its models (`v`), their names (`l`) and a hint (`ar`): see EDITING.md.
