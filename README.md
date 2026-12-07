# Pay-to-be-featured publishers

A list of business "magazines" that email executives to say they have been **selected**,
**shortlisted** or **invited to be considered** for an award or a list ("Leader of the Year
from *country*", "Top 10 *industry* Companies in *country*", "10 Most Promising ... Providers"), and
then ask for a fee to publish it. The recognition is sold, not earned. Readers of the
"award" are not told that it was paid for.

Use it to filter these emails out of an inbox, or to check an "award" before you
congratulate someone on it. `domains.txt` is the machine-readable list. `AGENTS.md`
explains how an AI mail assistant can use it.

## How to recognise the email

The emails follow one script, whatever the brand:

- The subject names you and your company and announces a selection: "*Name* from *Company*
  has been selected as 'Leader of the Year from *Country* *next year*'", or "*Company*
  invited to be considered for the Top *N* ... Companies in *Country* *next year*".
- The award is for a country and a year that has not started yet, in a category built
  from words on your own website.
- The body praises "your professional journey" and "editorial research", "the Research
  Team's assessment" or "a panel of judges", without naming anyone or anything specific
  about you.
- A "participation charge", "reprint rights" or "editorial development fee" is mentioned,
  never with a price in the first email.
- It asks for a phone call or a time slot, and gives a direct mobile number.
- Follow-ups arrive on a schedule ("Quick Reminder", then more), sent at exactly the same
  minute each time, sometimes quoting an "earlier email" with a date that does not match
  the real one.
- Sent from a personal-looking address (`first.last@` the brand, or a `mails.` subdomain)
  through a mainstream mail provider, so SPF, DKIM and DMARC all pass. Authentication
  proves who sent it, not that the offer is real.
- The "unsubscribe" link is wrapped around a tracking image carrying a per-recipient id
  and a campaign step ("First Mail", "Reminder 1"). Clicking it, or loading images,
  confirms your address is read.

Public reports put the price between about USD 1,000 and 3,000 for a profile, and up to
USD 30,000 for a cover or larger package.

## What to do

Do not reply, call, click or load images. A reply of any kind, "no thank you" included,
marks the address as live and brings more brands. Filter on the sender domain (list
below) and move on. If a colleague or a client shows you one of these "awards", the
publication's own site usually labels its featured profiles as paid: look for words such
as "Vendor", "Sponsored", "Partner content" or "reprint rights".

## The list

"Seen" means a member of this project received the email described. The other entries are
publications named as pay-to-be-featured in the public sources linked. Inclusion means
the publication sells features or award placements; it is not a claim about anything else
it publishes.

| Publication | Domain | Evidence |
|---|---|---|
| CEO Insights Asia | `ceoinsightsasia.com` (sends from `mails.ceoinsightsasia.com`) | Seen: "selected as Leader of the Year from *country*" with a "participation charge" and a scheduled reminder. Its own profile pages are titled "... \| CEOInsightsAsia Vendor" |
| CEO Insights India | `ceoinsightsindia.com` | Sister brand of CEO Insights Asia, named on its staff's public profiles |
| Asia Business Outlook | `asiabusinessoutlook.com` | Seen: "invited to be considered for the Top *industry* Companies in *country*", same script and sending pattern as CEO Insights Asia |
| CIO Review | `cioreview.com` | [Reddit r/it](https://www.reddit.com/r/it/comments/15tfllb/cio_review_magazine_anybody_actually_read_this/) ("shortlisted ... reprint rights ... $3000"), [Alloy Crew](https://alloycrew.com/resources/4-pay-for-play-scams-tech-pr-must-avoid), [Hacker News](https://news.ycombinator.com/item?id=33092000) |
| CIO Review India | `cioreviewindia.com` | [LinkedIn article by a CIO](https://www.linkedin.com/pulse/power-communication-misused-online-publications-companies-kartik-shah) (sponsorship USD 1,000 to 25,000) |
| CIO Applications | `cioapplications.com` | [Thread on X](https://x.com/EdwardUnthank/status/1323698554657939457) ("intro price is only $3k") |
| APAC CIO Outlook | `apacciooutlook.com` | [LinkedIn article by a CIO](https://www.linkedin.com/pulse/power-communication-misused-online-publications-companies-kartik-shah) |
| CIO Advisor APAC | `cioadvisorapac.com` | [Bravo Net Solution](https://bravonet.digital/2020/12/13/almost-fall-into-tech-pr-scam-tech-pr-site-you-should-avoid/) ("shortlisted for the Top 10 ... in APAC", USD 1.2k to 3k) |
| MarTech Outlook | `martechoutlook.com` | [Thread on X](https://x.com/EdwardUnthank/status/1323698554657939457) |
| The Silicon Review | `thesiliconreview.com` | [Alloy Crew](https://alloycrew.com/resources/4-pay-for-play-scams-tech-pr-must-avoid) |
| CIO Views | `cioviews.com` | [Reddit r/it](https://www.reddit.com/r/it/comments/15tfllb/cio_review_magazine_anybody_actually_read_this/) ("The 10 Most Innovative CEOs Making a Difference" cover offer) |
| Industry Era | `industryera.com` | [Hacker News](https://news.ycombinator.com/item?id=33092000) |
| MyTechMag | `mytechmag.com` | [Hacker News](https://news.ycombinator.com/item?id=33092000) |
| Prime Insights | `primeinsights.in` | [Thread on X](https://x.com/EdwardUnthank/status/1323698554657939457) |
| Business Talk Magazine | `businesstalkmagazine.com` | [Thread on X](https://x.com/EdwardUnthank/status/1323698554657939457) |
| The Business Fame | `thebusinessfame.com` | [Thread on X](https://x.com/EdwardUnthank/status/1323698554657939457) |

These brands rename themselves and launch new titles often. The script above matters more
than any single domain.

## Use it with your filters

The `lists/` folder holds the same domains in each tool's format, rebuilt automatically
from `domains.txt`. Point your tool at the raw URL and it stays up to date. Every entry
covers its subdomains.

Base URL: `https://raw.githubusercontent.com/glitch-in-the-box/pay-to-be-featured-publishers/main/lists/`

| Tool | File | How |
|---|---|---|
| Pi-hole | `hosts.txt` | Lists (Adlists), add the URL, then update gravity |
| AdGuard Home | `adblock.txt` | Filters, DNS blocklists, add blocklist, custom list |
| uBlock Origin | `adblock.txt` | Filter lists, Import, paste the URL |
| rspamd | `rspamd-map.txt` | Multimap rule, see below |
| SpamAssassin | `spamassassin.cf` | Download into the config folder (for example `/etc/spamassassin/`) on a schedule |
| Sieve (Stalwart, Dovecot, Fastmail) | `filter.sieve` | Add as a script, or paste into an existing one. Files into `Archive` |
| Gmail | `gmail-filters.xml` | Settings, Filters and Blocked Addresses, Import filters |
| Anything else | `domains.txt` | One domain per line, `#` comments |

DNS blockers do not stop the email: they stop its tracking image and links from loading on
your network. Use a mail filter as well to keep the email out of the inbox.

rspamd example (`local.d/multimap.conf`):

```
PAY_TO_BE_FEATURED {
  type = "from";
  filter = "email:domain:tld";
  map = "https://raw.githubusercontent.com/glitch-in-the-box/pay-to-be-featured-publishers/main/lists/rspamd-map.txt";
  score = 10.0;
  description = "Pay-to-be-featured award or magazine offer";
}
```

## Contributing

Edit only `domains.txt`; `lists/` is rebuilt from it when the change reaches `main`. To
check your change locally, run `python3 scripts/build-lists.py`.

Open an issue or a pull request with the publication, its domain and either a public
source or a description of the email you received. Leave out anything that identifies
you: your address, your company, the date you received it, message ids, and the tracking
links (they carry your recipient id). Check that the domain resolves and is the
publication's own site before adding it.

## Licence

Public domain ([CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)). Copy it
into any filter or tool.
