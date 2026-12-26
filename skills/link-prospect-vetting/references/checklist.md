# The full vetting checklist

Work down the list. Stop at the first line marked **automatic fail**. Write "not checked" beside anything you could not see. Each line says what to look for, what counts as a fault and what to do about it. Replace `thesite.com` with the site.

## Five minutes, no tools
- [ ] **A1. It is in the search index.** Search `site:thesite.com`. Automatic fail when a site that claims thousands of pages shows few or none. The count shown is rough, so open several results and do not quote it as a page total.
- [ ] **A2. It is first for its own name.** Search the brand name. Automatic fail when it does not appear at the top and the name is not a common word. For a common word, add the subject or the town.
- [ ] **A3. No sold or injected pages.** Search `site:thesite.com casino OR betting OR loans OR cbd OR pills`. Automatic fail when unrelated pages come up. A news site reporting on gambling law is not a fault, so open the page.
- [ ] **A4. No strange language sections.** Search the site for words in a language it does not publish in. Automatic fail for whole sections of it. This can mean the site was hacked and the owner may not know.
- [ ] **A5. A visitor and a search engine see the same page.** Compare the search result's title and text with the page itself. Automatic fail when they are about different subjects.
- [ ] **A6. The home page says what the site is for.** Fault when the subject cannot be told in ten seconds. Mark topic weak.
- [ ] **A7. The newest articles are recent, and dates make sense.** Fault when the last piece is a year old or every article carries the same date. Ask whether anyone still edits it.
- [ ] **A8. It loads safely on a phone.** Fault for a browser warning, forced downloads or pop ups that block the text. Do not send readers there.

## Topic and readers
- [ ] **B1. Your subject has a home.** A section or a run of articles, not one post. Fault when yours would be the only one. Mark topic weak.
- [ ] **B2. The section is alive.** At least a few pieces in the last months. Fault when it is a stub made to look relevant.
- [ ] **B3. The reader is your reader.** Fault when a trade site speaks to suppliers and you sell to the public, or the reverse. Lower the priority.
- [ ] **B4. The country and language match.** Look at prices, phone formats, spelling and events. Fault when nearly all readers are elsewhere. Pass only if reach there is useful to you.
- [ ] **B5. Someone answers.** Comments, replies, letters, events, a forum or social posts that people respond to. Fault when every post has none over a long period. Not a fail by itself.

## Who it links out to
- [ ] **C1. Three recent articles scanned.** Run `scripts/outbound_scan.py` on articles, never only the home page. Automatic fail for unrelated links to gambling, loans, pills or adult sites.
- [ ] **C2. Each link helps the sentence it sits in.** Read the sentence without the link. Fault when a commercial phrase was dropped into a paragraph on something else.
- [ ] **C3. Link text reads like a person wrote it.** Fault when it is a search phrase such as best plumber in a town. Quote it.
- [ ] **C4. Older articles are clean too.** Open two from a year or more ago. Fault when a new link to a seller sits in an old piece, which is the sign of links sold into existing articles.
- [ ] **C5. The mix of marks makes sense.** Fault when every link to a business is followed and carries no label while the site advertises paid posts.
- [ ] **C6. Real sources are cited.** Official pages, studies, other publications. Fault when the only outside links go to shops and service firms.
- [ ] **C7. The number of links fits the length.** Fault when a short piece carries a crowd of them. The scan gives the density.

## People and editing
- [ ] **D1. Articles have named authors.** Automatic fail when everything is by Admin or Team at dozens a day. A small club or trade body that signs as the organisation is not at fault.
- [ ] **D2. The authors exist elsewhere.** Search two names with the subject. Fault when the name appears only here, or the photo appears under other names. Mark authors weak.
- [ ] **D3. The author could know this.** Fault when one name covers medicine, roofing and forex in a week.
- [ ] **D4. The about page names who runs it.** A person or a registered body and a place. Fault when it is empty or could describe any site.
- [ ] **D5. There is a way to complain or correct.** A contact route, a corrections note or an editor. Fault when the only contact is for advertising.
- [ ] **D6. The site edits.** Look for house style, a refused topic or guidelines with standards in them. Fault when the only rules are word count and number of links.

## Content
- [ ] **E1. Read one article to the end.** Fault when it says nothing a reader could use. Quote a paragraph that shows it.
- [ ] **E2. It has something of its own.** A photo, an interview, a test, a price, a local detail. Fault when every piece could be written without leaving the desk.
- [ ] **E3. It is not copied.** Search one unusual sentence in quotation marks. Fault when it appears on other sites first.
- [ ] **E4. It is not mass produced.** Fault when many titles follow one pattern with only the town or product changed and the text says the same thing.
- [ ] **E5. Facts hold.** Check one claim you know about. Fault when it is wrong in a way an editor would catch.
- [ ] **E6. Pages are not buried in adverts.** Fault when the first screen has no article on a phone.

