---
name: link-prospect-vetting
description: Vet a website before you pitch it, write for it or pay it, with checks on topic fit, real traffic, who it links out to, authorship and how it sells links, ending in a pass, conditional or fail verdict with reasons. Use when asked whether a site is worth a backlink, to check a guest post site or a link seller, to review a list of link prospects or a vendor's site list, to spot a link farm or a PBN, or to judge the quality of a backlink or a referring domain.
metadata:
  version: 1.0.0
---

# Link prospect vetting

A link is only as good as the site it sits on. A site that sells links to anyone may have every link it gives ignored, whatever its authority score says. This skill checks a site the way a careful buyer would, before any outreach or payment, and returns a verdict you can defend.

**Source.** The digital PR method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules
- **Go ahead without asking.** Opening public pages, searching, running the scan on a few articles for each site, writing the verdicts.
- **Ask first.** Contacting the site, asking a seller for prices, spending credits in a paid tool, removing a site from a list the person built.
- **Never.** Buy or agree a placement. Submit a form to see what happens. State a traffic figure, a score or an owner's name you did not see. Accuse a named site of fraud in writing. Say what was observed instead, such as three articles link to a casino.

## Where the facts come from
1. The site itself, opened today. Quote the page and its address.
2. Search results for the site, opened today.
3. A traffic or backlink tool the person has, with the tool's name and the date.
4. The seller's or site owner's own words, treated as a claim to test.

A screenshot from a seller is a claim, not a measurement. When two tools disagree, report both figures and the gap. Do not choose the one that suits the answer.

## Pick the case
| Case | What changes |
|---|---|
| Outreach target, nothing paid | Fit and editorial life matter most. Low traffic is acceptable when the readers are right |
| Guest article | Read three guest pieces already on the site. They show the company your article will keep |
| Paid placement or a seller's offer | Vet the page and section where it will sit, not only the home page. The link is marked sponsored |
| A list from a seller | Triage first, then look for the pattern across the list. See below |
| A link you already have | The question is whether to do anything. Usually the answer is nothing |
| A trade, local, club, school or public body site | Judge on identity and local or trade fit. Check that the page is real and not a hijacked corner |
| Newsletter, podcast or creator site | Judge the audience, archive and sponsors. Search traffic says little |
| Your own market is another country or language | Have a reader of that language check two articles before a pass |

## Before you start (restate in four lines)
1. The site or the list of sites to vet.
2. Your own subject and the country you sell in.
3. Why you are looking at it. Outreach, a guest article, a vendor's offer, a link you already have.
4. The data you have. A backlink or traffic tool, or only what can be seen on the site and in search.

Work with what is available. Mark a check "not checked" when the data is missing. Never fill in a traffic figure or an authority score from memory.

## Confirm only when the answer changes the work
| Question | Recommended | If there is no answer |
|---|---|---|
| Is money, product or a swap involved | They must say | Treat a seller's offer as paid and an outreach target as unpaid |
| Which page will carry the link | A new or existing article on your subject | Vet the section it would most likely sit in |
| Which country must the readers be in | Where you sell | Use the country of the person's site |

## A long list, in three passes
1. **Clean it.** One row per domain. Merge subdomains and duplicates. Take out your own sites, competitors and anyone who asked not to be contacted.
2. **One minute each.** Home page, three newest headlines, and a search of the site for the unrelated words in Step 1. Fail what fails and write the reason.
3. **Full checks** on what is left, starting with the best topic fit.

For a seller's list, compare the rows with each other as well. The same theme, the same about page wording, the same authors, the same write for us page or the same tracking code across several sites suggests one owner. Say how many share the sign and list them. A shared host or a popular theme by itself proves nothing.

## Step 1. Look for automatic fails
Any one of these ends the review with a fail.

| Sign | How to see it |
|---|---|
| It links out to gambling, loans, pills or adult sites from articles on unrelated subjects | Run the scan below on three recent posts |
| Pages or sections that have nothing to do with the site, often in another language | Search `site:example.com casino` and similar words |
| It is not in the search index | Search `site:example.com`. Few or no results for a site that claims thousands of pages |
| A high authority score with almost no search traffic, and nothing that explains it | The score may rest on bought links. A narrow trade or a market the tool covers badly is an explanation, so look for one first |
| Every article is by Admin, Team or a name with no history, at dozens a day | Open the author pages |
| It shows search engines one thing and visitors another | The cached or fetched text differs from the page you see |
| It does not appear at the top for its own name | Search the brand name |

