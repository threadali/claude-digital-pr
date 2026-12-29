---
name: journalist-pitch
description: Write a media pitch email a journalist can use, under 200 words, with a subject line that reads like their headline, the finding first, the proof, one clear ask and a single follow up that adds something new. Use when asked to write or review a media pitch, a pitch email to a journalist, reporter or editor, a PR email, a subject line for a pitch, an exclusive or embargo offer, or a follow up to a pitch that got no reply. Not for sales emails to prospects.
metadata:
  version: 1.0.0
---

# Journalist pitch

A journalist decides in seconds. The subject line has to sound like a story, the first lines have to carry the finding, and the email has to hold everything needed to start writing. This skill writes that email, checks it with a script and writes the one follow up.

**Source.** The digital PR method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Ground rules
- **Go ahead without asking.** Drafting, trimming, rewriting, three subject lines, running the check, writing the follow up for later.
- **Ask first.** Naming a customer, releasing an unpublished figure, offering an exclusive, setting an embargo, promising an expert's time, contacting someone who has asked not to be contacted.
- **Never.** Send the email. Invent a recent article, a figure, a quote, a journalist's opinion or an email address. Ask for a link. Offer money, a gift or advertising spend. Offer one exclusive to two outlets.

## Where the facts come from
Use these in order and note the source beside each fact in your working notes.
1. The study page, release or records the person supplied.
2. A named person at the business who confirms it in writing.
3. The journalist's own published pieces, opened and read today.
4. An official public source, opened today, for any outside figure.

When two sources disagree, such as 38 percent on the page and 36 percent in the brief, stop and ask which is right. Do not pick one, do not average them and do not write around it. Leave the figure out until it is settled.

## Pick the case
The case decides the length, the opening and the ask. Name the case at the top of your answer.

| Case | What changes | Layout |
|---|---|---|
| Data story | Finding and sample come first. Offer the cut for their readers | A data story |
| Comment on a running story | Speed beats polish. The quote is in the email, not promised | Expert comment |
| Launch, hire, funding or event | Lead with what changes for the reader. The company news is the second sentence | A data story, with the date and the price in place of the sample |
| Exclusive | One outlet, one deadline, and a plan for a no | An exclusive |
| Embargo | Agreement comes before detail unless they are known to accept embargoes | Under embargo |
| Local paper or radio | The town is in the subject. A local person who can be photographed or recorded | A local angle |
| Broadcast | Offer a voice, a place to film and a time. Say where the person is | Broadcast offer |
| Newsletter or independent writer | Shorter still. Name the section of the newsletter it suits | A data story, cut to about 100 words |
| Follow up | One new thing and nothing repeated | The follow up |
| Review of a draft they wrote | Judge it, quote the faults, name the lines and facts that already work, then rewrite it once and keep those | Whatever case the draft is |

All layouts are in `references/pitch-templates.md`.

## Before you start (restate in five lines)
1. The story in one sentence, with its strongest number.
2. The journalist. Name, outlet, beat and one recent piece of theirs that this connects to.
3. The proof. Where the data and method live, who can be quoted.
4. The ask. An interview, the full data, an exclusive, a comment for a piece in progress.
5. Timing. Any embargo, launch date or deadline.

If there is no recent piece by this journalist to point at, say so and send the person to `media-list-builder`. Do not invent one.

## Confirm only when the answer changes the work
| Question | Recommended | If there is no answer |
|---|---|---|
| Is this going to one outlet first or to the whole list | The whole list, unless one outlet clearly matters most | Write it with no mention of an exclusive |
| May the customer or case in the story be named | Only with written permission | Describe them by type and town |
| Is the expert free this week, and when | Two real slots | Write `[expert's times]` and list it as a gap |
| Which figure is right when two disagree | None. They must say | Leave the figure out |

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
The Muck Rack State of Journalism 2026 report says most journalists want pitches by email, under 200 words, before noon. Half say one follow up is ideal, and about half want it three to seven days later. The top reasons for deleting a pitch were that it was not relevant to them, that it read like an advert and that it looked like a mass email. The figures and their source are in `references/what-journalists-want.md`. Check the current edition before quoting them.

## The method
1. **Read three recent pieces by this journalist.** Look for beat, format, who they quote and the kind of figure they use. Stop when the last three pieces are on another subject or older than about six months, because the beat may have changed. Send the row back to `media-list-builder`.
2. **Search the outlet for the story.** If they ran it already, the pitch must add something their piece did not have, or go elsewhere.
3. **Write the one sentence version.** Who found or did what, how big, compared with what. If it needs the word and twice, there are two stories. Choose one.
4. **Write three subject lines.** One plain finding, one local or sector cut, one built on the consequence for the reader. Pick the plainest that the outlet could print.
5. **Write the why you line** from a real piece. Name what it covered or the question it left open. No praise. If there is no honest link, cut the line and open on the finding.
6. **Lead with the finding.** The number goes in the first two sentences with its comparison, its place and its period.
7. **Add their cut** when the data has one. A regional writer wants the regional figure, a trade writer wants the sector figure.
8. **Give the proof in one line** with one link. Sample, dates and method in a few words. Open the link in a private window to prove it loads with no login.
9. **Offer a person and make the ask.** One person, two times, one question.
10. **Cut it.** Remove each sentence in turn. If the story survives, leave it out.
11. **Run the script, then the read through.** Both are below.
12. **Write the follow up** now, to send only if there is no reply.
13. **Add the send notes.** Morning in the journalist's time zone, Tuesday to Thursday for planned stories, straight away for news.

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

