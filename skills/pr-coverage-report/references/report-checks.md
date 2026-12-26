# Report checks

Use these on your own report before it goes out, or on one that somebody sent you. Tick each line, mark it not applicable, or list it as open. Quote the page and the words for every fault. A line marked **stop** holds the report until it is fixed.

## The ledger
- [ ] **A1. One row for each piece.** Fault if an alert, a clipping tool and a person each added it. Run `ledger_check.py`, keep the fullest row and ask before deleting the rest.
- [ ] **A2. Dates are publication dates for live rows.** Fault if the date is when it was found. Fix from the piece.
- [ ] **A3. Every live row has an address that opens. Stop** for any piece used in the headline total. Fix by finding the page, or by using the saved copy and marking it no longer live.
- [ ] **A4. Print and broadcast have proof.** Programme, date and time, or a page number and a picture. Fault if the only proof is that somebody heard it.
- [ ] **A5. Contacted rows are there too.** Fault if only wins are logged, because then no reply rate can be worked out. Fix from sent mail.
- [ ] **A6. Status words are used the same way.** Fault if replied includes automatic replies. Fix the rows.
- [ ] **A7. Campaign names match.** Fault if one campaign has three spellings. Merge them.
- [ ] **A8. Costs are filled in.** Fees, product sent, travel and event sponsorship count. Fault if a blank might mean free or unknown. Write 0 or not confirmed.
- [ ] **A9. The period is the same everywhere.** Fault if coverage covers a quarter and links cover the year. Fix the filter.

## Coverage
- [ ] **B1. Each piece was opened and read.** Fault if the entry repeats a tool's summary. Fix by reading it.
- [ ] **B2. It is about this business.** Fault if a shared name brought in another company. Remove it with a note.
- [ ] **B3. Copies are grouped.** The same article on sister sites or aggregators is one piece. Fix the total and give the number of copies.
- [ ] **B4. Copied releases are not called coverage.** Fault if automatic pages from a paid wire sit in the total. Move them to their own line.
- [ ] **B5. Paid pieces are named as paid. Stop.** Fault if an advertorial appears as earned. Fix the label and the total.
- [ ] **B6. The message got through.** Fault if the piece ran without the finding, name or point that mattered. Record what was used in its place.
- [ ] **B7. Names, figures and titles in the piece are right.** Fault if an error is repeated in the report as a win. Ask for a correction of the fact.
- [ ] **B8. Critical pieces are included.** Fault if the total hides them. Give them their own line with what was done.
- [ ] **B9. The readers are the right ones.** Fault if the best piece by size reached people who cannot buy. Say so.
- [ ] **B10. Quotes from the piece are exact and short.** Fault if words were trimmed to sound kinder. Restore them.

## Links
- [ ] **C1. Each link was seen in the page.** Fault if the mark came from memory or a tool only. Check with the script in `unlinked-mention-reclamation`.
- [ ] **C2. Each link lands.** Click it. Fault if it goes to a missing page, a redirect chain or the wrong country's page. Fix the redirect on your side first, before asking the outlet.
- [ ] **C3. Linking sites and links are both given.** Fault if five links from one site read as five wins.
- [ ] **C4. Links are split by target page.** Fault if the total hides that none reached the pages that sell.
- [ ] **C5. New links are separate from old ones.** Fault if last year's appear again because a tool found them late. Use the publication date.
- [ ] **C6. Lost links are shown.** Compare with the last ledger. Fault if only gains are counted.
- [ ] **C7. Paid links carry the sponsored or nofollow mark.** Fault if followed. List it under risk and use `link-policy-check`.
- [ ] **C8. The link text spread has enough links to mean anything.** With under about 20, give counts as well as shares.
- [ ] **C9. Nofollow links are not called worthless.** They may still send readers and buyers. Report the visits.

## Outcomes
- [ ] **D1. Each figure has a baseline, a source and a window. Stop.** Fix by adding them or removing the figure.
- [ ] **D2. The windows are the same length** and contain the same days of the week. Fault if 31 days are set against 28.
- [ ] **D3. Seasons are allowed for.** Fault if December is set against November in a gift business. Use last year as well.
- [ ] **D4. The change is outside the normal range.** Fault if a small wobble is called growth. Write no clear change.
- [ ] **D5. Small numbers are given as numbers.** Fault if two enquiries becoming four is up 100 percent. Write from 2 to 4.
- [ ] **D6. Brand searches are only this brand.** Fault if the name is also a common word or another firm. Filter, or say that it cannot be separated.
- [ ] **D7. Visits from an outlet are looked at beyond the count.** Pages seen, enquiries, country. Fault if a burst came from robots or the team's own clicks.
- [ ] **D8. Direct visits are not all claimed.** Fault if a rise in visits with no known source is given to PR. Say rose alongside.
- [ ] **D9. Rankings are checked against other changes.** New content, internal links, a site move, a search update. Fault if none were asked about.
- [ ] **D10. AI answer checks use the same prompts, tool and place each time.** Ask each prompt more than once, because answers vary. Fault if one lucky answer is the evidence.
- [ ] **D11. Sales and enquiries were asked about.** Fault if the report stops at clicks. Ask the sales team one question and record who answered.

## Claims to take out
- [ ] **E1. AVE. Stop.** Delete it. Offer coverage by level and enquiries in its place.
- [ ] **E2. Reach made of whole site visitors. Stop.** Delete it, or say in the same sentence that it is the visitors to the whole site in a month and not the readers of the piece.
- [ ] **E3. Added up reach.** Fault if the readers of ten outlets are summed, because the same people are counted again. Delete it.
- [ ] **E4. Caused, drove, delivered.** Fault without evidence. Use the claim table in the skill.
- [ ] **E5. Authority scores as results.** Move them to the description of the linking site.
- [ ] **E6. Best ever, record, unprecedented.** Fault if the ledger does not go back far enough to know. Delete.
- [ ] **E7. A comparison with a competitor counted another way.** Fault if yours comes from a ledger and theirs from a tool. Use one tool for both.

## The writing
- [ ] **F1. The first three lines hold the answer.** Fault if they describe activity such as emails sent. Fix with earned, moved, next.
- [ ] **F2. Failures are there with a lesson.** Fault if everything went well. Add the pitch that got nothing and why.
- [ ] **F3. Next steps have an owner and a date.** Fix by naming them.
- [ ] **F4. The same measures appear as last time.** Fault if one vanished. Put it back, or say why it was dropped.
- [ ] **F5. Every total matches its list.** Count the rows. Fault if tiers add to 12 and the headline says 13.
- [ ] **F6. Chart axes are honest.** Fault if a cut axis turns a small change into a cliff. Start at zero or say that it does not.
- [ ] **F7. Percentages come with their base.** Fix by adding out of how many.

## Places a careless check misses
- [ ] **G1. The outlet changed the piece.** Links and names are edited after publication. Open it on the day of the report.
- [ ] **G2. A picture credit or a chart shows the brand** while the text does not. Count it and look for a credit link.
- [ ] **G3. Audio and video notes.** The link may be in the show notes and not on the episode page.
- [ ] **G4. Newsletters.** An edition may never appear on the web. Save the email.
- [ ] **G5. Coverage of the study with no company name.** Search the finding itself, in quotation marks and with its number.
- [ ] **G6. Misspelled names.** Search the common wrong spellings of the brand and the spokesperson.
- [ ] **G7. Translated and foreign copies.** Search the figure and the brand name together.
- [ ] **G8. Client details in screenshots.** Hide other accounts, email addresses and unrelated figures before sharing.
