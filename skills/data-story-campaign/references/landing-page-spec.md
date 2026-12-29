# The study page and the methodology note

The page a data story lives on has one job. A journalist on a deadline must be able to check the figure, copy it and credit it in under two minutes.

## The page, top to bottom
| Section | What goes in it | Check |
|---|---|---|
| Title | The main finding in plain words with the number | Reads like a headline, not like a report title |
| Date line | Published date and last updated date | Both visible near the top |
| Key findings | The findings that hold up, usually up to six sentences, each with its figure | Each sentence makes sense when quoted alone |
| Main chart | One chart of the main finding | Readable on a phone, with a text description for screen readers |
| The findings in detail | One short section per finding with its chart | Each chart names its sample size |
| Regional or segment table | Every cut with its figure and its sample size | Cuts under 100 answers are marked as indications |
| Expert comment | A quote from a named person with role and a two line bio | The person approved the words |
| Methodology | See the note below | Nothing a journalist would have to email to ask |
| Downloads | Charts as images, the headline figures as a spreadsheet file | Files open with no sign up |
| Credit line | A plain request for credit | A request, never a condition |
| Contact | A named person, an email address and a phone number for press | Someone answers the same day during launch week |

## The credit line
Use wording like this.

```
You are welcome to use these figures and charts. Please credit [Brand] and link to this page so readers can see the method.
```

It is a request. Do not write terms that require a link in return for use.

## The methodology note
Fill every line. Leave nothing vague.

```
What we measured     [one sentence]
Source               [survey of ... / our own records of ... / dataset name and publisher]
Who or what          [who was asked or which records were counted]
How many             [total sample, and the sample for each cut reported]
When                 [dates the survey ran or the period the records cover]
How people were found [panel provider, customer list, intercept, other]
Weighting            [none / weighted to ... by age, sex and region]
Question wording     [the exact questions behind each headline figure]
Margin of error      [plus or minus N points at 95% confidence for the full sample]
What we left out     [exclusions and why]
Limits               [what this data cannot tell you]
Contact for the data [name and address]
```

## On the technical side
- The page sits on the main domain at a permanent address such as `/research/state-of-kitchens/`. Next year's edition replaces this year's at the same address.
- It can be found and indexed. If it was hidden before launch, remove the block on launch morning and check it.
- The published and updated dates are in the page and in its structured data. `Article` or `Dataset` markup both fit.
- Images load fast and carry a text description.
- Links inside any embed code use the brand name or the plain address and point to this page.

## Before the page goes live
1. Every figure on the page matches the spreadsheet.
2. Every figure in the pitch matches the page.
3. The expert has approved the quote in writing.
4. The downloads open.
5. Someone outside the project has read the methodology and had no questions.