## Step 2. Scan who it links out to
The sites a page links to tell you more than any score.

```
python scripts/outbound_scan.py assets/sample-link-seller.html --site trends.example
```

```
assets/sample-link-seller.html
  Words on the page          80
  Links to other sites       4 to 4 domains (social links left out)
  How they are marked        3 followed, 1 nofollow
  Links per 1,000 words      50.0
  Risky link                 example.net  "the best online casino"  followed
  Risky link                 example.org  "fast payday loans"  followed
  Risky link                 shop.example.edu  "premium cbd oil"  followed
  FLAG  3 link(s) to gambling, loans, pills or similar (casino, cbd, payday).
  NOTE  The page advertises paid or guest posts (write for us, sponsored post, advertise with us).
  Verdict                    Likely sells links. Fail unless three other recent posts are clean.
  Most linked                example.net (1), example.org (1), shop.example.edu (1), example.com (1)
```

Give it the addresses of three or four recent articles, not the home page. Use `--site` with the site's domain when scanning a saved file. Use `python3` if `python` is not found. The scan reads one page at a time and looks for obvious signs. A clean result is not a pass. It is one check among several.

## Step 3. Run the main checks
| Check | Strong | Acceptable | Weak |
|---|---|---|---|
| Topic | The site is about your subject | Your subject is one of its regular sections | It covers everything |
| Search traffic | Steady or growing for a year | Flat | Falling hard, or none |
| People look for it by name | Clear searches for the brand | Some | None |
| Who it links to | Sources relevant to each article | Mixed but sensible | Unrelated commercial sites |
| Authors | Named people with a history elsewhere | Named staff | No names |
| How it sells | No price list. Sponsored content is labelled | A labelled sponsored option | A public price list for followed links |
| Country | Most readers are in your market | Some | Almost none |
| Content | Written for readers, updated, original | Uneven | Thin, spun or mass produced |

### Read it yourself
The scan and the tools point. They do not decide. For every site that reaches this step, read one recent article in full and look at two more. Ask who it was written for, what it would lose if the links were taken out, and whether the author seems to know the subject. Quote the sentence around any suspicious link. `references/checklist.md` has every check as a line to tick, with the fault and what to do.

## Step 4. Sanity check the numbers
Use scores as a filter, never as a reason.

- A site should clear a modest authority floor in whatever tool you use and also show real search traffic, searches for its own name and mentions on other sites. A score alone never qualifies a site.
- As a starting guide from our own reviews, be wary of a domain rating above 50 with under 500 visits a month from search, and of two tools that disagree about authority by more than 25 points.
- Topic share is a strong signal. When more than about 30 percent of the searches a site ranks for sit in your subject, it is dedicated. Under 10 percent, it is diluted.
- These are working numbers, not rules from Google. Say so when you use them.

Relax the floors with a stated reason. A narrow trade publication has little traffic and can still be the best link in the industry. A local site is judged on local fit. A university, a government body or a well known institution is accepted on identity, after checking the page is real and not a hijacked corner of the site.

## Step 5. Give the verdict
| Verdict | When | What it allows |
|---|---|---|
| Pass | No automatic fail and mostly strong | Outreach and editorial contributions |
| Conditional | No automatic fail, some weak checks, or a relaxed floor | Proceed with the condition written down. Often a sponsored mark on anything paid |
| Fail | Any automatic fail, or mostly weak | No outreach, no payment. If a link already exists, leave it alone unless there is a manual action |

A site listed on a link marketplace is not an automatic fail, but treat any placement bought there as paid. The link is marked `rel="sponsored"`. See `link-policy-check`.

### Order the passes
When several sites pass, rank them. Give 2 for strong, 1 for acceptable and 0 for weak on each of the eight checks in Step 3, 16 at most, and leave out checks marked not checked, showing the score as points out of the points available. The score orders the list. It never overturns an automatic fail and never replaces the reason.

## Step 6. Say what to do with each result
Smallest action first.

