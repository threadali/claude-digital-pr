---
name: media-list-builder
description: Build a media list of journalists, editors, newsletter writers and podcast hosts who really cover the topic, with proof of fit from their recent work, tiers, a contact route and a row format ready for outreach. Use when asked to build a media list or press list, find journalists who cover a beat, find reporters, editors or outlets to pitch, decide which reporters to pitch a story or a study to, find local press contacts, or check whether a journalist is the right person for a story.
metadata:
  version: 1.0.0
---

# Media list builder

Most pitches are deleted because they reach the wrong person. A good list is short, and every name on it is there because of something that person published recently. This skill finds the outlets, finds the person inside each one, proves the fit and writes each row so the pitch can be written from it.

**Source.** The digital PR method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules
- **Go ahead without asking.** Searching, opening public pages, reading articles, filling rows, dropping weak rows with a reason, running the check script.
- **Ask first.** Spending credits in a paid media database, contacting anyone to confirm their beat, adding a person who once asked to be left alone, sharing the list outside the team.
- **Never.** Invent a journalist, a byline, a piece or an email address. Guess an address from a pattern and present it as fact. Use personal accounts, home details or private numbers. Collect notes about a person's family, health, politics or beliefs.
- **A row that cannot be proved stays, marked not verified,** with the page that would settle it. It is never quietly filled in.

## Where the facts come from
1. The article itself, opened today, with its byline and date.
2. The person's author page, or the outlet's own staff page.
3. The person's own public profile or newsletter, for a move, a beat or a pitching preference.
4. The person's past contact log, for replies and requests to stop.
5. A paid media database the person already has, with its last updated date.

A database row, a search snippet and an old media list are leads to check, not proof. When the author page and the profile disagree about where someone works, look at their newest byline. If that does not settle it, mark the row not verified and say why.

If you cannot search or open pages in this session, say so at once. Give the outlet types, the searches and an empty list in the row format. Do not offer names from memory as a finished list.

## Pick the case
| Case | What changes |
|---|---|
| Local story | Town and regional desks first, then local radio, community newsletters and the trade body's local branch. Eight good rows is plenty |
| Trade story | Writers who cover the reader's job. Check the features calendar if the title publishes one |
| National data story | A main list of writers who use data, plus one regional writer for each regional cut |
| Expert comment on running news | The people writing it this week. Speed first, so take bylines from today's coverage |
| Product or review | Reviewers and buying guide editors. Note the loan and return rules on their page |
| Podcast or broadcast | Producers and bookers, not presenters. Use `podcast-guesting` for shows |
| An exclusive | One name, chosen for fit, and the next two in order |
| One name to check | Run the fit check and give a yes, a no or a better colleague |
| An old list to refresh | Script first, then reopen every row that is held or old |
| Another country or language | Local titles in the local language. Ask who will answer a call in that language |

## Before you start (restate in four lines)
1. The story in one sentence and the proof behind it.
2. The reader it is for and the country or region.
3. The tiers wanted. National, trade, regional, independent.
4. Anyone already known, already pitched or never to be contacted.

## Confirm only when the answer changes the work
| Question | Recommended | If there is no answer |
|---|---|---|
| Who must not be contacted | They give a list | Leave the exclusion check open in the report and say it was not done |
| Is any outlet a must have | One or two, with the reason | Order by fit alone |
| Is a paid database available | Only if they already pay for it | Use public pages |
| Which regional cuts does the data support | Those with enough cases behind them | List regional rows only where a cut exists |

## Step 1. Start from the reader
Write what the reader reads, watches and listens to, and when. Fame of the outlet comes second. Ask the business what its last ten customers mention reading, and look at who covers its suppliers, its trade body and its rivals. Aim for around three times as many outlets as rows you need, because most will fall away.

## Step 2. Find the outlets
Swap in the real subject and place. Search the subject and the problem, not the product name.

```
"kitchen prices" site:examplenews.co.uk
"cost of a new kitchen" 2026
intitle:"home improvement" "by" reporter Sheffield
"home improvement" newsletter
"home renovation" podcast guests
site:exampletrade.com author "kitchens"
```

