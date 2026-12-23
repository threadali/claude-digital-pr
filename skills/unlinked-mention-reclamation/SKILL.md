---
name: unlinked-mention-reclamation
description: Turn brand mentions that carry no link into links, by finding pages that name the brand, checking each one for a link and how it is marked with a script, picking the ones worth asking and writing a short polite request. Use when asked about unlinked mentions, unlinked brand mentions, link reclamation, an article that mentions or quotes the business or its stat but does not link, getting credit or attribution for a statistic, chart, image or quote, or checking whether press coverage links back to the site.
metadata:
  version: 1.0.0
---

# Unlinked mention reclamation

When a writer has already named the business, the hard part is done. They know it, they found it worth mentioning and their readers may want the source. Asking for a link to that source is the easiest link request there is. This skill finds those mentions, checks each page with a script and writes the request.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in four lines)
1. The brand name and every way it is written, including product names and the founder's name.
2. The site's domain.
3. The pages most worth linking to. A study, a tool, a guide, the page for the product mentioned.
4. Any list of coverage already on hand.

## Step 1. Find the mentions
Search for the name while leaving out your own site and the big social sites.

```
"Brightside Kitchens" -site:example.com -site:facebook.com -site:linkedin.com -site:x.com
"Brightside Kitchens" study OR survey OR data
"38 percent" "kitchen" Sheffield -site:example.com
```

Other sources. Alerts on the brand name, the coverage list from a recent campaign, a reverse image search for charts and photos you made, and a search for the exact headline figure from a study. Run the searches again two to four weeks after any campaign.

## Step 2. Check every page with the script
```
python scripts/mention_check.py --brand "Brightside Kitchens" --domain example.com assets/sample-unlinked.html assets/sample-linked.html
```

```
Source                       Mentions  Links  Verdict
assets/sample-unlinked.html         1      0  Mention with no link. Worth a polite request.
                             Where     "A study by Brightside Kitchens found that the average refit in Sheffield now costs 38 percent more than in 2021."
assets/sample-linked.html           1      1  Linked and marked nofollow. Leave it. Never ask for that to change.

Pages checked 2. Worth a request 1. Already linked 1. Other 0.
```

The script takes web addresses or saved pages, one or many, or a text file of addresses with `--list`. Repeat `--brand` for other spellings. Add `--csv result.csv` to keep the full result with the sentence around each mention. Use `python3` if `python` is not found. It reads the page as delivered, so a page built in the browser by scripts can show no mention. Open those by hand.

## Step 3. Decide which to ask
| What the page shows | Do |
|---|---|
| A mention with no link, on a relevant page with real readers | Ask |
| A link that is marked nofollow or sponsored | Leave it. Never ask for that to change |
| A link to the wrong or an old address | Ask for the address to be corrected |
| A copy of an article published elsewhere | Ask the original publisher only |
| A critical or negative mention | Do not ask |
| A forum post, a comment or a social post | Skip |
| A site you would not want a link from | Skip. Check with `link-prospect-vetting` if unsure |
| Your chart or photo used with no credit | Ask for credit with a link to the source page |

Put the strongest outlets and the most recent pieces first. A request about a piece from last week is answered far more often than one about a piece from three years ago.

## Step 4. Choose the page to ask for
Ask for the page that makes their sentence checkable for their readers. The study when they quote the figure. The product page when they describe the product. The author's page when they quote a person. The home page only when nothing more specific fits. Never ask for a link to a sales page that has nothing to do with the mention.

## Step 5. Write the request
Under 90 words. Thank them, point to the exact sentence, give the address and say why it helps their readers. No pressure.

```
Subject: Source for the kitchen cost figure in your piece

Hi Sam,

Thank you for including our study in "Why kitchen quotes keep rising".

In the paragraph that begins "A study by Brightside Kitchens found", readers may want to see the method and the full figures. They are here:

https://www.example.com/research/kitchen-costs/

If you are able to add the link, it would help readers check the numbers. Either way, thank you for the coverage.

Alex Example
Brightside Kitchens
```

One follow up after a week, two lines long. Then stop.

## Step 6. Record the result
Add each page to the ledger in `pr-coverage-report` with its link type. A mention that stays unlinked is still logged as a mention. It still counts for how the brand is seen by readers, search engines and AI assistants.

## Rules that matter
- Never offer payment, a gift or a link in return. That turns a fair request into a paid or swapped link.
- Never ask for particular link wording.
- Never ask a writer to change a nofollow or sponsored mark.
- Accept a no, and accept silence after one follow up.
- Ask for corrections to facts separately and only when the fact is wrong.
- The person approves and sends every email. Nothing is sent for them.

## Output format
1. The searches used and how many pages each found.
2. The script result as a table, or the same checks done by hand where the script could not run.
3. The ask list in priority order with the page to request for each.
4. One request per page in a code block.
5. Pages skipped and why.
6. The ledger rows to add.

## Related skills
`pr-coverage-report`, `link-outreach`, `data-story-campaign`, `link-prospect-vetting`, `link-policy-check`.

## Limits
Say which pages were fetched and which could not be read, that search results miss some mentions, and that whether to add a link is the writer's choice.
