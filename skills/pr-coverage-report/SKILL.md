---
name: pr-coverage-report
description: Report what PR and link earning really produced, from a coverage and link ledger with tier, link type, target page and link text through to referral traffic, brand searches and mentions in AI answers, with a script that turns the ledger into a summary and flags risky link text. Use when asked for a PR report, a coverage report, a link building report, how to measure PR or digital PR results, PR ROI or KPIs, a coverage tracker or link ledger template, or to check anchor text spread. Not for paid ads or website analytics reports.
metadata:
  version: 1.0.0
---

# PR coverage report

A PR report should let the reader decide what to do next. That takes a record of every piece of coverage and every link, the outcomes that moved, and an honest line between what the work caused and what merely happened at the same time. This skill sets up the ledger, summarises it with a script and writes the report.

**Source.** The digital PR method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules
- **Go ahead without asking.** Reading the ledger and exports, opening the live pieces, running both scripts, drafting the report.
- **Ask first.** Changing or deleting a ledger row, sharing client figures outside the team, naming a journalist in a critical way, dropping a measure used in the last report.
- **Never.** Estimate a missing number. Send the report. Ask an outlet to change a mark from nofollow. Remove a bad result to keep the report cheerful. Put a private message from a journalist in a client report.

## Where the numbers come from
1. The live piece, opened today, for whether it exists, what it says, whether it links and how the link is marked.
2. The company's own tools. Search Console, analytics, the sales record.
3. A paid tool's export, with its name and date.
4. The ledger notes, for what was sent and when.

When two tools disagree, name both, report the one used last period and say what the other showed. When the ledger and the live piece disagree, the live piece is right and the ledger row is corrected after the person agrees.

## Pick the case
| Case | What changes |
|---|---|
| No ledger yet | Build it from the list of coverage, alerts and sent mail. Call this the first baseline and compare with nothing |
| Monthly note | One page. What ran, what is waiting, what is next. Leave brand searches and rankings to the quarter |
| Campaign wrap up | One campaign from first send to about 90 days after. Include what the pitches taught |
| Quarterly or yearly report | Compare with the period before and with the same weeks last year where the business has seasons |
| Report to a client or a board | Decisions first, method at the back. Say what was paid for |
| Review of a report from an agency | Test it with the checks below. Ask for the addresses behind every total |
| Asked for AVE, reach or proof that PR raised a ranking | Say no to that number once, give the honest one in its place and explain in a line |

## Before you start (restate in four lines)
1. The period and the campaigns or routines it covers.
2. The ledger or list of coverage on hand, or the fact that none exists yet.
3. The outcome data available. Search Console, analytics, a rank tracker, a backlink tool, sales notes.
4. Who reads the report and what they will decide from it.

## Confirm only when the answer changes the work
| Question | Recommended | If there is no answer |
|---|---|---|
| What did PR set out to do | Use the goal in the plan | Report coverage and links, and say no goal was given |
| Which period does this compare with | The one before, and the same weeks last year | The one before |
| What else changed in the period | Ask for site changes, sales, adverts and price moves | Say that other causes were not ruled out |
| Were any pieces paid for | They must say | Report each unknown as "payment not confirmed" |

## Step 1. Keep one ledger
One row per outlet contacted or piece of coverage. A blank header is in `assets/ledger-template.csv` and a filled example is in `assets/sample-ledger.csv`.

| Column | Content |
|---|---|
| `date` | Date published, or date contacted for rows not yet live. Year, month, day |
| `outlet` | The publication, show or site |
| `url` | The address of the piece once it is live |
| `tier` | National, trade, regional or independent |
| `type` | News story, feature, mention, expert quote, podcast, listing, list |
| `campaign` | The campaign name, or always on |
| `tactic` | Digital PR, journalist request, reactive comment, podcast, partner page, reclaimed mention, paid placement |
| `journalist` | The person |
| `target_url` | The page on your site the link points to |
| `link_type` | Followed, nofollow, sponsored, ugc or none |
| `anchor` | The link text as it appears |
| `status` | Contacted, followed up, replied, live, declined, no answer |
| `cost` | Money paid for the placement, or 0 |
| `notes` | Anything worth remembering |

Check each live link's type with the script in `unlinked-mention-reclamation`. Do not record a link as followed without looking.

### Check the ledger before you count it
```
python scripts/ledger_check.py assets/sample-ledger-faults.csv --domain example.com
```

```
Rows 6, live 5
FIX   Date missing or not written as year-month-day. 1 row(s), 4.
FIX   Marked live with no address to prove it. 1 row(s), 4.
FIX   Paid and not marked sponsored or nofollow. 1 row(s), 5.
FIX   Marked as no link and yet has a target page or link text. 1 row(s), 6.
FIX   The same piece is counted more than once. 2 row(s), 2, 3.

Verdict  Fix 5 kind(s) of problem before reporting.
```

The number after the count is the row in the spreadsheet, with the header as row 1. Add `--start` and `--end` to catch rows from outside the period. The script reads only the file. It cannot tell whether a piece is still live.

