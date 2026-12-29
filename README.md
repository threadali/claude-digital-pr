# Press Worthy · Claude Digital PR Skills and Agents

Claude digital PR skills for Claude Code that earn press coverage, brand mentions and backlinks. You get 19 digital PR and link building skills and 5 agents for story angles, journalist pitches, press releases, HARO style journalist requests, link outreach and coverage reports. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 19](https://img.shields.io/badge/skills-19-brightgreen.svg)](#the-19-digital-pr-skills)
[![Agents 5](https://img.shields.io/badge/agents-5-brightgreen.svg)](#the-digital-pr-agent-team)

**Who it is for.** Founders, marketers, SEO people, PR freelancers and agencies who want press and links without a retainer or a media database.

**What you get.**

- A PR plan that says whether PR is worth your hours right now and what to do in the first 90 days
- Story angles judged for newsworthiness, so you stop pitching things no journalist would run
- Media pitches under 200 words, press releases in the standard format and answers to journalist requests
- Link building that earns links, with outreach emails for broken links, resource pages and unlinked mentions
- A straight verdict on any link tactic against Google's link spam policy before you pay for it
- Eight scripts that check a pitch, a release, a media list, a survey sample, a page's links and a coverage ledger
- Nothing sent, posted or bought for you, and no invented journalists, quotes or figures

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/claude-digital-pr
/plugin install press-worthy-pr@press-worthy-pr
```

Then just ask. "Is our funding round newsworthy", "Write a pitch to a reporter about our study" or "A vendor offers ten guest posts for 1,500 dollars, is it safe". Claude picks the right digital PR skill by itself.

Already added the [360 Marketing marketplace](https://github.com/threadali/claude-marketing-skills)? Then one line is enough.

```
/plugin install press-worthy-pr@360-marketing
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/claude-digital-pr
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r claude-digital-pr/skills/* ~/.claude/skills/
cp claude-digital-pr/agents/*.md ~/.claude/agents/
```

## The 19 digital PR skills

The skills follow the order real PR work follows. Find the story, pitch it to the right people, earn the links, then measure what it did.

```mermaid
flowchart LR
  A[Story] --> B[Pitch]
  B --> C[Links]
  C --> D[Report]
  D --> A
```

### Digital PR strategy and story skills

| Skill | Ask it to |
|---|---|
| `digital-pr-strategy` | Decide whether PR is worth it now and plan the first 90 days |
| `story-angles` | Find the story a journalist would run and get a verdict with the reason on each angle |
| `data-story-campaign` | Plan a survey or data study that journalists cite, with a sample size check |
| `newsjacking` | Decide go or no go on a breaking story and write the expert comment |

### Journalist outreach and press release skills

| Skill | Ask it to |
|---|---|
| `media-list-builder` | Build a media list where every journalist is there because of something they published |
| `journalist-pitch` | Write a media pitch under 200 words, with subject lines and one follow up |
| `press-release` | Write a press release in the standard format and say where it should go |
| `journalist-requests` | Answer HARO, Qwoted and other source requests with first hand detail |
| `podcast-guesting` | Shortlist shows, pitch three episode ideas and prepare the guest |
| `media-interview-prep` | Build a one page brief with key messages and the hard questions |
| `op-ed-and-bylines` | Test an argument, pitch the editor and draft the opinion piece |

### Link building skills

| Skill | Ask it to |
|---|---|
| `link-earning-plan` | Check that links are the real bottleneck and choose the tactics |
| `link-outreach` | Write outreach for broken links, resource pages, best of lists and partners |
| `unlinked-mention-reclamation` | Find mentions with no link and write the request for credit |
| `link-prospect-vetting` | Give a pass, conditional or fail on a site before you pitch or pay it |
| `link-policy-check` | Check a link tactic against Google's link spam policy |

### PR reporting, press page and crisis skills

| Skill | Ask it to |
|---|---|
| `pr-coverage-report` | Turn a coverage and link ledger into an honest PR report |
| `press-page-media-kit` | Write a press page, boilerplate, bios and a media kit checklist |
| `crisis-communications` | Set the severity, run the first hour and draft the holding statement |

## Scripts that check a pitch, a press release and your links

Eight small scripts ship inside the skills. They use the Python standard library only, so there is nothing to install. Claude runs them for you, or you can run them yourself.

| Script | Inside | What it does |
|---|---|---|
| `pitch_check.py` | `journalist-pitch` | Flags length, hype, mass email openers, link requests and a missing figure or ask |
| `release_check.py` | `press-release` | Checks headline, dateline, first paragraph, quote, boilerplate, contact and link text |
| `list_check.py` | `media-list-builder` | Finds stale, unproved and repeated rows in a media list |
| `margin_of_error.py` | `data-story-campaign` | Says whether a survey figure or a regional cut is solid enough to headline |
| `mention_check.py` | `unlinked-mention-reclamation` | Reads pages for a brand mention, a link to your site and how the link is marked |
| `outbound_scan.py` | `link-prospect-vetting` | Lists who a page links out to and flags signs that the site sells links |
| `ledger_check.py` | `pr-coverage-report` | Finds duplicates, gaps and contradictions in a ledger before you count it |
| `coverage_report.py` | `pr-coverage-report` | Summarises a ledger by tier, link type, target page and link text |

A pitch that should not be sent. The bad pitch is our own test text and is not in the repo. To try the script yourself, use `skills/journalist-pitch/assets/sample-pitch.txt`, which passes.

```
$ python skills/journalist-pitch/scripts/pitch_check.py bad-pitch.txt
PASS  Length is 61 words. The limit for this kind is 200.
PASS  Subject is 3 words and 18 characters.
NOTE  Subject has no number. A figure lets the journalist judge the story at a glance.
NOTE  No link to the proof. Add the page with the method or the data.
FIX   Subject starts with Re or Fwd on a first email. That reads as a trick.
FIX   Subject is in capitals or has an exclamation mark.
FIX   Hype words to cut. revolutionary, leading provider, innovative, thrilled.
FIX   Filler to cut. i hope this email finds you well, my name is.
FIX   Opens like a mass email. hi there. Use the person's name.
FIX   Asks for a link. link to our, anchor text, include a link. Never ask a journalist for a link in a pitch.
FIX   Offers something in return. we can pay, sponsored post. That turns a request into a paid link.
FIX   Mentions an attachment. Link to the material on the first email.
FIX   No figure in the first 70 words. Lead with the finding and its number.
FIX   No clear ask. Say what you are offering. An interview, the full data, an exclusive.

Verdict  Fix 10 thing(s) before sending.
```

Two pieces of coverage checked for a link.

```
$ python scripts/mention_check.py --brand "Brightside Kitchens" --domain example.com assets/sample-unlinked.html assets/sample-linked.html
Source                       Mentions  Links  Verdict
assets/sample-unlinked.html         1      0  Mention with no link. Worth a polite request.
                             Where     "A study by Brightside Kitchens found that the average refit in Sheffield now costs 38 percent more than in 2021."
assets/sample-linked.html           1      1  Linked and marked nofollow. Leave it. Never ask for that to change.

Pages checked 2. Worth a request 1. Already linked 1. Other 0.
```

A quarter of coverage summarised from the sample ledger.

```
$ python scripts/coverage_report.py assets/sample-ledger.csv --brand "Brightside Kitchens" --domain example.com --keyword "kitchen fitters sheffield"
Ledger                     40 rows, 2026-10-06 to 2026-12-02
Live coverage              13 pieces
By tier                    regional 5, trade 3, independent 3, national 2
By link                    followed 9, no link 3, nofollow 1
Linking sites              10 separate sites from 10 links
Mentions with no link      3. Check each one and ask for credit where it fits.
By campaign                kitchen costs study 8, always on 5
By tactic                  digital PR 8, journalist request 2, podcast 1, partner page 1, paid placement 1
Links by target page
  /research/kitchen-costs/              6 links (5 followed)
  /                                     3 links (3 followed)
  /kitchens/                            1 link (1 followed)
Link text across 10 links
  brand                                 5  50%
  generic                               2  20%
  exact keyword                         2  20%
  plain address                         1  10%
Paid placements            1, total 250
Outreach funnel
  kitchen costs study                   contacted 35, replied 10 (29%), live 8 (23%)

FLAG  Exact keyword link text is 20% of links. Above 15 percent is a warning sign.
FLAG  Paid placement with a followed link at Renovation Deals Blog. Paid links are marked sponsored.
```

The sample business and outlets are made up. Use `python3` if `python` is not found.

## The digital PR agent team

Talk to `pr-lead`. It plans the job and hands parts to `story-angle-finder`, `press-release-writer`, `journalist-outreach-specialist` and `link-earning-analyst`, then checks their work and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

## A worked example

I asked Claude Code this with only this plugin installed. I did not name a skill.

```
We are a 12 person accounting firm in Bristol for freelancers. Our only news is that we turn 10 next month and we hired a new operations manager. We have records of about 4,000 tax returns we filed for clients. What can we pitch to the press?
```

The `story-angles` skill loaded by itself. The reply opened with "Pitch the tax returns. The birthday and the new hire aren't stories on their own." Three of the five angles it gave, in its own words. The run used an earlier version that also scored each angle out of 12. The skill now gives a verdict in words, so that column is left out here.

| Angle | Test headline | Proof still needed | Where to pitch |
|---|---|---|---|
| **Caught by turnover** | "[X] in 10 freelancers face new tax rules despite earning under £30,000" | Count of clients with turnover above £30,000 but profit below it | National money pages, freelancer and accountancy press |
| **Commonly missed expenses** | "The expenses freelancers most often forget to claim" | Records of what clients missed before you corrected it | Money pages, freelancer sites |
| **Ten years of freelance income** | "Bristol freelancers' profits [rise/fall] [X]% in a decade after inflation" | Yearly median profit, adjusted for inflation | Bristol press, BBC local, business press |

It dropped the birthday and the new hire and said where each could still be used. It left every number as a gap for the firm's own records to fill. It warned that 4,000 returns is not 4,000 people, that the firm's clients are not all freelancers and that client data needs sign off and grouping before anything is published. Then it gave a dated plan and three questions. The firm is made up. The full reply is in [docs/examples/story-angles-accounting-firm.md](docs/examples/story-angles-accounting-firm.md).

A second run, on a vendor offering ten guest posts for 1,500 dollars, is in [docs/examples/link-policy-check-guest-post-offer.md](docs/examples/link-policy-check-guest-post-offer.md). Claude loaded the policy check and the site vetting skill and answered "No, I'd pass on this one" with the reason, the likely outcome and three better uses of the money.

## How it behaves

Every skill restates your brief, works from the facts you give it and marks anything it could not check as not verified. It never invents a journalist, an outlet, an email address, a quote, a customer or a figure. It never asks a journalist for a link and never promises coverage, links or rankings. Drafts stay drafts until you approve them. Nothing is sent, posted, published or paid for you. On a risky link tactic it states the rule and the risk once, then helps you do what you decide.

## FAQ

### What is digital PR?

Digital PR is the work of earning coverage, mentions and links from news sites, trade titles, newsletters and podcasts by giving them something worth publishing. That is usually a story, fresh data or an expert with something to say. It differs from buying links because an editor chooses to cover you.

### Can Claude write a press release?

Yes, and it writes a better one with a method. The `press-release` skill gives Claude the standard structure, a test for whether a release is worth writing at all, rules for quotes and links and a script that checks the result. It marks any quote that still needs the speaker's approval.

### How long should a media pitch be?

Under 200 words. The Muck Rack State of Journalism 2026 report says most journalists prefer pitches that short, by email, before noon. The `journalist-pitch` skill writes to that limit and counts the words.

### Is HARO still running?

It was when this was last checked in December 2026. Cision closed the service in 2024, and Featured announced in April 2025 that it had bought the name. The emails started again that month and are free for sources. This market changes often, so the `journalist-requests` skill tells Claude to confirm a platform is live before you rely on it, and lists Qwoted, Source of Sources and other alternatives.

### Is buying backlinks against Google's rules?

Buying a link that passes ranking credit is named as link spam in Google's spam policies. A paid link marked `rel="sponsored"` or `rel="nofollow"` is allowed. The `link-policy-check` skill places any tactic or vendor offer against the policy text and tells you the likely consequence. The decision stays yours.

### What is an unlinked mention?

A page that names your brand, your study or your product without linking to you. Asking for the link is one of the easiest link requests there is, because the writer already chose to mention you. `unlinked-mention-reclamation` finds them, checks each page with a script and writes the request.

### How do I measure digital PR?

Keep one ledger of every piece of coverage with its tier, link type and target page. Then track new linking sites for each target page, searches for your brand name, visits and enquiries from coverage and whether AI answers name you. `pr-coverage-report` sets this up and leaves out vanity numbers such as advertising value equivalency.

### Do I need a media database or a paid PR tool?

No. The skills work from public pages, search and whatever data you already have. If you have a media database or a backlink tool, they use what you share. Where data is missing the answer says not checked.

### Will it email journalists for me?

No. Every pitch, release and request is a draft for you to read, approve and send yourself. Journalists can tell when nobody read the email before it left.

### What are Claude skills and how do I install them?

A skill is a folder with a `SKILL.md` file that tells Claude how to do one job. Claude reads the short description of each skill and loads the full method only when your request needs it. Install this set with the two plugin commands above or copy the folders into `~/.claude/skills`.

### Does it work outside Claude Code?

The plugin install is for Claude Code. Each skill is a standard `SKILL.md` folder, so the same folders work anywhere Claude skills are supported. The agents need Claude Code.

### Is it free?

Yes. The skills are MIT licensed. You only need your own Claude plan.

## More Claude skills like these

All sets install the same way and work together. The hub that lists them all is [360 Marketing · Claude Skills](https://github.com/threadali/claude-marketing-skills).

| Skill set | What it helps with |
|---|---|
| [Page One](https://github.com/threadali/claude-seo-skills) | SEO from first audit to page one |
| [Answerable](https://github.com/threadali/claude-aeo) | AEO and getting named in AI answers |
| [Click Magnet](https://github.com/threadali/claude-ads-skills) | Google Ads and Meta Ads |
| [Converted](https://github.com/threadali/claude-cro) | CRO, landing pages and A/B tests |
| [Human Touch](https://github.com/threadali/claude-copywriting) | Copywriting that reads like a person |
| [Inbox Ready](https://github.com/threadali/claude-email-marketing) | Email marketing and deliverability |
| [Feed Worthy](https://github.com/threadali/claude-social-media) | Social media content |
| [Scroll Stopper](https://github.com/threadali/claude-video-skills) | Short video scripts and YouTube SEO |
| [Measured](https://github.com/threadali/claude-tracking-analytics) | Analytics and conversion tracking |
| [Pipeline Full](https://github.com/threadali/claude-sales-skills) | Prospecting, outreach and proposals |
| [SEO Agency Autopilot](https://github.com/threadali/claude-seo-agency) | Running an SEO agency with Claude |
| [Ship It](https://github.com/threadali/claude-web-dev) | Web development |
| [Pixel Perfect](https://github.com/threadali/claude-design-skills) | UI and UX design |
| [Fast Lane](https://github.com/threadali/claude-page-speed) | Web performance and Core Web Vitals |
| [Locked Down](https://github.com/threadali/claude-website-security) | Website and app security |

## Why I built this

I run an SEO and marketing agency. Links and mentions from real publications are still the hardest part of the job to do well, and the part most often faked. I wanted Claude to work the way a careful PR person does. Find a true story, send it to the few people who would care, ask for nothing a journalist should not be asked for and count the result honestly.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Before a pull request run `python scripts/validate.py` and `python scripts/check_triggers.py`. Both use the Python standard library only.

## Credits

Made by Ali Sheikh. [Website](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