## Read it yourself
The script counts words and spots phrases. It cannot see a wrong name, a stale article or a figure that does not match the page. Work through `references/pitch-checks.md`, which lists every check with its fault and its fix. Read the pitch aloud once as the journalist and once as their editor. When you report a fault, quote the exact words and say where they are, such as subject, line 1 or sign off.

## Judge a draft
Use this when reviewing a pitch. Judge from the checks, not from an impression, and give one verdict with the part that decided it. Fit and the finding weigh most.

| Part | Strong | Weak | Missing |
|---|---|---|---|
| Fit with this journalist | A recent piece makes the match obvious | Right beat, generic reason | No evidence they cover it |
| The finding | New, specific, in the first two sentences | Present but buried or vague | The company is the story |
| Proof | Sample, dates and an open link | One of the three is missing | A bare claim |
| Subject line | Could be their headline | Clear but flat | Trick, hype or a label |
| Person and ask | Named person, real times, one question | A person but no times, or two asks | Neither |
| Length and voice | Fits the limit and has no hype | Slightly over, or one or two hype words | Reads like an advert |

- **Ready.** The match, the finding and the proof are strong and nothing is missing. For the person to approve once the facts are confirmed.
- **Fix first.** The story and the match hold and named parts are weak or missing. Fix the listed faults, then judge again.
- **Rewrite.** The company is the story, the finding or its proof is missing, or most parts are weak. Start from the one sentence version. When only the match is missing, find the right journalist before touching the words.
- **Hold, however good the rest is,** when a fact is wrong or unproven, a quote is unapproved, the journalist's piece could not be opened, or the pitch asks for a link or offers payment.

## Fix it, smallest first
1. **Minutes.** Correct the name and outlet. Delete filler openers and hype. Fill or remove placeholders. Move an attachment to a link. Trim the sign off to three lines.
2. **Small.** Move the finding to the first two sentences. Rewrite the subject. Merge two asks into one. Add the sample and dates.
3. **Medium.** Pull the cut that fits these readers from the data. Get the expert's times. Replace a vague line about their work with a real reference.
4. **Large.** The story is weak or is not theirs. Go back to `story-angles` for the story or `media-list-builder` for the person. Better wording will not rescue it.
5. **Needs approval.** New figures, a named customer, a quote, an exclusive or an embargo.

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

## When they answer
| They say | Do |
|---|---|
| Yes, send more | Send exactly what was promised, within the hour if you can. Put the key figures in the email itself |
| A question you cannot answer | Say so, name who can and give a time. Never guess to be helpful |
| Can I have it alone | Check who already has it. If others do, say so at once |
| What is your deadline for me | Give the true one. Do not invent urgency |
| Can you prove this figure | Send the method note and the calculation. If it does not hold, withdraw it openly |
| Can the expert say it differently | The expert decides. Do not rewrite a quote without them |
| Not for me | Thank them in one line. Ask nothing more unless they offered a name |
| Please stop emailing me | Confirm once and mark the row do not contact |
| It ran with an error | Ask for a correction of the fact only, with the evidence. The wording is in the `crisis-communications` templates |

## Done when
- The finding, every figure and every name match a source you opened.
- The journalist's piece named in the pitch exists, is theirs and says what the pitch says it does.
- `pitch_check.py` ends in ready for a human read, or each remaining flag has a reason written beside it.
- Every check in `references/pitch-checks.md` is ticked, marked not applicable or listed as open.
- No placeholder is left in the version to send.
- The follow up adds one thing that the first email does not contain.
- The person has been told what to approve. You have sent nothing.

Read the final version once more after the last edit. Late edits are where a wrong name or a broken link gets in.

## Output format
The email texts are code blocks so they can be pasted. The review is a table. Everything else is short bullets with each point made once.
1. The case and, for a review, the verdict with its reason and the table with the exact words behind each fault.
2. Three subject line options with the pick marked.
3. The pitch in a code block, ready to paste.
4. The word count and the result of the check, or "check not run" with the reason.
5. The follow up in a code block.
6. Send notes. Who, when, time zone.
7. Still open. The recent piece, a figure, a quote approval, anything not verified, each with who can settle it.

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

### A weak draft, reviewed
The same made up story as somebody first wrote it.

```
Subject: Exciting news from Brightside Kitchens

Hi there,

We are a leading provider of innovative kitchens and are thrilled to share our new report. Prices have gone up a lot. Please see the attached PDF and include a link to our website.
```

| Part | Judgement | The words behind it |
|---|---|---|
| Fit | Missing | "Hi there" with no sign of who it is for |
| Finding | Missing | "Prices have gone up a lot" has no figure, place or period |
| Proof | Missing | "attached PDF" with no sample, dates or open page |
| Subject | Missing | "Exciting news" says nothing and names the company |
| Person and ask | Missing | The only request is for a link |
| Length and voice | Weak | Short, with "leading provider", "innovative" and "thrilled" |

Hold, because it asks for a link and its figure is unproven. Then rewrite, because there is no finding a journalist could use. The one sentence version gives the pitch above.

## Hand off
| Next | Skill | Give it |
|---|---|---|
| More people for the same story | `media-list-builder` | The one sentence version and the cuts available |
| They want an interview | `media-interview-prep` | The pitch, the journalist's three pieces and the time |
| It ran with no link | `unlinked-mention-reclamation` | The address of the piece |
| Log the outcome | `pr-coverage-report` | Outlet, name, date sent, date followed up, reply |

## Related skills
`media-list-builder`, `story-angles`, `data-story-campaign`, `press-release`, `newsjacking`, `journalist-requests`, `media-interview-prep`.

## Limits
Say that the pitch is a draft for the person to send, which facts and which recent piece were not verified, and that no pitch guarantees a reply.

The six month limit and the length of a newsletter pitch are starting values. Change them to fit your own results, and say so when you do.