### Open the pieces yourself
Open every live piece, or for more than about 40 open all national and trade pieces, all paid ones and every fifth of the rest, and say so. For each one record

- whether it is still there, and whether the public can read it or it is behind a payment
- the sentence that names the business, copied exactly
- whether the facts and names in it are right
- whether the finding or message you wanted is in it
- whether the piece is about you, quotes you or only lists you
- the link, its mark, its text and where it lands today

Keep a saved copy or a picture of each piece with the date. Pages move and vanish.

## Step 2. Summarise it
```
python scripts/coverage_report.py assets/sample-ledger.csv --brand "Brightside Kitchens" --domain example.com --keyword "kitchen fitters sheffield"
```

```
Ledger                     40 rows, 2026-10-06 to 2026-12-02
Live coverage              13 pieces
By tier                    regional 5, trade 3, independent 3, national 2
By link                    followed 9, no link 3, nofollow 1
Linking sites              10 separate sites from 10 links
Mentions with no link      3. Check each one and ask for credit where it fits.
By campaign                kitchen costs study 8, always on 5
By tactic                  digital PR 8, journalist request 2, podcast 1, partner page 1, paid placement 1
Links by target page
  /research/kitchen-costs/              6 links (5 followed)
  /                                     3 links (3 followed)
  /kitchens/                            1 link (1 followed)
Link text across 10 links
  brand                                 5  50%
  generic                               2  20%
  exact keyword                         2  20%
  plain address                         1  10%
Paid placements            1, total 250
Outreach funnel
  kitchen costs study                   contacted 35, replied 10 (29%), live 8 (23%)

FLAG  Exact keyword link text is 20% of links. Above 15 percent is a warning sign.
FLAG  Paid placement with a followed link at Renovation Deals Blog. Paid links are marked sponsored.
```

Give `--brand` so brand link text is recognised and `--keyword` for each commercial phrase you want watched. Use `python3` if `python` is not found. The link text warnings use working thresholds from our own reviews. Exact keyword text above 5 percent is noted and above 15 percent is flagged, and one phrase on more than 30 percent of links is flagged. They are guides, not Google rules.

### Judge the quality of each piece
Give each piece a level, so that ten small listings do not outweigh one strong feature.

| Level | What it is |
|---|---|
| A | The story is about your finding or your person, in an outlet your buyers read, with the facts right |
| B | A clear quote or finding inside a wider story, in an outlet your buyers read |
| C | A short mention, or a good piece in an outlet your buyers do not read |
| D | A list entry, a copied release or an automatic copy on another site |

Report the counts by level. Copies of one article on sister sites count as one piece with a note of how many copies ran. A piece that is hostile or wrong is reported on its own line and never mixed into the total.

## Step 3. Add the outcomes
| Outcome | Source | Window | How to read it |
|---|---|---|---|
| Referring domains to each target page | A backlink tool, cross checked with Search Console links | Monthly | New relevant sites, not the raw total |
| Ranking of target pages for their searches | Rank tracker or Search Console | Monthly | Expect a lag of weeks to months after links land |
| Searches for the brand name | Search Console, queries containing the brand | 4 to 12 weeks against the same weeks before | A rise after coverage suggests people read it |
| Visits from the covering sites | Analytics by referrer | Monthly | Small numbers are normal. Note any enquiries |
| Enquiries or sales that mention coverage | The sales team or a form field | Quarterly | The one that matters most for revenue |
| Brand named in AI answers for target questions | The same set of prompts asked each quarter, or a tracker | Quarterly | Record the prompt, the tool, the date and whether the brand was named |

### Decide how strong a claim you can make
| What you can show | Words to use |
|---|---|
| A visitor came from the piece and bought, or a buyer named it | Came from |
| The rise began after the coverage, nothing else changed and pages with no coverage did not rise | Probably helped by |
| The rise began after the coverage and other things changed too | Rose alongside |
| The rise began before the coverage | Not linked to it. Say when it began |
| The number moved less than it does in a normal month | No clear change |

To know what a normal month looks like, write down the last six to twelve values and their highest and lowest. A new value inside that range is not news. For brand searches, leave out other companies that share the name and look at whether a sale, an advert or a season explains it.

## Step 4. Leave these out
- **Advertising value equivalency.** It prices coverage as if it were advertising space. It measures nothing the coverage did.
- **Reach as total site visitors.** A site's monthly visitors are not the readers of one article. If a reach figure is wanted, say exactly what it is.
- **Raw link counts.** Ten links to the blog do not help a sales page that is losing.
- **Authority scores as results.** A score describes the linking site. It is not an outcome for yours.

## Step 5. Write the report
1. **The conclusion in three lines.** What was earned, what moved and what to do next.
2. **Coverage.** Pieces by tier and by campaign, with the three best named and linked.
3. **Links.** New linking sites, by target page and by link type. Mentions with no link and what was done about them.
4. **Outcomes.** Each number against its baseline with the window stated.
5. **What the work caused and what it only sat beside.** Say "rose alongside" unless there is a reason to say "caused".
6. **What did not work**, with the lesson.
7. **Risk notes.** Link text spread, any paid placement and how it is marked.
8. **Next period.** Three actions with an owner each.

