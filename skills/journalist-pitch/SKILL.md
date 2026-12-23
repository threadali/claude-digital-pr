---
name: journalist-pitch
description: Write a media pitch email a journalist can use, under 200 words, with a subject line that reads like their headline, the finding first, the proof, one clear ask and a single follow up that adds something new. Use when asked to write or review a media pitch, a pitch email to a journalist, reporter or editor, a PR email, a subject line for a pitch, an exclusive or embargo offer, or a follow up to a pitch that got no reply. Not for sales emails to prospects.
metadata:
  version: 1.0.0
---

# Journalist pitch

A journalist decides in seconds. The subject line has to sound like a story, the first lines have to carry the finding, and the email has to hold everything needed to start writing. This skill writes that email, checks it with a script and writes the one follow up.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in five lines)
1. The story in one sentence, with its strongest number.
2. The journalist. Name, outlet, beat and one recent piece of theirs that this connects to.
3. The proof. Where the data and method live, who can be quoted.
4. The ask. An interview, the full data, an exclusive, a comment for a piece in progress.
5. Timing. Any embargo, launch date or deadline.

If there is no recent piece by this journalist to point at, say so and send the person to `media-list-builder`. Do not invent one.

## The parts of the pitch
| Part | Its job | Limit |
|---|---|---|
| Subject | The story as a headline, with the number | 10 words, 70 characters |
| Why you | One line that ties the story to something they wrote | One sentence, true and specific |
| The finding | The main fact with its figure | One sentence |
| Support | One more surprising fact, or the cause | One or two sentences |
| Their cut | The slice that fits their readers. A region, a sector, an age group | One sentence |
| Proof | Sample, dates, method in a line, and one link to the page | One line |
| A person | Who can talk, their role, when they are free | One line |
| The ask | What you are offering, as a question | One line |
| Sign off | Name, role, company, phone | Three lines |

The whole email stays under 200 words. Shorter is better.

## What journalists say they want
In the Muck Rack State of Journalism 2025 survey most journalists wanted pitches by email, under 200 words, before noon, and half said one follow up is fine when it comes three to seven days later. The top reasons for deleting a pitch were that it was not relevant to them, that it read like an advert and that it looked like a mass email. The figures and their source are in `references/what-journalists-want.md`. Check the current edition before quoting them.

## The method
1. **Write three subject lines.** Each one is a headline the outlet could print. Pick the plainest.
2. **Write the why you line** from a real recent piece. Name what it covered. No flattery.
3. **Lead with the finding.** The number goes in the first two sentences.
4. **Add their cut** when the data has one. A regional writer wants the regional figure.
5. **Give the proof in one line** with one link. No attachments on a first email.
6. **Offer a person and make the ask.**
7. **Run the check.**
8. **Write the follow up** now, to send only if there is no reply.
9. **Add the send notes.** Morning in the journalist's time zone, Tuesday to Thursday for planned stories, straight away for news.

## Check it before it goes
```
python scripts/pitch_check.py assets/sample-pitch.txt
```

```
PASS  Length is 123 words. The limit for this kind is 200.
PASS  Subject is 9 words and 52 characters.
PASS  1 link(s) to supporting material.
PASS  A figure appears in the opening lines.
PASS  A clear ask or offer is present.

Verdict  Ready for a human read. Check the facts and the name, then send.
```

The script reads a plain text file whose first line is the subject. It flags length, hype words, filler openers, mass email greetings, leftover placeholders, requests for a link, offers of payment, attachments and a missing figure or ask. Use `--kind followup` for a follow up. Use `python3` if `python` is not found. A pass means the shape is right. It cannot tell whether the facts are true or the journalist is the right one.

## Exclusive or embargo
| Offer | Use it when | Wording rule |
|---|---|---|
| Exclusive | One outlet matters far more than the rest and the story is strong enough for them to want it alone | Say exclusive in the subject, name the date you need an answer by, and offer it to one outlet at a time |
| Embargo | The story has a fixed release time and journalists need time to prepare | State the date, time and time zone at the top. Send only to people who have agreed to embargoes before or ask first |
| Neither | Most stories | Send to the matched list on the same morning |

Never offer the same exclusive to two outlets. If the first says no or does not answer by your date, tell them you are moving on, then offer it elsewhere.

## The follow up
One follow up, three to seven days after the first email, under 100 words. It must add something new. A regional figure, a fresh stat, a new time the expert is free, a chart. Reply in the same thread. If there is still no answer, stop. Silence is a no for this story, not for the next one.

## Never in a pitch
- A request for a link, or any mention of followed links.
- An attachment on the first email.
- A subject that starts with Re or Fwd when there was no earlier email.
- Words such as revolutionary, innovative, leading or excited.
- The same text sent to a list with only the name changed.
- A claim of friendship or of having loved their work when you have not read it.
- A figure, quote or customer that is not real and approved.

## Output format
1. Three subject line options with the pick marked.
2. The pitch in a code block, ready to paste.
3. The word count and the result of the check, or "check not run" with the reason.
4. The follow up in a code block.
5. Send notes. Who, when, time zone.
6. Anything not verified. The recent piece, a figure, a quote approval.

## Worked example
A made up business and journalist. The story came from `story-angles` and the page from `data-story-campaign`.

```
Subject: Sheffield kitchen prices up 38 percent in five years

Hi Sam,

Your piece on refit costs last month asked why quotes vary so much. We have numbers that may help with a follow up.

A new kitchen in Sheffield now costs 38 percent more than in 2021, based on 1,412 completed jobs. Labour rose faster than materials, and one job in three ran over because of pipework nobody could see before the old units came out.

The figures split by postcode area, so I can send the breakdown for the areas you cover.

Method, charts and the yearly averages are here: https://www.example.com/research/kitchen-costs/

Dana Example, who founded the firm and trained as a joiner, can talk today or tomorrow.

Would the postcode breakdown be useful?

Alex Example
Brightside Kitchens
0114 496 0000
```

The follow up, five days later.

```
Subject: Re: Sheffield kitchen prices up 38 percent in five years

Hi Sam,

One addition to the kitchen cost data. The S10 and S11 postcodes saw the steepest rise at 51 percent, mostly labour. The table for every postcode area is now on the page.

Dana is free Thursday morning if a comment helps.

Alex
```

More layouts for expert comment, exclusives, embargoes and local angles are in `references/pitch-templates.md`.

## Related skills
`media-list-builder`, `story-angles`, `data-story-campaign`, `press-release`, `newsjacking`, `journalist-requests`, `media-interview-prep`.

## Limits
Say that the pitch is a draft for the person to send, which facts and which recent piece were not verified, and that no pitch guarantees a reply.