## How it sells
- [ ] **F1. Look for a price list or an advertising page.** Search the site for write for us, sponsored, advertise and guest post. A labelled option is acceptable. Fault when followed links are priced.
- [ ] **F2. Paid pieces carry a label a reader can see.** Open one. Fault when the label is missing, tiny or only in the page code.
- [ ] **F3. Price does not rise with an authority score.** Fault when it does. The seller is selling the score.
- [ ] **F4. The buyer cannot choose any link text.** Fault when the offer includes it.
- [ ] **F5. Any subject is not accepted the same day.** Fault when it is.
- [ ] **F6. The seller's address belongs to the site.** Fault when an outside broker writes from a free mail account. Confirm through the site's own contact page before anything else.
- [ ] **F7. The offered page is not a hidden corner.** Ask for two live examples. Fault when they cannot be reached from the site's menus or home page.

None of these makes a labelled, sponsored placement wrong. They mean any followed link from the site is a paid link, with the risk that carries.

## With a traffic or backlink tool
Write the tool and the date beside every figure.
- [ ] **G1. Search traffic over at least a year.** Fault for a cliff with no recovery. Look for a move to a new address or a lost subject before blaming a penalty.
- [ ] **G2. Top pages by traffic.** Fault when one page on a stray subject brings nearly all of it. Judge the site without that page.
- [ ] **G3. The searches it ranks for.** Work out the share in your subject. Above about 30 percent is dedicated and under 10 percent is diluted, as working numbers.
- [ ] **G4. Searches for its name.** Fault when nobody looks for it. A new or very narrow site may be excused.
- [ ] **G5. Countries.** Fault when the main country does not match the language or your market.
- [ ] **G6. Its own referring sites.** Open five at random. Fault when they are all weak sites of one kind, or all link with the same phrase.
- [ ] **G7. Two authority scores.** Fault when they differ by more than 25 points. Say which tools.
- [ ] **G8. Score against traffic.** Fault for a domain rating above 50 with under 500 visits a month from search. Check first that the site does not simply serve a market the tool covers badly.
- [ ] **G9. Linking out against linked in.** Fault when it links to thousands of domains while few link in.
- [ ] **G10. Growth of links.** Fault for a sudden wall of new links with no news to explain it.

## Signs of one owner behind many sites
One sign is a coincidence. Three or more together deserve a conditional or a fail, with the signs listed.
- [ ] **H1. Same tracking or advert code** in the page source of several sites.
- [ ] **H2. Same about, contact or write for us wording** with the name changed.
- [ ] **H3. Same authors or photos** under different names.
- [ ] **H4. They keep linking to each other** from unrelated articles.
- [ ] **H5. The old site was something else.** Look at an archive copy. Fault when a closed charity or school became a general blog.
- [ ] **H6. Same design, launch period and post schedule** across the group.

## Places a careless check misses
- [ ] **J1. Sections that are not in the menu.** Look at the sitemap and at search results sorted by date. Paid posts are often kept away from the home page.
- [ ] **J2. Subdomains and rented folders.** A respected name may host a coupon or review section run by someone else. Vet the section and see `link-policy-check` for Google's site reputation policy.
- [ ] **J3. The footer and sidebar.** Links there appear on every page and rarely on the pages you were shown.
- [ ] **J4. Guest author biographies.** Commercial links are often in the biography and not in the article.
- [ ] **J5. Tag and category pages.** They list what the site really publishes, including what the home page leaves out.
- [ ] **J6. The robots file and page marks.** Fault when the section on offer is blocked from search or marked not to be indexed.
- [ ] **J7. The text version of the page.** Links can be hidden by colour, size or position. Look at the list of links in the scan, not only at the screen.
- [ ] **J8. A recent sale.** A change of design, authors and subject at the same moment. Judge what it is now, not what it was.

## Recording the result
| Field | Content |
|---|---|
| Site | The domain |
| Date checked | So the verdict can be redone later |
| Checks run | And those not checked |
| Automatic fail | Which one, with the page and the words |
| Verdict | Pass, conditional or fail |
| Condition or relaxed floor | The reason in a line |
| Checked by | A name |

Check a site again before each new campaign and after any large search update. Sites change hands and change behaviour.