| Result | Action |
|---|---|
| Pass | Record the page type that fits, the named editor and one recent article to mention. Send the row to `link-outreach` or `journalist-pitch` |
| Conditional, missing data | Name the one check that would settle it and who has the tool |
| Conditional, good site that sells labelled space | Treat it as advertising. Judge it on readers and price, and have the link marked sponsored |
| Conditional, one weak section | Agree in writing that the piece will not sit in that section, and check when it goes live |
| Conditional, thin author pages | Ask who will edit the piece. A real name and a real reply settles most doubts |
| Fail, not contacted yet | Drop the row and keep the reason, so nobody adds it back |
| Fail, already in talks | A short polite no. Do not lecture the owner |
| Fail, already linking to you, not paid | Leave it alone |
| Fail, already linking to you, paid for | Ask for the sponsored mark or removal, and record it. See `link-policy-check` |

Questions for a seller, how to read the answers and two short messages are in `references/seller-questions.md`.

**Needs approval.** Any payment, any request to remove a link, and any verdict about a named site that will be shared outside the team.

### Check again when the link goes live
1. The page is the one agreed, in the section agreed.
2. The link goes to the right address and is marked as agreed.
3. The link text is the brand or plain words.
4. A paid piece is labelled where a reader sees it.
5. The page can be found from the site's own navigation, and it is not blocked from search.
6. Look again after about a month, in case the link was changed or removed once the invoice was paid.

## Done when
- Every site has a verdict, a reason in one line and the date.
- Every fail names the page and the words that caused it.
- Every figure names its tool and date, or says not checked.
- Three articles were opened for each pass, and one was read to the end.
- Paid placements are marked as paid in the table whatever the verdict.
- One pass and one fail, chosen at random, were opened again and still hold.

## Rules that matter
- Vet before outreach, not after they reply.
- Judge each site on its own. A marketplace or a vendor's list is not vetted because the vendor says so.
- Do not recommend a disavow because a tool calls a link toxic. See `link-policy-check`.
- Never state a metric you did not see. Write "not checked".

## Output format
The site table is a data table. The notes are short bullets.
1. Counts first. Pass, conditional and fail, and how many checks had no data.
2. The table, best first, one row per site.

| Site | Topic | Traffic | Links out | Authors | Selling | Automatic fail | Verdict | Reason in one line |
|---|---|---|---|---|---|---|---|---|

3. The scan output for each site where it ran.
4. Evidence for every fail and conditional. The page address and the exact words seen.
5. For a seller's list, the pattern across the sites.
6. Actions, smallest first, with who does each.
7. Still open. The checks marked not checked, with what would fill them.

## Worked example
Made up sites, checked for an accounting firm in Bristol. Tool figures are as supplied in the brief.

| Site | Topic | Traffic | Links out | Authors | Selling | Automatic fail | Verdict | Reason in one line |
|---|---|---|---|---|---|---|---|---|
| freelancedesk.example | Money and contracts for freelancers | 9,000 a month, steady | Official guidance and software makers | Two named, both publish elsewhere | Labelled partner posts | None | Pass, 15 of 16 | Its readers are the firm's clients |
| bristolmakers.example | A local makers' club | Not checked | Members and suppliers | The club secretary | Nothing for sale | None | Conditional | Right town and real people. Agree which page fits first |
| trendhub.example | Everything | 300 a month | A casino, a payday lender | Admin | Public price list | Links to a casino and a payday lender | Fail | "the best online casino" sits in an article about garden sheds |

Action. Pitch the first, write to the second with a talk for its members, drop the third and keep the reason.

## Hand off
| Next | Skill | Give it |
|---|---|---|
| Write to the ones that pass | `link-outreach` | The passes with the page, the editor and the reason |
| Place an article | `op-ed-and-bylines` | The site, its recent guest pieces and any rules it publishes |
| Paid, swapped or gifted | `link-policy-check` | What changes hands and how the link is marked |
| Log what goes live | `pr-coverage-report` | Address, link type, link text and cost |

## Related skills
`link-policy-check`, `link-outreach`, `link-earning-plan`, `journalist-requests`, `op-ed-and-bylines`, `pr-coverage-report`.

## Limits
Say which checks used real data and which were not checked, that traffic and authority figures are third party estimates, and that a verdict is a judgement about risk, not a prediction of what a search engine will do.

The working numbers, the ranking points and the one month recheck are starting values. Change them to fit your own results, and say so when you do.