| Way in | How | What it gives |
|---|---|---|
| Similar stories | Find three pieces like yours from the last six months | Writers who have already said yes to this kind of story |
| A rival's coverage | Search the rival's name in quotes with its own site left out, as in `"Rival Name" -site:rival.com` | Writers who cover businesses of this size |
| The study trail | Search the title of a well known study in the subject | Writers who use data |
| Who gets quoted | Search the trade body or a known expert's name | Writers who call outside sources |
| The outlet's own shelves | Topic pages, tag pages and author archives | Who is active now, sorted by date |
| Newsletter and podcast directories | Browse the category, then open the latest issue | Independent voices that search misses |

Try the subject in the words the public uses and in the words the trade uses. Each brings a different set.

## Step 3. Find the person
Open the pieces and note the byline. The right contact is the writer who covered the subject recently, not the editor in chief and not a general inbox.

| What you find | Use |
|---|---|
| A staff writer with several pieces on the subject | That writer |
| A freelance writer | The writer, for the idea. Note every outlet they write for, and never assume the last one will take it |
| An agency byline such as a news wire | The agency's own reporter. The outlet only republished it |
| A piece with no byline | The section editor on the staff page |
| Two names on one piece | The one whose other work is on the subject |
| A columnist | Only for opinion or a direct answer to a column |
| An editor who commissions but does not write | Right for a byline or a long feature. See `op-ed-and-bylines` |

## Step 4. Prove the fit
Read the person's last five pieces. Record up to three that touch the subject, with dates. When the newest relevant piece is more than six months old, put the row on hold, look once for a newer piece and drop the row if there is none. The check script in step 8 holds the same rows. Six months is a starting value. For a slow trade title you can pass a longer one with `--months` and say so in the report.

A row needs a yes on the first question and at least one more.

| Question | Evidence |
|---|---|
| Have they covered this subject in the last six months | A dated piece with its address |
| Do they use this kind of material | Their pieces cite studies, quote outside experts or cover businesses of this size |
| Do their readers match | The outlet's section, region or audience fits the reader you want |

| Result | Fit | Do |
|---|---|---|
| Yes to all three | Strong | Write the row in full |
| Yes to the first and one more | Good | Write the row and name the weak point |
| Yes to the first only | Weak | Keep only if the tier is short of names |
| No to the first | None | On hold while you look for a newer piece. Then drop it, or find the colleague who covers it now |

Read the pieces for what they argued, not only the subject. A writer who has just mocked surveys is a poor home for your survey.

## Step 5. Find the contact route
Use the route the person has made public. The author page, the outlet's staff page, the contact line in their bio or newsletter. Record where you found it and any stated preference such as email only or no phone calls.

If there is no public route, write none found. Then give the next best honest route, which is usually the section desk with the writer's name in the subject. Never fill the gap with a pattern such as first name dot last name.

## Step 6. Write the row
| Field | What goes in it |
|---|---|
| Outlet | Name and address |
| Tier | National, trade, regional, independent |
| Name and role | As printed on their own page |
| Beat | What they cover, in their words where possible |
| Evidence | Up to three recent relevant pieces with dates and addresses |
| Why this story | One line that ties your story to their recent work |
| Contact route | The public route and where you found it |
| Preference | Any stated pitching preference |
| Time zone | For send timing |
| History | Past contact and the result |
| Status | New, pitched, followed up, replied, covered, declined, do not contact |
| Verified | The date it was checked, or not verified |

A spreadsheet header with these fields is in `assets/media-list-template.csv`. Write dates as 2026-12-31.

**The why line is the hardest field and the most useful.** It should fail if you swap in another name.

| Weak | Better |
|---|---|
| Covers home improvement | Wrote in November about why refit quotes vary so much. Our job records show which part of the bill moved |
| Would love this story | Runs a monthly cost of living column that uses local figures. We have them for her postcode areas |
| Has a big audience | Asked readers in February what their refit cost. We can answer with 1,412 jobs |

## Step 7. Tier and trim
| Campaign | Names |
|---|---|
| A local story | 8 to 15 |
| A trade story | 15 to 30 |
| A national data story | 30 to 60, with regional cuts sent to regional names |
| An exclusive | One, then the rest if it is declined |

These are ideal sizes. Stop earlier when the next name would be weak. Ten well matched people beat a hundred loose ones. Order each tier by fit, then by how recent the evidence is. One contact per outlet per story, unless the sections are clearly separate and both are told.

## Step 8. Check the list
```
python scripts/list_check.py assets/sample-media-list.csv --today 2026-12-26
```

