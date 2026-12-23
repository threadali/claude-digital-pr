---
name: link-outreach
description: Write link outreach emails that get replies, one tactic at a time, for broken links, resource pages, best of lists, partner and supplier pages, lost links and guest article pitches, with a qualified prospect list, a tracker and a follow up limit. Use when asked for a link building outreach email or template, broken link building, resource page link building, a guest post pitch, how to ask a site for a link, how to get listed on a best of or alternatives page, or to recover lost backlinks. Not for sales emails to customers.
metadata:
  version: 1.0.0
---

# Link outreach

A link request works when it helps the person who owns the page. They have a dead link, a gap in a list or a reader who needs something you have. This skill finds those pages, checks each one is worth asking, and writes a short email about their page with one ask.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in four lines)
1. The page you want linked and why a reader would find it useful.
2. The tactic, or the plan from `link-earning-plan` that chose it.
3. The prospect pages on hand, or the subject to search for.
4. Who sends the emails and from which address.

## Step 1. Find prospects by tactic
| Tactic | The page you are looking for | What you offer | The ask |
|---|---|---|---|
| Broken link replacement | A page that links to a resource that no longer loads | Your working resource that covers the same thing | Swap the dead link, or add yours |
| Resource page | A curated list of tools or guides on your subject | A resource that fills a gap in the list | Consider adding it |
| Best of and alternatives lists | An article that ranks or compares products like yours | Access, facts and a reason you belong | An honest evaluation for the next update |
| Partner, supplier and customer pages | A partner's page that lists who they work with | A logo, a line of text, a testimonial | Add the business to the list |
| Lost links | A page that used to link to you and now points at a dead address or dropped the link | The new address | Update the link |
| Guest article | A real publication that takes outside writers | An article idea for their readers | Permission to write it. See `op-ed-and-bylines` |

Searches that find these pages. Swap in the real subject.

```
"kitchen planning" intitle:resources
"kitchen planning" inurl:links
"useful links" "home improvement"
"best kitchen fitters" Sheffield
"alternatives to" "product name"
"our partners" OR "our suppliers" "kitchens"
"kitchen planning guide" "page not found"
```

For lost links, start with your own site. List addresses that return an error and still have links pointing at them, redirect each one to the closest live page, and then ask the biggest linking sites to update.

## Step 2. Qualify every prospect
A prospect goes on the list only when all four are yes.

| Check | Yes when |
|---|---|
| Fit | The page's readers would plausibly want your page |
| Real | The site has its own audience and editorial standards. Run `link-prospect-vetting` on any site you do not know |
| Reachable | A named person owns or edits the page |
| Useful | The link would point at a page that needs it, or the page is one AI answers quote |

## Step 3. Write the email
| Rule | Why |
|---|---|
| Under 120 words | It is read on a phone between other things |
| About their page | Name the page and the exact spot. The dead link, the missing item |
| One ask | Two asks get no answer |
| A plain subject | It says what the email is about |
| No offer of money, gifts or a link back | Any of these turns it into a paid or swapped link |
| No request for particular link wording | The wording is theirs to choose |
| A real name and role | People answer people |

Templates for each tactic are in `references/outreach-templates.md`. Check a draft with the script from the `journalist-pitch` skill, run from that skill's folder.

```
python scripts/pitch_check.py request.txt --kind link
```

## Step 4. Follow up once
One follow up, five to seven working days later, two or three lines, in the same thread. If there is no answer, stop. A no is recorded and that person is not asked again for this page.

## Step 5. Track it
| Column | Content |
|---|---|
| Prospect page | The exact address |
| Tactic | From the table above |
| Target page | Your page |
| Contact | Name, role, route |
| Vetting | Pass or conditional, with the date |
| Sent, followed up | Dates |
| Status | Qualified, contacted, replied, placed, declined, no answer |
| Live link | The address where the link appears |
| Link type | Followed, nofollow, sponsored |
| Notes | What they said |

When a link goes live, confirm it with the script in `unlinked-mention-reclamation` and add it to the ledger in `pr-coverage-report`.

## What a healthy funnel looks like
Reply rates vary widely with the tactic and the quality of the list. Partner and lost link requests are answered most often because the person already knows you. Cold requests to resource pages and lists are answered far less. Judge the list by placements per hour of work, and cut a tactic that earns nothing after 30 well matched emails.

## Rules that matter
- Emails are drafted for the person to approve and send. Nothing is sent for them.
- Never offer payment, a product, a discount or a link in return for an editorial link. If the site asks for a fee, it is a paid placement. Stop and use `link-policy-check`.
- Never claim to be a reader or a fan when you are not.
- Never send one text to a list with only the name changed.
- Never place a link on a site without the owner's permission.
- Honour every request to stop.

## Output format
1. The tactic and why it suits this page.
2. The prospect table with the four checks, and "not verified" where you could not open the page.
3. One email per prospect type in a code block, with the word count.
4. The follow up in a code block.
5. The tracker header ready to paste into a spreadsheet.
6. What the person must check by hand before sending.

## Worked example
A made up case. A council page of advice for homeowners links to a kitchen planning guide that now returns an error. Brightside Kitchens has a planning guide of its own.

```
Subject: A dead link on your home improvement advice page

Hi Priya,

On your home improvement advice page, the link "Planning a new kitchen" under Useful guides now leads to an error page. The site it pointed to has closed.

We publish a free planning guide that covers the same ground, with a budget sheet and a checklist for dealing with fitters. It carries no sales pitch.

https://www.example.com/guides/planning-a-kitchen/

If it suits your readers, it could replace the dead link. Either way, I thought you would want to know about the error.

Alex Example
Brightside Kitchens, Sheffield
```

It names the page and the exact link, offers a like for like replacement, asks once and gives the reader a reason to act even if the answer is no. It is under 100 words.

## Related skills
`link-earning-plan`, `link-prospect-vetting`, `unlinked-mention-reclamation`, `link-policy-check`, `op-ed-and-bylines`, `pr-coverage-report`.

## Limits
Say which prospect pages you opened and which you did not, that contact details came from public pages and were not tested, and that no email guarantees a link.
