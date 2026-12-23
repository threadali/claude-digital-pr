# Every common link tactic against Google's policy

The policy lines are from the link spam section of [Google's spam policies](https://developers.google.com/search/docs/essentials/spam-policies). Lines in quotation marks are Google's wording. The rest are summaries. Open the page and read the current text before relying on any line, because Google edits it.

## What Google names as link spam
| Ref | Policy line |
|---|---|
| A | "Buying or selling links for ranking purposes" |
| B | "Exchanging money for links, or posts that contain links" |
| C | "Exchanging goods or services for links" |
| D | "Sending someone a product in exchange for them writing about it and including a link" |
| E | "Excessive link exchanges" and "partner pages exclusively for the sake of cross-linking" |
| F | "Using automated programs or services to create links to your site" |
| G | Requiring a link as part of a terms of service, a contract or a similar arrangement |
| H | "Text advertisements or text links that don't block ranking credit" |
| I | Advertorials or native advertising where payment is received for articles with links that pass ranking credit |
| J | Links with optimised anchor text in articles, guest posts or press releases distributed on other sites |
| K | "Low-quality directory or bookmark site links" |
| L | "Keyword-rich, hidden, or low-quality links embedded in widgets that are distributed across various sites" |
| M | "Widely distributed links in the footers or templates of various sites" |
| N | Forum comments with optimised links in the post or signature |
| O | "Creating low-value content primarily for the purposes of manipulating linking and ranking signals" |

Separate from link spam, the site reputation abuse policy covers third party pages published on a strong site mainly to borrow that site's ranking signals.

## The tactics
| Tactic | Verdict | Condition or mark | Policy line |
|---|---|---|---|
| Data led digital PR and earned coverage | Inside | The journalist decides. Nothing is paid for the link | None applies |
| Expert quotes through journalist request platforms | Inside | Platform fees are fine. Do not pay for the quote or the link | None applies |
| Asking for credit on an unlinked mention | Inside | A polite request. Accept a no. No payment, gift or swap | None applies |
| Broken link or resource page suggestion | Inside | A relevant replacement. No payment | None applies |
| Reclaiming lost links with a redirect and an update request | Inside | Your own old addresses | None applies |
| Podcast guesting | Inside | Unpaid. A paid appearance is advertising | None applies |
| Guest article for a relevant publication | Conditional | Brand or author line links. No keyword link text to sales pages. Sponsored mark if a fee is paid | J |
| Paid sponsored post or advertorial | Conditional | Every link marked sponsored. Labelled as paid for readers | A, B, I |
| Product seeding and gifting to reviewers | Conditional | Send products freely. Never make a link a condition. Links are marked sponsored | C, D |
| Affiliate links | Conditional | Marked sponsored or nofollow | A |
| Event, charity or club sponsorship | Conditional | The sponsor page link is a paid placement, marked sponsored | A |
| Paid place on a best of list or directory | Conditional | Marked sponsored and labelled | A, B |
| Mutual links between real partners | Conditional | Occasional and relevant. Not a programme or a page built for swaps | E |
| Directory submissions | Conditional | Real, curated and relevant directories. Trade bodies, chambers, local listings | K |
| Testimonial given to a supplier | Conditional | Given freely. Not written in return for a guaranteed link | C |
| Credit link in the footer of sites you built | Conditional | Brand link text, one instance. Nofollow is the safe choice across many client sites | M |
| Free tool, badge or embed | Conditional | The link is visible, uses the brand name or plain address and points to the tool's own page | L |
| Scholarship, award or contest run for a real purpose | Conditional | If links are the purpose it is a purchase. Links earned this way are best marked sponsored | A, O |
| Press release on a wire | Conditional | Fine for news. Brand or plain address links only. Expect no ranking value | J |
| Paid guest post with a followed link | Outside | Money for a link that passes credit | A, B |
| Niche edit or paid link insertion, followed | Outside | The same | A, B |
| Rented links, paid monthly | Outside | The same, and the link ends with the payment | A, B |
| Sitewide or footer link package | Outside | The easiest paid pattern to detect | A, M |
| Link exchange at scale, including three way swaps | Outside | A programme of swaps | E |
| Private blog network or a ring of owned sites | Outside | Content made to pass links | O |
| Requiring a followed link in a data licence or partner contract | Outside | Ask for credit. Do not require it | G |
| Widget or badge with keyword link text | Outside | Use brand link text and it becomes conditional | L |
| Keyword link text in distributed press releases | Outside | Use brand or plain address | J |
| Automated link building, comment spam and forum signature links | Outside | Named directly | F, N |
| Paying a strong site to host your page so that it ranks | Outside | Site reputation abuse | Site reputation abuse policy |
| Links placed through hacked sites or without the owner's permission | Outside and unlawful | Not explained as a how to. Not carried out | Hacked content policy |

## Reading a verdict
| Verdict | What it means for a plan |
|---|---|
| Inside | Use it freely |
| Conditional | Use it with the condition written into the plan and checked when the link goes live |
| Outside | Left out of the default plan. If the person chooses it, the rule and risk are stated once, the careful version is used and the choice is recorded |

## Checking a link when it goes live
1. Open the page and find the link.
2. Check its mark. The script in the `unlinked-mention-reclamation` skill reports whether a link is followed, nofollow, sponsored or ugc.
3. Check the link text is the brand or a plain phrase.
4. Check a paid placement carries a visible label.
5. Log it with the date, the price if any and the mark.
