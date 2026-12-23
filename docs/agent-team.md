# The digital PR agent team

Five Claude Code agents that work the way a small PR team does. You talk to the lead. The lead plans the job, hands each part to the right specialist, checks what comes back and gives you one answer.

```mermaid
flowchart TD
  You --> L[pr-lead]
  L --> S[story-angle-finder]
  L --> W[press-release-writer]
  L --> O[journalist-outreach-specialist]
  L --> A[link-earning-analyst]
  S --> L
  W --> L
  O --> L
  A --> L
```

| Agent | What it does | Skills it uses |
|---|---|---|
| `pr-lead` | Plans the work, briefs the specialists, checks results and reports | `digital-pr-strategy` and whichever skill a quick single step needs |
| `story-angle-finder` | Finds and scores angles, plans data studies, writes comment on news | `story-angles`, `data-story-campaign`, `newsjacking` |
| `press-release-writer` | Writes releases, the press page, bios, bylined pieces and statements | `press-release`, `press-page-media-kit`, `op-ed-and-bylines`, `crisis-communications` |
| `journalist-outreach-specialist` | Builds media lists, writes pitches, answers requests, books podcasts, prepares speakers | `media-list-builder`, `journalist-pitch`, `journalist-requests`, `podcast-guesting`, `media-interview-prep` |
| `link-earning-analyst` | Plans link earning, vets sites, reclaims mentions, checks policy, reports | `link-earning-plan`, `link-outreach`, `unlinked-mention-reclamation`, `link-prospect-vetting`, `link-policy-check`, `pr-coverage-report` |

## How to use it
Ask for the lead by name in Claude Code.

```
Use the pr-lead agent. We fit kitchens in Sheffield and have 11 years of job records. Plan a digital PR campaign for the spring.
```

You can also go straight to a specialist when the job is one thing.

```
Use the link-earning-analyst agent. A vendor is offering ten guest posts for 1,500 dollars. Is it safe?
```

## What the team will not do
- Send an email, post, publish or pay for anything. Every output is a draft for you to approve.
- Invent a journalist, an outlet, a quote, a customer or a figure. Gaps are marked.
- Promise coverage, links or rankings.
- Ask a journalist for a link.

## A typical campaign
| Stage | Agent | Output |
|---|---|---|
| Brief and plan | `pr-lead` | The brief in five lines and the task plan |
| Story | `story-angle-finder` | Scored angles, the chosen one, the data plan |
| Page and release | `press-release-writer` | The study page outline, the release, the press page |
| List and pitch | `journalist-outreach-specialist` | A verified media list, pitches, the follow up |
| After launch | `link-earning-analyst` | Credit requests for unlinked mentions, the ledger, the report |
| Review | `pr-lead` | One summary with what to do next |
