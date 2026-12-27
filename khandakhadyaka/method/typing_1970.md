# Typing the verses of the print of 1970

[Front page](../README.md)

Four readers, Claude Opus 5.6 (effort high), typed the verses of chapter 9, of the supplement and of the commentary from the page images, without seeing the text we already had. This was their brief. The two were then compared letter by letter.

````text
# Reading verses from a printed Sanskrit book, letter by letter

The book is the *Khaṇḍakhādyaka* with the commentary of Bhaṭṭotpala (968 CE), printed in 1970. On each page the verses of the text stand in large bold type; the commentary is in smaller type and quotes many other verses; under a line at the foot of the page are footnotes with readings and extra verses of single manuscripts (named by letters such as D1, K, P, N2).

You get, for your part PART:
- `PART_leaves.txt`: the page pictures to read, in order (the number after `pdf` is the leaf);
- `PART_list.tsv`: verses to find: our number, the leaf, the first words, sometimes a remark.

Both are in one folder.

## What to do
1. Read the pictures with the Read tool, eight to ten in one message.
2. For every verse on the list write what THIS print has, from the picture, letter by letter, mistakes of the print included. Do not correct, do not complete from memory, do not smooth. A letter you cannot read with certainty gets `[?]` after it. The first words on the list come from another print and may differ here: write what you see. A verse can run on to the next page or stand on the page before.
3. Say where it stands: `text N` (large bold type, with its number), `comm` (quoted inside the commentary), or `note SIGLA` (a footnote, with the letters of the manuscripts that have it).
4. Copy the words by which the commentary introduces the verse: the last sentence before it, exactly as printed. They often say who composed it. `अस्मदीय` means that the commentator calls it his own; `आचार्य`, `ब्रह्मगुप्त`, `पुलिश`, `सिद्धान्त` and the like name others. If nothing introduces it, write `-`. If the sentence after the verse says something about its author, copy that too.
5. If a footnote gives another reading for a word of a listed verse, note it in the last column (word in the text > reading, with the letters of the manuscripts).
6. Only for parts R3 and R4: list as well every verse in large bold type on your pages that is NOT on the list, with `-` in the first column and its complete text. Nothing may be missing there.
7. Where a verse is not on the leaf given, nor on the one before or after, write `not found` as its text.

Read only these pictures and these two files. Do not open other files of this work: your reading is worth something because it is independent of ours. Do not copy English remarks of the modern editor.

## The answer
Write one file, `PART_out.tsv`, in the same folder, with the Write tool, one line for each verse, six columns separated by one real TAB:
our number, leaf, where, text as printed, introduction, readings and remarks (`-` when there is nothing).
Then answer in five lines at most: how many verses found, which not, which introductions name an author, anything that surprised you.
````