## Step 6. Check the report
`references/report-checks.md` lists every check with its fault and its fix, for the ledger, the coverage, the links, the outcomes and the writing. Use the same list to review a report somebody sent you, and quote the page and the words for each fault.

Give one verdict with the part that decided it. Evidence and outcomes weigh most.

| Part | Strong | Weak | Missing |
|---|---|---|---|
| Evidence | Every piece and figure can be opened or traced | Most can | Totals with no list |
| Coverage quality | Judged by level, reader and accuracy | Split by tier only | A raw count |
| Links | By target page and mark, paid ones named | Total and mark only | A total |
| Outcomes | Each against a baseline with its window | Figures with no baseline | None, or AVE |
| Honesty about cause | Wording fits the evidence | One claim too strong | PR is given credit for everything |
| Use to the reader | A decision, owners and dates | General next steps | None |

- **Ready.** Every figure can be traced, outcomes stand against a baseline or say not tracked, and the reader knows what to decide. Ready for the person to send.
- **Fix first.** The evidence holds and named parts are weak or missing. Fix the listed faults first.
- **Back to the ledger.** Totals have no list behind them, or most parts are weak. The writing is not the problem.
- **Hold, however good the rest is,** when a figure cannot be traced, a paid piece is shown as earned, or AVE is the headline.

### Fix it, smallest first
1. **Minutes.** Dates, duplicate rows, a source and a window beside each figure, caused changed to rose alongside.
2. **Small.** Open the pieces and correct link marks. Add levels. Name paid placements. Remove AVE and whole site reach.
3. **Medium.** Pull a baseline from the tools. Ask sales what buyers mentioned. Work out the normal range.
4. **Large.** Start tracking what was missing, such as a how did you hear about us field, a prompt list for AI answers or a brand search view. It helps the next report, not this one.
5. **Needs approval.** Deleting rows, changing a measure, contacting an outlet, sharing the report.

## Done when
- `ledger_check.py` has no unexplained fix and `coverage_report.py` has run on the corrected file.
- The live pieces were opened, and the report says how many.
- Every number in the report was compared once more with its source after the last edit.
- Paid pieces, hostile pieces and pieces that have vanished are all visible.
- Missing data is written as not provided or not tracked.
- The first three lines tell the reader what to decide.

## Rules that matter
- Every number has a source and a date range.
- A missing number is written "not provided" or "not tracked". It is never estimated.
- Coverage that did not link is still reported. It is real coverage.
- Do not claim a ranking gain was caused by a link unless nothing else changed on the page.
- The same measures are used every period so the reports can be compared.

## Output format
The report is written as short bullets under the eight headings of Step 5, with each point made once. The ledger, the coverage list and the outcomes stay as tables. Include the script summary as a code block at the back.

| Outcome | Before | This period | Normal range | Source and window | What we can say |
|---|---|---|---|---|---|

| Piece | Outlet | Date | Level | Link and mark | What it said about us |
|---|---|---|---|---|---|

Finish with a short list of what the reader needs to decide, then what is still open. For someone who wants the short version, give the three line conclusion, the three best pieces, the outcome table and the decisions on one page.

## Worked example
From the sample ledger. The outcome figures are made up.

> We earned 13 pieces, 8 from the kitchen costs study. Six of the ten links point to the study page and only one to the kitchens page that sells. Decide whether the next study should live closer to that page.

| Outcome | Before | This period | Normal range | Source and window | What we can say |
|---|---|---|---|---|---|
| Brand searches | 410 a month | 560 a month | 380 to 450 | Search Console, eight weeks each side | Rose alongside the coverage. A radio advert ran in the same month |
| Enquiries naming an article | Not tracked | 4 | None yet | Sales notes, October to December | Came from coverage |
| Kitchens page ranking | 9 | 8 | 7 to 10 | Search Console average position, monthly | No clear change |

Risk notes. One paid placement carries a followed link and needs the sponsored mark. Exact keyword link text is 20 percent of a small set of ten links, two of them, so watch it and do not panic.

## Hand off
| Next | Skill | Give it |
|---|---|---|
| Mentions with no link | `unlinked-mention-reclamation` | The addresses and the sentence that names you |
| Paid or odd looking links | `link-policy-check` | The row, the cost and the mark |
| What to do next quarter | `digital-pr-strategy` | The conclusion and what did not work |
| Replies were rare | `journalist-pitch` or `media-list-builder` | The outreach funnel and three sent pitches |
| A piece has an error or is hostile | `crisis-communications` | The piece, the wrong sentence and the evidence |

## Related skills
`unlinked-mention-reclamation`, `link-earning-plan`, `digital-pr-strategy`, `link-policy-check`, `data-story-campaign`.

## Limits
Say which outcome data was supplied and which was missing, that link counts differ between tools, that brand search and ranking changes have many causes, and that the script reads only what is in the ledger.

The number of pieces to open is a starting value. Change it to fit your own results, and say so when you do.
