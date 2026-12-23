---
name: data-story-campaign
description: Plan and build a data led digital PR campaign that journalists cite and link to, from the headline first test through data sourcing, analysis, a sample size check, a methodology note, the landing page and the press pack. Use when asked for a digital PR campaign idea, a linkable asset, a survey or data study for links, original research for PR, an index or ranking campaign, how many people to survey or how big a survey sample must be, or how to turn company data into press coverage.
metadata:
  version: 1.0.0
---

# Data story campaign

Journalists link to the thing that makes their own story believable. That is nearly always a number with a method behind it. This skill tests the idea before any money is spent, builds the study so it survives a journalist's questions, and specifies the page the coverage will link to.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in five lines)
1. The business and the subject it wants to be known for.
2. The data it holds or could collect. Orders, bookings, searches, support tickets, a customer list to survey, public datasets.
3. The outlets and readers to reach.
4. Budget, hours and the date it must go out.
5. The page on the main site where the study will live.

## Step 1. Run the asset test
Score the idea 0, 1 or 2 on each line. Build it at 8 or more out of 12.

| Test | Scores 2 when |
|---|---|
| Newsworthy | It is new, surprising or tied to a date readers care about |
| One citable line | A journalist can quote the main finding in a single sentence |
| Original | Nobody else has this data or this method |
| On subject | The topic sits inside what the business is known for |
| Can be cut | It splits by city, region, age or industry for local and trade press |
| Checkable | Method, sample size, dates and source data are published |

## Step 2. Write the headlines first
Write three headlines you would want to see in print, each with a number in it. If you cannot write a believable headline, stop. The idea has no story and data will not rescue it.

Then write the headline you would get if the data came out the opposite way. If that would also be a story, the idea is strong. If only one result is publishable, there will be pressure to bend the data, so pick another idea.

## Step 3. Choose the asset type
| Type | Best for | How links arrive | Effort |
|---|---|---|---|
| Original survey | Consumer and business news angles | A burst, then steady citations | Medium |
| Company data study, anonymised | Software, marketplaces, service firms with records | Fewer but strong and lasting | Medium to high |
| Public data analysis or index | Regional press, best and worst places | Clusters of regional coverage | Low to medium |
| Yearly state of the industry report | Owning a subject over time | Links return every year to one address | High |
| Free tool or calculator | Slow steady links from guides and resource pages | Slow and lasting | High to build, low to keep |
| Reference guide or glossary | Writers who need a definition to point at | Slow | Medium |

Keep one permanent address for anything that repeats. Update the same page each year so the links keep adding up.

## Step 4. Get the data right
| Source | Record this |
|---|---|
| Survey | Who was asked, how they were found, how many answered, the dates in the field, any weighting, the exact question wording |
| Company data | The period, the number of records, what was excluded and why. Totals and averages only, never a person or a customer anyone could identify. Get privacy sign off before analysis |
| Public data | The dataset name, publisher, version or release date and the address |

Check every percentage you plan to headline with the script in this skill.

```
python scripts/margin_of_error.py --sample 1000 --percent 34 --subgroup 120 --subgroup 85
```

```
Sample                     1,000
Reported figure            34.0%
Margin of error            plus or minus 2.9 points at 95% confidence
Likely true range          31.1% to 36.9%
Plain wording              a third
Verdict                    Solid for a national headline.
Cut of 120                 plus or minus 8.5 points. Too loose for a precise figure. Use a rounded phrase and give the sample size.
Cut of 85                  plus or minus 10.1 points. Too small to report as a finding. Call it an indication or leave it out.
```

Add `--compare 29 520` to test a claim that one group is more likely than another. The script says when the gap is too small to print. Use `python3` if `python` is not found.

Starting sizes that hold up. About 1,000 answers for a national consumer headline, 2,000 when regional cuts matter, and at least 100 in any cut you intend to report. These are working numbers. The script gives the real margin for your case.

## Step 5. Analyse for a newsroom
1. One headline finding, stated in a sentence a reader could repeat.
2. Five to ten supporting findings.
3. Cuts by region or segment, each with its own sample size.
4. One simple chart per finding.
5. A list of what the data does not show.

## Step 6. Build the page
Put the study on the main site, not on a separate small site, so the links build up the brand's own domain. The full specification is in `references/landing-page-spec.md`. In short the page needs the findings at the top as quotable sentences, a methodology section, charts and figures to download, a named expert with a quote and a short bio, and a line asking for credit.

## Step 7. Make the press pack
A one page summary, the regional and segment cuts as a table, the expert's availability for comment, and images at print size. Hand the pitch to `journalist-pitch` and the list to `media-list-builder`.

## Step 8. After launch
Two to four weeks after launch, find coverage that used the figures with no link and ask for credit with `unlinked-mention-reclamation`. Log everything with `pr-coverage-report`. Put a date in the calendar to refresh the data.

## Rules that matter
- Never invent, adjust or cherry pick data. Publish the awkward findings beside the convenient ones.
- State the limits. A survey of customers is not a survey of the public.
- Ask for credit. Never make a link a condition of using the data or charts. Google names requiring a link in a contract or terms as link spam.
- Embed codes and badges link with the brand name or the plain address, visibly, to the study page.
- Stay on subject. A plumbing firm polling people about celebrities earns links that say nothing about plumbing.
- No fake precision. Round figures with a margin above 5 points.

## Output format
1. The asset test table with the score.
2. Three headlines and the opposite result headline.
3. The asset type and why.
4. The data plan. Source, sample, dates, questions or fields, privacy step.
5. The findings table once data exists, with the margin for each headline figure. Before data exists, the list of figures you expect and how each will be checked.
6. The page outline and the methodology note drafted from the real details, with gaps marked "needs real detail".
7. The timeline from data collection to refresh.

## Common ways it fails
| Failure | What happens |
|---|---|
| A figure with no method | Journalists will not run it and nobody can trust it |
| A separate small site for the study | The links do not help the main site |
| An off subject stunt | Coverage with no connection to what the business sells |
| Tiny regional samples reported as findings | A journalist checks, the story collapses and the brand is remembered for it |
| Publish once and forget | Links fade. A yearly refresh at the same address earns again |

## Related skills
`story-angles`, `journalist-pitch`, `media-list-builder`, `press-release`, `unlinked-mention-reclamation`, `link-policy-check`, `pr-coverage-report`.

## Limits
Say which data was supplied and which is planned, that no figure was verified at its source unless you checked it, and that privacy rules for company data differ by country and need a qualified person to confirm.
