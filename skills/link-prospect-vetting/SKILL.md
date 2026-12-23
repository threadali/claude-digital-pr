---
name: link-prospect-vetting
description: Vet a website before you pitch it, write for it or pay it, with checks on topic fit, real traffic, who it links out to, authorship and how it sells links, ending in a pass, conditional or fail verdict with reasons. Use when asked whether a site is worth a backlink, to check a guest post site or a link seller, to review a list of link prospects or a vendor's site list, to spot a link farm or a PBN, or to judge the quality of a backlink or a referring domain.
metadata:
  version: 1.0.0
---

# Link prospect vetting

A link is only as good as the site it sits on. A site that sells links to anyone may have every link it gives ignored, whatever its authority score says. This skill checks a site the way a careful buyer would, before any outreach or payment, and returns a verdict you can defend.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in four lines)
1. The site or the list of sites to vet.
2. Your own subject and the country you sell in.
3. Why you are looking at it. Outreach, a guest article, a vendor's offer, a link you already have.
4. The data you have. A backlink or traffic tool, or only what can be seen on the site and in search.

Work with what is available. Mark a check "not checked" when the data is missing. Never fill in a traffic figure or an authority score from memory.

## Step 1. Look for automatic fails
Any one of these ends the review with a fail.

| Sign | How to see it |
|---|---|
| It links out to gambling, loans, pills or adult sites from articles on unrelated subjects | Run the scan below on three recent posts |
| Pages or sections that have nothing to do with the site, often in another language | Search `site:example.com casino` and similar words |
| It is not in the search index | Search `site:example.com`. Few or no results for a site that claims thousands of pages |
| A high authority score with almost no search traffic | The score has been inflated with links |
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

The longer checklist with what to open and what to search is in `references/checklist.md`.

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

## Rules that matter
- Vet before outreach, not after they reply.
- Judge each site on its own. A marketplace or a vendor's list is not vetted because the vendor says so.
- Do not recommend a disavow because a tool calls a link toxic. See `link-policy-check`.
- Never state a metric you did not see. Write "not checked".

## Output format
A table with one row per site.

| Site | Topic | Traffic | Links out | Authors | Selling | Automatic fail | Verdict | Reason in one line |
|---|---|---|---|---|---|---|---|---|

Then the scan output for each site where it ran, the checks marked not checked with what would fill them, and for a vendor's list a count of pass, conditional and fail.

## Related skills
`link-policy-check`, `link-outreach`, `link-earning-plan`, `journalist-requests`, `op-ed-and-bylines`, `pr-coverage-report`.

## Limits
Say which checks used real data and which were not checked, that traffic and authority figures are third party estimates, and that a verdict is a judgement about risk, not a prediction of what a search engine will do.
