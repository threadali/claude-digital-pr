---
name: journalist-requests
description: Win expert quotes from journalist request platforms such as HARO, Qwoted, Source of Sources and Featured and from journo request posts, with a daily triage routine, a fit check and answers under 150 words built on first hand experience. Use when asked to respond to a HARO query or a reporter request, write an expert quote or expert commentary for a journalist, set up reactive PR, compare HARO alternatives, or get quoted in the press as a source.
metadata:
  version: 1.0.0
---

# Journalist requests

Every day journalists post requests for sources. A good answer, sent fast by someone who truly knows the subject, becomes a quote in a published piece. This skill sets up the routine, filters the requests worth answering and drafts answers that sound like a person with experience.

**Source.** The Rank Arrow digital PR method by Ali Sheikh ([rankarrow.com](https://rankarrow.com)).

## Before you start (restate in four lines)
1. The expert. Name, role, what they have done first hand, and their real credentials.
2. The subjects they can speak on, and the ones they cannot.
3. The request, pasted in full with its deadline, or the platforms to monitor.
4. Who approves an answer before it goes and how fast they reply.

## What to expect
Most wins are a quote with the expert's name and company. Some carry a link and many do not. A mention with no link still builds the name with readers, search engines and AI assistants. Never ask the journalist for a link or to change how a link is marked.

## The platforms
`references/platforms.md` lists the main platforms, what each is good for and what it costs, with the date it was last checked. This market changes owners and names often, so confirm a platform is running before relying on it.

## The daily routine
1. **Scan once or twice a day** at fixed times. Requests often close the same day. Fifteen minutes is enough.
2. **Filter by subject** with saved searches or keyword alerts for the expert's real subjects.
3. **Run the fit check** on each match.
4. **Pull the answer out of the expert.** See below.
5. **Draft, approve, send.** Aim to answer within two hours of the request appearing.
6. **Log it.** Request, outlet, date, answer sent, result.
7. **Search for the result** two to six weeks later. Journalists rarely tell you when a piece runs.

## The fit check
Answer only when all three are yes.

| Gate | Yes when |
|---|---|
| The outlet | It is a real publication with readers you want. For a site you do not know, check it with `link-prospect-vetting` |
| The expert | They have done the thing asked about themselves, and can say so with a detail nobody could look up |
| The deadline | The answer can be approved and sent in time |

Skip requests that ask for payment to be included, that want a quote on a subject outside the expert's work, or that come from a site whose pages are mostly quotes strung together.

## Pull the answer out of the expert
A request answered from general knowledge reads like every other answer in the journalist's inbox. Before drafting, ask the expert up to three short questions.

1. What did you actually see or do that bears on this? Give one case.
2. What number, cost, time or count can you put on it?
3. What would you tell a friend to do about it?

If the expert is not available, draft from material they have already written or said and mark the answer `NEEDS THE EXPERT'S OWN DETAIL`. Do not fill the gap with invented experience.

## The answer
| Part | What it does | Length |
|---|---|---|
| Direct answer | Answers the question in the first sentence | One sentence |
| The evidence | One specific case, number or example from the expert's own work | Two sentences |
| The takeaway | One thing the reader can do | One sentence |
| Credential line | Name, role, company, and why they are qualified in a few words | One line |
| Extras | A link to a headshot and the company address | One line |

Keep the answer itself under 150 words. Write in the first person, in plain speech, in complete sentences a journalist can lift without editing. Answer every part of the question in the order asked.

Check the draft with the pitch script from the `journalist-pitch` skill, run from that skill's folder.

```
python scripts/pitch_check.py answer.txt --kind request
```

## Never
- Never send an answer written from general knowledge under an expert's name.
- Never invent an expert, a credential, a client or a result.
- Never answer outside the expert's real field to chase a big outlet.
- Never send the same answer to two journalists.
- Never ask for a link, a followed link or a change to a link.
- Never pay to be quoted. If money changes hands it is advertising and must be marked as such.

## Output format
1. The fit check for the request with a yes or no on each gate.
2. The questions for the expert, if the first hand detail is missing.
3. The answer in a code block, ready to paste, with its word count.
4. The credential line and extras.
5. What must be approved and by whom.
6. The log row. Date, platform, outlet, journalist, subject, deadline, status.

## Worked example
A made up request and expert.

Request. A home and property writer asks what homeowners most often get wrong when budgeting for a new kitchen. Deadline today, five in the evening.

```
The most common mistake is budgeting for what you can see. In our records of 1,412 kitchen refits, one job in three hit pipework or wiring behind the old units that had to be moved, and those jobs ran nine working days over on average.

The second is comparing quotes by the total. Labour is now about 60 percent of the cost, so two quotes with the same total can hide very different amounts of work.

My advice is to pay a plumber for an hour before you order anything. It costs about 80 pounds and tells you whether the quote will hold.

Dana Example, founder of Brightside Kitchens in Sheffield. Joiner by trade, 11 years fitting kitchens.
Headshot: https://www.example.com/press/dana.jpg
```

It answers in the first sentence, gives two figures from the firm's own records, ends with advice and runs to 103 words before the credential line.

## Related skills
`journalist-pitch`, `newsjacking`, `link-prospect-vetting`, `press-page-media-kit`, `pr-coverage-report`, `media-interview-prep`.

## Limits
Say that the answer is a draft until the named expert approves it, which details came from the expert and which are marked as missing, and that platform details were not checked today unless you opened them.
