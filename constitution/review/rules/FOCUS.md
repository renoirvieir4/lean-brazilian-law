# Focus batches: public finance, taxation, the economic order, social security, and the transitions

Batches marked `focus` cover the parts of the Constitution with the most figures and the most amendments: the
tax system and public finances (Título VI, arts. 145 to 169), the economic and financial order (Título VII,
arts. 170 to 192), social security (arts. 194 to 204), the ADCT, and the amendments' own articles (the pension
transitions of EC 20/1998, 41/2003, 47/2005 and 103/2019; the precatório regimes of EC 62/2009, 94/2016, 99/2017,
113/2021 and 114/2021; the fiscal frameworks of EC 95/2016, 109/2021 and 126/2022; the tax reform of EC
132/2023). Read them as the spec says, and in addition:

1. **Compare figures across related provisions.** `review/rules/input/figures-table.md` lists every unit of these
   parts that states a figure (a percentage, an age, a period, a year, a quorum, an amount), grouped by subject. It
   is long: search it (`grep -n -i "<key words>" review/rules/input/figures-table.md`) for the subject of each
   figure rather than reading it whole.
   For each figure in your batch, look in the table for the same thing stated elsewhere: the same tax, fund, share,
   age, contribution period, date of effect or limit. Two figures for the same thing that disagree, with nothing
   deciding which governs, are `conflictingFigures`; name the other unit in `other`.
2. **Check that shares add up.** Where a unit splits a total into shares ("50% ... da seguinte forma: a) 21,5% ...
   b) 22,5% ..."), or a phase-in gives values by year, check the arithmetic and the order (a phase-in that goes
   backwards, shares that do not sum to the total stated).
3. **Check the transitions against the permanent text.** A transition rule (ADCT, an amendment's article) that
   cites a provision of the permanent text must fit it: the same tax, the same fund, the same paragraph. A
   transition still citing a paragraph that was renumbered is found by the program; a transition that cites an
   existing provision that cannot be the one meant is `wrongReference`.
4. **Check dates against each other.** An amendment's article that sets when its own provisions take effect, and
   the ADCT article that phases the same thing in, must agree. Different years for the same step, with no rule
   deciding which governs, are `conflictingFigures`.

Be as strict here as elsewhere: a special rule beside a general one is not a conflict; a figure for a different
tax, fund or period is not the same thing.
