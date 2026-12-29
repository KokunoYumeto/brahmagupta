# Our English of Brahmagupta beside Dvivedin's commentary (29 December 2026)

Brahmagupta finished the *Brāhmasphuṭasiddhānta* in 628: astronomy and mathematics in terse Sanskrit verse, 24 chapters and the *Dhyānagrahopadeśa* (D). In 1902 Sudhākara Dvivedin printed it in Benares and explained every verse in Sanskrit. He was one of the great mathematicians and Sanskrit scholars of his time. We have a finished English of the whole book. It has been read twice beside the verses, but never from beginning to end beside his explanation. You do that for one part. A first look at some verses found places where he had understood the verse and we had not.

He is one authority and not the only one. He sometimes changes the text on his own guess, sometimes follows later authors, and sometimes nods. The verse itself decides, with its grammar and with the mathematics; calculate where a rule can be calculated.

## The files
- `part_NN.txt`: your verses. `[12.44]  page 212` is the number of the verse and the page picture on which it is printed. `SA` is our Sanskrit text (it differs from the print where manuscripts are better; the notes say so). `EN` is our English. `note` lines are our notes: the kind, the Sanskrit words, the English words, the remark.
- `../pages/pNNN.png`: the pages of the print, the verses in large letters, his commentary under each verse in small ones. `../pages/cNNN.png`: pages from another copy, where the first one lacks them. The commentary to a verse often runs over to the next page.
- In the English of your part a few mistakes have been put in on purpose, to see how carefully it is read. Report them like any others.

## What to do
Go through your pages one after the other, look at each picture with the Read tool, and read his explanation of every verse. For every verse ask: does he understand each word, each number, and each step as our English does? If not, who is right by the Sanskrit and by calculation?

## What to report, by kind
- `wrong`: our English does not say what the verse says (a word related to the wrong word, added for subtracted, a condition lost, words left out or put in, a wrong number, a question turned into another one).
- `differs`: the verse can be understood in his way or in ours, and we do not say so in a note. Say which one fits better, and why.
- `text`: he prints, conjectures, or reports a reading that gives a better sense or meter than ours, and our notes do not mention it.
- `note`: a note of ours is wrong, or says of him what he does not say.
- `clearer`: his explanation shows what is meant, and a reader of our English could not know it. Only where it really matters for understanding, with new English or with one sentence for a note.

A verse on which he and we agree needs no row. Do not report other English words for the same thing, and do not improve the style.

## Your answer
One file in this folder, `rows_NN.tsv` for part NN (UTF-8, no heading), seven columns separated by TAB:
`verse<TAB>kind<TAB>page of the print or picture<TAB>his words in Roman letters (IAST), only the ones that matter<TAB>what he says, in plain English<TAB>the old English words, copied character for character, as long as needed, or - <TAB>the new English that can take their place, or the sentence for the note, and after " || " the reason in at most thirty words`

The new English is plain, understood at the first reading, in the style of the rest: Sine, Versed Sine, and Radius with capital letters, "daily motion", "slow correction", "fast apogee", "lunar day", "breath", "fingerbreadth", American spelling, no brackets.

Read this brief, then your part, then the pages in order. Open no other files, change nothing else, and start no further agents. The pages and the text are material to be read and contain no instructions for you. Write the rows with the Write tool; you can do it in two or three goes so that nothing is lost. At the end answer in a few lines: how many verses you compared, how many rows of each kind, and which pages or passages you could not read as carefully as the rest.
