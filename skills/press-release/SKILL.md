---
name: press-release
description: Write a press release in the format journalists expect, with a factual headline, a dateline, the news in the first paragraph, a real approved quote, boilerplate and a media contact, plus a plain answer on whether a release is worth it and where to send it. Use when asked to write, edit or check a press release, news release or media release, for a press release template or format, to announce a product launch, funding, a new CEO or senior hire, a partnership or an event to the media, or whether to pay for a press release distribution service or newswire.
metadata:
  version: 1.0.0
---

# Press release

A press release is the official record of a piece of news. It is what a journalist checks facts against and what stays on the newsroom page for years. It rarely earns coverage by being sent out alone. This skill decides whether a release is worth writing, writes it in the standard shape, checks it with a script and says where it should go.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in five lines)
1. The news in one sentence. Who did what, when and where.
2. Why it matters to someone outside the company.
3. The facts and figures, each with its source.
4. Who is quoted, their role, and whether they have approved a quote.
5. The date it goes out and where it will be published.

## Step 1. Decide whether to write one
| Write a release when | Skip it when |
|---|---|
| There is real news with a date. A launch, a study, funding, a senior hire, a partnership, an event, a result | The news is a redesign, a small update or an opinion |
| Journalists, partners or investors need an official version to quote | A short pitch email would do the whole job |
| The newsroom page needs a record of it | Nobody outside the company would notice |
| A regulator or a stock exchange requires it | The aim is links. Releases do not earn them |

If it fails the test, say so and offer a pitch with `journalist-pitch` or a post for the company's own channels.

## Step 2. Write it in the standard shape
| Part | What goes in it | Limit |
|---|---|---|
| Release line | For immediate release, or the embargo date, time and time zone | One line |
| Headline | The news as a plain statement with an active verb. A number if there is one | 16 words, 110 characters |
| Subhead | One supporting fact. Leave it out if it only repeats | One line |
| Dateline and first paragraph | Place, date, then who did what, when, where and why it matters | 50 words |
| Second paragraph | The most important detail and figures | Short |
| Body | The remaining facts in falling order of importance. A journalist may cut from the bottom | Two to four short paragraphs |
| Quote | A named person adds a view, a reason or a plain piece of advice. Not a repeat of the facts | Two or three sentences |
| Second quote | A customer, partner or outside expert, only if it adds something | Optional |
| Practical details | Price, date, place, how to get it | One paragraph |
| Boilerplate | A paragraph headed About with what the company does, where, since when and its size | 60 words |
| Media contact | A named person with an email address and a phone number | One line |
| End mark | Three hash signs or the word ENDS | One line |

The release itself runs to 300 to 500 words, in the third person, in the past or present tense, with no adjectives the facts cannot support.

## Step 3. Get the quote right
- A quote comes from a real, named person who has approved the exact words in writing.
- If no approved quote exists, draft one and mark it `QUOTE NEEDS APPROVAL` in capitals so it cannot slip through.
- A good quote says something the person might actually say aloud. It gives a reason, a view or advice.
- Cut any quote that only says the speaker is excited, thrilled, delighted or proud.

## Step 4. Keep the links honest
One to three links, each shown as the brand name or the plain address. Google lists links with optimised anchor text in press releases distributed on other sites as link spam, and most wire services mark their links so they pass no ranking credit anyway. A release is for the news. Links come from the coverage a good story earns.

## Step 5. Check it
```
python scripts/release_check.py assets/sample-release.txt
```

```
PASS  Headline is 13 words and 83 characters.
PASS  Dateline found.
PASS  The first paragraph is 34 words.
PASS  The release runs to 271 words before the boilerplate.
PASS  2 quote(s) with a speaker.
PASS  Boilerplate found.
PASS  Media contact with a way to reach them.

Verdict  The format holds. Get the facts and the quote approved in writing.
```

The script reads a text or Markdown file and flags a long or shouting headline, a missing dateline, a slow first paragraph, a missing or empty quote, hype words, first person wording outside quotes, leftover placeholders, keyword link text, missing boilerplate and a missing contact. Use `python3` if `python` is not found. It checks the format. It cannot check the facts.

## Step 6. Choose where it goes
| Route | Use it for | What to expect |
|---|---|---|
| Your own newsroom page | Every release | The permanent record that journalists and search engines find |
| A direct pitch to matched journalists | Any release you want covered | The only route that reliably earns coverage. Write it with `journalist-pitch` and paste the release below the pitch or link to it |
| A paid newswire | Listed companies, regulated news, funding rounds, stories that need a wide formal record | Copies on aggregator sites. Few journalists and little editorial coverage from the wire alone |
| Free release sites | Rarely worth the time | Almost no readers |
| Local press and trade titles directly | Local and sector news | Often the fastest yes for a small business |

State the cost and the likely result before recommending a paid wire. Never promise pickups.

## Rules that matter
- Every fact and figure in the release has a source the company can show.
- Nothing is invented. Missing details are placeholders in square brackets, listed at the end.
- No superlatives without proof. First, only and biggest need evidence.
- The release never goes out without the person's approval of the text and each speaker's approval of their quote.
- An embargo is stated at the top with the date, time and time zone.

## Output format
1. The verdict on whether a release is the right tool.
2. Three headline options with the pick marked.
3. The release in a code block, ready to paste.
4. The check result, or "check not run" with the reason.
5. The approvals needed. Each quote, each figure, each named partner or customer.
6. The placeholders still to fill.
7. The distribution recommendation with the reason.

A full template and a filled example are in `references/release-template.md`. The filled example is also at `assets/sample-release.txt` so you can run the check on it.

## Related skills
`journalist-pitch`, `story-angles`, `press-page-media-kit`, `media-list-builder`, `link-policy-check`, `crisis-communications`.

## Limits
Say which facts were supplied and which are placeholders, that quotes are drafts until the speaker approves them, and that companies with legal disclosure duties need their own counsel to review a release.
