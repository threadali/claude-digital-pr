---
name: unlinked-mention-reclamation
description: Turn brand mentions that carry no link into links, by finding pages that name the brand, checking each one for a link and how it is marked with a script, picking the ones worth asking and writing a short polite request. Use when asked about unlinked mentions, unlinked brand mentions, link reclamation, an article that mentions or quotes the business or its stat but does not link, getting credit or attribution for a statistic, chart, image or quote, or checking whether press coverage links back to the site.
metadata:
  version: 1.0.0
---

# Unlinked mention reclamation

When a writer has already named the business, the hard part is done. They know it, they found it worth mentioning and their readers may want the source. Asking for a link to that source is the easiest link request there is. This skill finds those mentions, checks each page with a script and writes the request.

**Source.** The digital PR method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules
- **Go ahead without asking.** Searching, opening pages, running the script, sorting the list, writing the requests and the ledger rows.
- **Ask first.** Claiming ownership of a photo or chart, asking for a correction in the company's name, changing or redirecting a page on the company's site.
- **Never.** Send an email. Offer payment, a gift or a link in return. That turns a fair request into a paid or swapped link. Ask for particular link wording. Ask a writer to change a nofollow or sponsored mark. Say a page has no link when nobody opened it.
- **Accept a no,** and accept silence after one follow up.

## Where the facts come from
1. The page itself, opened today. It decides whether there is a mention and a link.
2. The script result, which points at pages to open.
3. Your own page, for the figure or the name they used.
4. Alerts, a coverage list or a backlink export, as leads with their dates.

When the script and the page in a browser differ, the browser wins. Write down the difference.

## Pick the case
| Case | Start with | What changes |
|---|---|---|
| After a campaign | The coverage list, then searches for the headline figure | Ask within days. The piece is fresh in the writer's mind |
| First sweep for a business | Every spelling of the name, newest first | Expect old pages. Sort hard and ask only the best |
| A figure or study that is quoted widely | The figure with its subject | Many will credit the wrong source |
| A chart, photo or map | Reverse image search | Ownership comes first. A credit is the request |
| An expert who is often quoted | The person's name | Ask for their page, not the home page |
| After a change of name or domain | The old name and the old domain | Redirects first, then emails |
| Partners, suppliers, events | A list from the people who run those relationships | A colleague asks, not a stranger |
| One page, one question | The script on that page | Answer it and stop |

## Before you start (restate in four lines)
1. The brand name and every way it is written, including product names and the founder's name.
2. The site's domain.
3. The pages most worth linking to. A study, a tool, a guide, the page for the product mentioned.
4. Any list of coverage already on hand.

## Confirm only when the answer changes the work
| Question | Recommended | If there is no answer |
|---|---|---|
| Does the business own the image in question | Show where it was made | Leave image requests out |
| Has anyone already written to these outlets | Mark them on the list | Search the log, then list it as open |
| Was any of the coverage paid for or gifted | Mark it and leave it out | Ask before sending, since it changes what may be requested |

## Step 1. Find the mentions
Search for the name while leaving out your own site and the big social sites.

```
"Brightside Kitchens" -site:example.com -site:facebook.com -site:linkedin.com -site:x.com
"Brightside Kitchens" study OR survey OR data
"38 percent" "kitchen" Sheffield -site:example.com
"Dana Example" kitchen OR joiner -site:example.com
"example.com" -site:example.com
```

The last one finds pages that print the address as plain text with no link.

Other sources. Alerts on the brand name, the coverage list from a recent campaign, a reverse image search for charts and photos you made, and a search for the exact headline figure from a study. Run the searches again two to four weeks after any campaign.

**Make the searches work harder.**
- Write the figure each way it could be printed. 38 percent, 38%, 38 per cent, more than a third.
- Search the odd phrase in your study title or your expert's quote. Few other pages will hold it.
- Search one country or one outlet at a time when a common name returns noise.
- Keep a text file with one address on each line. The script reads it with `--list`.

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

The script takes web addresses or saved pages, one or many, or a text file of addresses with `--list`. Repeat `--brand` for other spellings. Add `--csv result.csv` to keep the full result with the sentence around each mention. Use `python3` if `python` is not found.

**What the script cannot see.** Open the page by hand in these cases.

| It says | It may be | Do |
|---|---|---|
| No mention found | A page built in the browser by scripts, a name spelled another way, or a name only inside an image | Open it. Save the finished page from the browser and run the script on the file |
| Could not read | The site blocks scripts or needs a login | Open it in a browser. Do not retry again and again |
| Mention with no link | A link through a shortener or a tracking address that ends at your site | Click the links near the name |
| Mention with no link | A link to your old or second domain | Run it again with that domain |
| Mention with no link | A comment, a menu or a related stories box | Read the sentence it prints |
| Linked | A link to the home page while the figure's page exists | Leave it, unless the link is broken or wrong |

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
| An outlet that never links out | Skip, and log the mention |
| Your figure credited to someone else | Point to the original, with its date |