```
HOLD  Row 4  News Desk, Example Trade Weekly. 'News Desk' is a desk or a role, not a person. no evidence. not verified
NOTE  Row 4  News Desk, Example Trade Weekly. general inbox. the route has no source, so it may be a guess. why this story is empty or too thin to write a pitch from
HOLD  Row 5  Pat Example, Example Homes Letter. newest evidence is 318 days old, find a newer piece or drop the row
NOTE  Row 5  Pat Example, Example Homes Letter. last verified 118 days ago, open the pages again
NOTE  Same outlet on rows 2, 3

Tiers    regional 2, trade 1, independent 1
Result   2 of 4 rows can go to a human read, 2 on hold
```

The script measures dates, gaps and repeats. It opens no pages, so a tidy row about a person who left last week still passes. Use `python3` if `python` is not found.

**Then read it yourself.** Open the newest piece for every row that will be pitched first, and for one row in three of the rest. Work through `references/list-checks.md`, which has each check with its fault and its fix.

## Fix it, smallest first
1. **Minutes.** Correct spellings from the byline. Add dates, time zones and sources. Merge duplicates. Move requests to stop into the do not contact status.
2. **Small.** Rewrite thin why lines from the piece itself. Swap a desk address for the named writer.
3. **Medium.** Replace stale rows with whoever covers the beat now. Add a tier that is missing.
4. **Large.** Few people cover this subject at all. The story may be wrong for the press. Go back to `story-angles` before searching wider.
5. **Needs approval.** Contacting someone to ask whether they still cover the beat, and any paid data.

## Keep it alive
- Record every reply, every no and every request to stop on the day it comes.
- Check a row again before each new campaign. People change beats and outlets often.
- When a writer moves, keep the person and change the outlet. Find the successor for the old one and add them as a new row.
- A no to one story is not a request to stop. Write which one it was.
- Keep a do not contact list and check it before every send. A request to stop is permanent, and it covers the colleague who uses the same list.
- Delete personal details you no longer need. Rules on holding and using business contacts differ by country, and this is not legal advice.

## Done when
- Every row to be pitched has a named person, a dated piece that was opened and a public route with its source.
- No held row is left without a reason and a next step.
- Every why line names something specific the person published.
- The list was compared with the do not contact list, or the report says that it was not.
- The mix of tiers fits the case, and the count is what was found, not padded to a round number.
- The script was run last, after the final edit.

## Output format
The list is a table or a CSV file. Everything around it is short bullets.
1. The story and reader restated, with the case.
2. The list as a table in the row format, grouped by tier, strongest fit first.
3. A count by tier, how many rows are verified and the script's result line.
4. Rows dropped and why.
5. The first five to pitch, in order, with the reason.
6. Still open. What the person should check by hand before sending.

## Worked example
A made up kitchen firm in Sheffield with a study of its own job records. All names are examples.

| Outlet | Name and role | Evidence | Why this story | Fit |
|---|---|---|---|---|
| Example Evening News | Sam Example, consumer reporter | Two pieces since October on refit costs and builder shortages | Asked in November why quotes vary. The records show it is labour | Strong |
| Example Evening News | Jo Example, property reporter | One December piece on house prices | Covers what buyers face, and uses local figures | Good, held back because Sam is first |
| Example Homes Letter | Pat Example, writer | Newest relevant issue is from February | Asked readers what refits cost | On hold until a newer issue is found, dropped if there is none |

- **Dropped.** Example Trade Weekly's news desk. No named person covers kitchens there now.
- **First to pitch.** Sam, who gets the postcode breakdown.
- **Still open.** Pat's newest issues, and whether the owner has pitched either writer before.

## Hand off
| Next | Skill | Give it |
|---|---|---|
| Write the pitch | `journalist-pitch` | One row at a time, with the evidence and the why line |
| Shows and hosts | `podcast-guesting` | The podcast rows |
| No one covers this | `story-angles` | The subjects these writers did cover lately |
| Log the results | `pr-coverage-report` | Outlet, tier, name, date and result |

## Related skills
`journalist-pitch`, `story-angles`, `data-story-campaign`, `podcast-guesting`, `pr-coverage-report`, `digital-pr-strategy`.

## Limits
Say how each row was checked. Search results can be out of date, and a writer may have moved since their last piece. State that addresses were taken from public pages and were not tested.

The six month limit, the share of rows to open and the number of outlets to look at are starting values. Change them to fit your own results, and say so when you do.
