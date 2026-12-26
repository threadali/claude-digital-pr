# Link outreach templates

Replace every bracket with a checked detail. Each template is under 120 words when filled. Run `pitch_check.py --kind link` from the `journalist-pitch` skill on the result. It flags brackets left behind, offers of payment and requests for particular link wording.

## Broken link replacement
```
Subject: A dead link on your [page name] page

Hi [First name],

On your [page name] page, the link "[link text]" in the [section] section now leads to an error page.

We publish [what your resource is], which covers the same ground. [One line on what makes it useful, with no sales pitch.]

[address]

If it suits your readers, it could replace the dead link. Either way, I thought you would want to know about the error.

[Name]
[Role, company]
```

## Resource page
```
Subject: A suggestion for your [page name] list

Hi [First name],

Your [page name] list has been useful to me for [a true, specific reason].

One thing it does not yet cover is [the gap]. We publish [what your resource is], which [what it does for the reader in one line]. It is free and needs no sign up.

[address]

Would it be a fit for the list?

[Name]
[Role, company]
```

Send this only if the first line is true. If it is not, cut it and start with the gap.

## Best of and alternatives lists
```
Subject: [Your product] for your [article title] update

Hi [First name],

Your article [article title] compares [the category]. When you next update it, would you consider looking at [your product]?

It differs from the ones listed in [one or two specific, checkable ways]. [One proof point. A number, a named customer, an independent review.]

I can set up [a free account, a sample, a call with the founder] so you can judge it yourself, with no obligation to include it.

[Name]
[Role, company]
```

Ask for an honest look, not for a place. Do not offer payment for inclusion. A paid place on a list is advertising. It needs a label for readers and a sponsored mark on the link.

## Partner, supplier or customer page
```
Subject: Adding [your company] to your [partners or stockists] page

Hi [First name],

We have [worked with you, stocked your products, used your service] since [year]. I noticed [your company] is not yet on your [page name] page. Could you add us?

Here is a line you could use: "[One sentence describing your company.]" Our logo is at [address].

If a short testimonial about working with you would be useful for your site, I am glad to write one.

[Name]
[Role, company]
```

A testimonial offered freely is fine. Do not make it a condition of the link.

## Lost link
```
Subject: An out of date link on [their page title]

Hi [First name],

Thank you for linking to our [resource] from [their page title]. We have moved it, and the link now reaches [an error page or an old version].

The new address is [address].

Would you be able to update it when you next edit the page?

[Name]
[Role, company]
```

## Guest article pitch to a real publication
```
Subject: Article idea: [the idea as a headline]

Hi [Editor's first name],

I would like to write for [publication] on [the idea in one sentence].

It would give your readers [what they get], based on [the first hand experience or data behind it].

Three points it would cover:
1. [Point]
2. [Point]
3. [Point]

I can file [word count] words by [date]. It has not been published elsewhere.

[Name]
[Role, company]
[A link to one piece you have written]
```

For opinion pieces and the rules on disclosure and links inside the article, use the `op-ed-and-bylines` skill.

## The follow up
```
Subject: Re: [the original subject]

Hi [First name],

A quick note in case my email about [the page in three words] was missed. [One new detail, or the one line ask again.]

No need to reply if it is not a fit.

[Name]
```

## When they ask for money
Some sites answer with a price list. That makes it a paid placement.

```
Hi [First name],

Thank you for coming back to me. We do not pay for editorial links, so I will leave it there. If you ever cover [subject] editorially, I would be glad to help with facts or a comment.

[Name]
```

If the person decides to pay, the link is marked `rel="sponsored"` and the placement is labelled as advertising. See `link-policy-check`.
