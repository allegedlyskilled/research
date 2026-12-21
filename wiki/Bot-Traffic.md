Bot Traffic covers automated traffic on the web: how much of it comes from bots, how that is measured, the kinds of bots involved, from search crawlers and malicious bots to AI training crawlers and agents browsing for a person, what that traffic means for publishers and site owners, and the tools and policies being built in response.

## Key points

- Imperva says bots passed humans in 2024 at 51% of traffic, the first time in a decade, and reached more than 53% in 2025. These are its own customers' traffic, not the whole web. ([Dec 2026 report](Bot-Traffic-Report-Dec-2026.md))
- On Cloudflare's network, non-AI bots led humans on requests for web pages for most of 2025, but by 2 December humans made 47% and those bots 44%. Akamai put AI bots at nearly 1% of the bot traffic it saw. The three vendors measure different things, so their shares can't be compared. ([Dec 2026 report](Bot-Traffic-Report-Dec-2026.md))
- About 80% of AI crawling on Cloudflare's network in the year to July 2025 was for training models, 18% for search and 2% for agents fetching pages for a person. ([Dec 2026 report](Bot-Traffic-Report-Dec-2026.md))
- AI platforms crawl far more pages than they send visitors back: in July 2025 Cloudflare measured about 38,000 pages crawled per visitor for Anthropic, 1,100 for OpenAI and 195 for Perplexity, against about 3 to 30 for Google during 2025. Native apps that send no Referer header push these ratios up. ([Dec 2026 report](Bot-Traffic-Report-Dec-2026.md))
- Cloudflare's pay per crawl, in private beta since July 2025, answers unpaid crawlers with HTTP 402 and a price. Crawlers prove who they are with Web Bot Auth, which signs each request. ([Dec 2026 report](Bot-Traffic-Report-Dec-2026.md))

## Open questions

- How much do AI crawlers actually cost site owners in bandwidth, compute and origin load, and how far do bots distort web analytics and ad measurement?
- What licensing deals between AI companies and publishers exist, what are they worth, and do they make up for lost referral traffic?
- Will pay per crawl (or Pay Per Use) and Web Bot Auth spread beyond Cloudflare, through IETF standardisation or uptake by other CDNs and AI operators, and how many crawlers actually pay?
- What policy or legal frameworks (copyright, the EU AI Act's opt-out provisions, robots.txt enforceability) will decide whether AI crawlers need permission or must pay, and who decides which user-directed agents count as legitimate?

## Reports

Newest first.

| Date | Report | Tool | Model | Status |
|---|---|---|---|---|
| 2026-12-17 | [Bot Traffic Report Dec 2026](Bot-Traffic-Report-Dec-2026.md) | Claude Code /deep-research | `claude-opus-5-5` | Unreviewed |
