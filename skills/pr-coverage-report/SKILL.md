---
name: pr-coverage-report
description: Report what PR and link earning really produced, from a coverage and link ledger with tier, link type, target page and link text through to referral traffic, brand searches and mentions in AI answers, with a script that turns the ledger into a summary and flags risky link text. Use when asked for a PR report, a coverage report, a link building report, how to measure PR or digital PR results, PR ROI or KPIs, a coverage tracker or link ledger template, or to check anchor text spread. Not for paid ads or website analytics reports.
metadata:
  version: 1.0.0
---

# PR coverage report

A PR report should let the reader decide what to do next. That takes a record of every piece of coverage and every link, the outcomes that moved, and an honest line between what the work caused and what merely happened at the same time. This skill sets up the ledger, summarises it with a script and writes the report.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in four lines)
1. The period and the campaigns or routines it covers.
2. The ledger or list of coverage on hand, or the fact that none exists yet.
3. The outcome data available. Search Console, analytics, a rank tracker, a backlink tool, sales notes.
4. Who reads the report and what they will decide from it.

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

## Step 3. Add the outcomes
| Outcome | Source | Window | How to read it |
|---|---|---|---|
| Referring domains to each target page | A backlink tool, cross checked with Search Console links | Monthly | New relevant sites, not the raw total |
| Ranking of target pages for their searches | Rank tracker or Search Console | Monthly | Expect a lag of weeks to months after links land |
| Searches for the brand name | Search Console, queries containing the brand | 4 to 12 weeks against the same weeks before | A rise after coverage suggests people read it |
| Visits from the covering sites | Analytics by referrer | Monthly | Small numbers are normal. Note any enquiries |
| Enquiries or sales that mention coverage | The sales team or a form field | Quarterly | The one that matters most for revenue |
| Brand named in AI answers for target questions | The same set of prompts asked each quarter, or a tracker | Quarterly | Record the prompt, the tool, the date and whether the brand was named |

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

## Rules that matter
- Every number has a source and a date range.
- A missing number is written "not provided" or "not tracked". It is never estimated.
- Coverage that did not link is still reported. It is real coverage.
- Do not claim a ranking gain was caused by a link unless nothing else changed on the page.
- The same measures are used every period so the reports can be compared.

## Output format
The report in the eight parts above, with the script summary included as a code block, a table of outcomes against baseline, and a short list of what the reader needs to decide.

## Related skills
`unlinked-mention-reclamation`, `link-earning-plan`, `digital-pr-strategy`, `link-policy-check`, `data-story-campaign`.

## Limits
Say which outcome data was supplied and which was missing, that link counts differ between tools, that brand search and ranking changes have many causes, and that the script reads only what is in the ledger.