**Order the asks.** Weigh these together and send first where the reason to link is strongest.
1. It was published in the last month or so.
2. It uses your figure, chart or quote, not only your name.
3. Its other pieces link out to sources.
4. Someone at the business knows the writer.
5. A link would send readers you want.

A recent piece that uses your figure, chart or quote goes first. The link helps its readers, and the writer still remembers the piece and may still be able to edit it. An old page that only names you is logged and left, unless it is easy to ask or its readers matter to you. Write the deciding reason beside each page.

## Step 4. Choose the page to ask for
Ask for the page that makes their sentence checkable for their readers.

| They mention | Ask for |
|---|---|
| A figure | The study, with that figure in view |
| A product | The page that describes it |
| A person | The author or expert page |
| A chart or photo | The page where it was first published |
| The firm in passing | The about page, or the home page when nothing fits better |

Never ask for a link to a sales page that has nothing to do with the mention. If the right page does not exist, build it before writing. One paragraph with the figure, the sample and the date is enough to start.

## Step 5. Write the request
Under 90 words. Thank them, point to the exact sentence, give the address and say why it helps their readers. No pressure. `references/request-templates.md` has a version for figures, experts, images, old addresses and second hand figures.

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

One follow up after a week, two lines long. Then stop. Work through `references/mention-checks.md` before anything is approved.

| They answer | Do |
|---|---|
| Added | Thank them, open the page, log the link type |
| Our policy is not to link | Thank them and mark the outlet, so nobody asks again |
| Added to the home page instead | Accept it |
| We can do that for a fee | Say no politely. See `link-policy-check` |
| Send me the data | Send it at once. This is worth more than the link |
| I have left the outlet | Ask who looks after the page now |

### When the mention is wrong
| The fault | Do |
|---|---|
| A wrong figure, name or date | Send a correction alone, with the evidence. Do not ask for a link in the same email |
| Your own page was wrong when they wrote | Say so, give the right figure and add a dated note to your page |
| An opinion you dislike | Leave it |
| They mean another company | Tell them, kindly |

## Step 6. Record the result
Add each page to the ledger in `pr-coverage-report` with its link type. A mention that stays unlinked is still logged as a mention. It still counts for how the brand is seen by readers, search engines and AI assistants.

## Fix it, smallest first
1. **Minutes.** Redirect your own dead addresses. This can bring links back with no email at all. Needs approval from whoever runs the site.
2. **Small.** Ask the writers of last month's pieces.
3. **Medium.** Publish the missing source page, then ask those who quoted it.
4. **Large.** Stop the leak. Put the address of the source page in every release, pitch and chart, so the next writer has it before they publish.

## Done when
- Every page on the ask list was opened in a browser and the sentence is quoted.
- The page asked for holds the figure, person or image they mention.
- No request goes to a critical piece, a paid piece, a copied piece or a link that is already there.
- Every stop line in `references/mention-checks.md` is ticked.
- Skipped pages are listed with the reason, and all mentions are in the ledger.
- The person approves and sends every email. Nothing was sent.

## Output format
The script result, ask list and ledger rows are tables. Requests are code blocks. The rest is short bullets.
1. The searches used and how many pages each found.
2. The script result as a table, or the same checks done by hand where the script could not run.
3. The ask list in priority order with the page to request for each.
4. One request per page in a code block.
5. Pages skipped and why.
6. The ledger rows to add.

## Worked example
A made up sweep for Brightside Kitchens, three weeks after its cost study.

| Page | What it shows | Why this place | Decision |
|---|---|---|---|
| Example Evening News, "Why kitchen quotes keep rising" | Quotes 38 percent, names the firm, no link | First. Recent, uses the figure, and Sam is known to the firm | Ask Sam for the study page |
| Example Homes Letter | Uses the postcode chart with no credit | Second. It uses the firm's own chart | Ask for a credit and the source page |
| Example Money Site | Gives 38 percent and credits the Evening News | Third. It uses the figure and credits someone else | Point to the original study |
| Example Trade Weekly | Links to the study, marked nofollow | | Leave it. Thank them |
| Example Opinion Blog | Says the sample is too small | | No request. The method page gets a clearer note on the sample |
| A site that copies the Evening News | Same text, later date | | Skip |

Three requests from six pages. The other three still go in the ledger.

## Hand off
| Next | Skill | Give it |
|---|---|---|
| Log every mention | `pr-coverage-report` | Address, date, link type, status |
| Lost or broken links with no mention | `link-outreach` | The old address and the new one |
| A critical piece that spreads | `crisis-communications` | The piece and what is true in it |
| A writer who used your work | `media-list-builder` | Name, outlet and the piece |

## Related skills
`pr-coverage-report`, `link-outreach`, `data-story-campaign`, `link-prospect-vetting`, `link-policy-check`.

## Limits
Say which pages were fetched and which could not be read, that search results miss some mentions, and that whether to add a link is the writer's choice.
