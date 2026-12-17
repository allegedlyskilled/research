| Field | Value |
|---|---|
| **Topic** | [Bot Traffic](Bot-Traffic.md) |
| **Date** | 2026-12-17 |
| **Tool** | Claude Code /deep-research |
| **Model** | `claude-opus-5-5` |
| **Status** | Unreviewed |
| **Reviewed by** | None yet |

## Prompt

> Research the "bot internet": the shift to a web where automated traffic exceeds human traffic. Document how much web traffic is bots, how that is measured, and how the numbers differ between sources. Break the traffic down into malicious bots, traditional good bots such as search crawlers, AI training scrapers, and AI assistants or agents browsing for a user. Cover the effects on publishers and site owners (lost referral traffic, crawling costs, distorted analytics and ads), the tools being built in response (blocking, pay-per-crawl, licensing deals, ways for agents to identify themselves), and the open policy and infrastructure questions.

## Summary

Whether bots outnumber people online depends on who is counting: Imperva puts bots at just over half of the traffic it saw in 2025, Cloudflare had humans and non-AI bots close to even on requests for web pages by December 2025, and Akamai put AI bots at nearly 1% of the bot traffic on its network. Nearly all the figures come from these three vendors, which sell bot protection and each measure only their own network, so their numbers use different bases and can't be compared. Cloudflare's data shows AI crawlers fetch far more pages than their products send visitors back, and that most AI crawling is for training models. Cloudflare's pay per crawl, in private beta since July 2025, charges crawlers that prove who they are by signing their requests. The run verified no claims on crawling costs, distorted analytics and ads, licensing deals or policy, so those parts are only leads.

## Report

### The bot internet

**Bottom line:** whether bots now outnumber people depends on who is counting. The figures come mostly from companies that sell bot protection, and each one counts only the traffic on its own network. On what AI crawlers take from sites and send back, the evidence is strong. On costs, distorted analytics and ads, licensing deals and policy, no claim was checked.

The run used 107 agents. It fetched 25 sources and pulled 105 claims from them. It checked 25 of those claims: 23 held up and 2 were rejected.

#### How much of the web is bots, and why sources disagree
- **Imperva/Thales, which sells bot protection:**
  - Bots passed humans in 2024 at 51% of all traffic: 37% bad bots, 14% good bots and 49% humans. Imperva says that was the first time in a decade.
  - In 2025 bots reached about 53%, with roughly 40% bad and 13% good, leaving humans at about 47%.
  - Imperva puts the rise down to AI tools that make bots easier to build. The bad-bot share has gone up six years running.
  - Sources: [2026 blog post](https://www.imperva.com/blog/bad-bot-report-2026-bots-agentic-age/) and [2025 report](https://www.imperva.com/resources/lp/2025-Bad-Bot-Report.pdf)
- **Cloudflare, counting requests for web pages on its own network:**
  - Bots other than AI bots started 2025 seven points ahead of humans, and the gap reached 25 points in early June.
  - From September, humans were sometimes ahead. On 2 December humans made 47% of page requests and those bots 44%.
  - Press coverage of the full-year averages still puts bots ahead, at about 48% to 43.5%.
  - Source: [Cloudflare Radar 2025 Year in Review](https://blog.cloudflare.com/radar-2025-year-in-review)
- **Akamai:** AI bots grew about 300% in a year, but were still only about 1% of all bot traffic on its network. Akamai gives no starting figure for the 300%. ([Akamai press release](https://www.akamai.com/newsroom/press-release/2025/akamai-research-ai-bots-threaten-foundation-of-web-based-business-models))
- **Why the numbers can't be compared:**
  - Imperva counts traffic on its customers' sites, based on 13 to 17 trillion blocked requests.
  - Cloudflare counts only requests for web pages.
  - Akamai reports shares of bot traffic, not of all traffic.
  - None of them measures the whole web.

#### Which bots
- **AI crawlers by purpose (Cloudflare):**
  - In the year to July 2025, 80% of AI crawling was for training models, 18% for search and 2% for agents fetching pages for a person. ([Crawlers, clicks and AI bots](https://blog.cloudflare.com/crawlers-click-ai-bots-training/), [AI crawler traffic by purpose](https://blog.cloudflare.com/ai-crawler-traffic-by-purpose-and-industry/))
  - Fetching for a person grew fast during 2025. Cloudflare's Year in Review says 15 times in its headline and 21 times in its text. OpenAI's ChatGPT-User made nearly three quarters of those requests.
  - Cloudflare decides each crawler's purpose from what its operator says it is for, not by looking at each request.
- **Which crawlers (Cloudflare):**
  - Between May 2024 and May 2025, AI and search crawling grew 18% among the same set of customers.
  - Among AI crawlers, GPTBot's share rose from 5% to 30% and Meta's crawler arrived at 19%. Bytespider fell from 42% to 7%, ClaudeBot from 27% to 21%, and Amazonbot from 21% to 11%.
  - These are shares, not volumes, so a falling share doesn't mean fewer requests.
  - Source: [From Googlebot to GPTBot](https://blog.cloudflare.com/from-googlebot-to-gptbot-whos-crawling-your-site-in-2025/)
- **Agents:** Imperva says AI agents acting for users make it harder to tell good bots from bad, because they use the same pages and interfaces as everything else. This is one vendor's view, not a measurement.

#### What it costs publishers: lost referrals
Cloudflare compares how often each AI company's crawlers fetch a site with how often its products send a visitor there:

| Platform | Pages crawled per visitor sent |
|---|---|
| Anthropic | about 38,000 in July 2025; peaked near 500,000 during 2025, then ran between 25,000 and 100,000 |
| OpenAI | about 1,100 in July 2025; peaked at 3,700 in March |
| Perplexity | about 195 in July 2025 |
| Google | about 3 to 30 |

Old-style search engines sent about one visitor for every couple of pages crawled, so being crawlable paid off for publishers. AI platforms don't. ([crawl-to-refer ratio](https://blog.cloudflare.com/ai-search-crawl-refer-ratio-on-radar))

**Caveats:**
- The ratios swing a lot depending on the time window.
- Claude's apps don't tell sites where a visitor came from, so its ratios are probably too high.
- Anthropic says it couldn't check Cloudflare's method.

#### Tools being built in response
- **Pay per crawl:**
  - Cloudflare launched it in private beta in July 2025.
  - The site sets a price per page. A crawler that doesn't pay gets an HTTP 402 "payment required" response with the price. A crawler that agrees to pay gets the page, and Cloudflare charges it and pays the site.
  - Press reports from July 2026 say it was renamed Pay Per Use, with payment tied to whether the content shapes an AI answer. Only secondary press says so.
  - Source: [Introducing pay per crawl](https://blog.cloudflare.com/introducing-pay-per-crawl/)
- **Web Bot Auth:** a crawler proves who it is by signing every request with a cryptographic key, so nobody can pretend to be a paying crawler. Nothing checked shows how many crawlers use it.

#### What the run didn't answer
No claim was checked on crawling costs, distorted analytics and ads, licensing deals, robots.txt or policy. Two claims were rejected:
- That Akamai said scraping bots corrupt publishers' analytics and collapse their ad revenue (rejected 1-2).
- That ChatGPT-User requests grew 2,825% and PerplexityBot requests 157,490% (rejected 0-3).

The run did fetch sources on the open topics, but none of their claims was checked:
- **Referrals:** [Digiday on Google AI Overviews and referral traffic](https://digiday.com/media/google-ai-overviews-linked-to-25-drop-in-publisher-referral-traffic-new-data-shows)
- **Crawling costs:** [Wikimedia on bot bandwidth](https://www.theregister.com/2025/04/03/wikimedia_foundation_bemoans_bot_bandwidth/) and [Search Engine Journal on server costs](https://www.searchenginejournal.com/ai-bots-keep-over-servers-should-website-owners-keep-paying/579018/)
- **Ads and analytics:** [Digiday on agents that look like buyers](https://digiday.com/media/when-bots-look-like-buyers-agentic-traffic-causing-new-publisher-headaches)
- **Licensing:** [the RSL licensing spec](https://www.theregister.com/2025/12/10/really_simple_licensing_spec_takes/) and the [Tow Center tracker of AI deals and lawsuits](https://cjr.org/tow_center/who-wins-who-sues-who-pays-the-price-tow-ai-deals-tracker-lawsuits-complex-geographic-inequities.php)
- **Standards:** the IETF [AI preferences group](https://datatracker.ietf.org/doc/charter-ietf-aipref/), its [Web Bot Auth draft](https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/) and the [IAB AI-control report](https://datatracker.ietf.org/doc/draft-iab-ai-control-report-02)
- **Policy:** [EU AI Act copyright guidance](https://news.bloomberglaw.com/ip-law/eu-ai-act-guidelines-draft-hones-copyright-specifications)
- **Criticism:** a [critique of Cloudflare as a gatekeeper](https://techpolicy.press/cloudflares-troubling-shift-from-guardian-to-gatekeeper)

## Sources

| Source | Checked | Notes |
|---|---|---|
| [2026 blog post](https://www.imperva.com/blog/bad-bot-report-2026-bots-agentic-age/) | Yes | Apr 29, 2026: automated traffic "more than 53% of all web traffic in 2025", up from 51%, humans 47%; "AI is accelerating this shift"; legitimate and malicious traffic "use the same interfaces", so the line is "harder to define". No bad/good split or request count; see Review notes. |
| [2025 report](https://www.imperva.com/resources/lp/2025-Bad-Bot-Report.pdf) | Yes | 2024 data: "For the first time in a decade" automated traffic passed humans at 51%; 37% bad, 14% good, 49% human; driven by "AI and large language models"; bad bots up "for the sixth consecutive year"; based on "13 trillion bad bot requests" blocked. |
| [Cloudflare Radar 2025 Year in Review](https://blog.cloudflare.com/radar-2025-year-in-review) | Yes | Data 1 Jan to 2 Dec 2025: non-AI bots started 2025 "seven percentage points above" humans on HTML requests, gap "as wide as 25 percentage points" in early June, humans sometimes ahead from September 11, 47% human vs 44% non-AI bots on December 2; user-action crawling "over 15x" (heading) and "over 21x" (text); Anthropic up to 500,000:1 then ~25,000:1 to ~100,000:1; OpenAI 3,700:1 in March; Google just over 3:1 to 30:1. |
| [Akamai press release](https://www.akamai.com/newsroom/press-release/2025/akamai-research-ai-bots-threaten-foundation-of-web-based-business-models) | Yes | Nov 4, 2025: AI bot activity "surging by 300% over the past year", "nearly 1% of total bot traffic across Akamai's platform"; no starting figure. See Review notes on the rejected claim. |
| [Crawlers, clicks and AI bots](https://blog.cloudflare.com/crawlers-click-ai-bots-training/) | Yes | Aug 29, 2025: past 12 months about 80% training, 18% search, 2% user action; July 2025 crawl-to-refer Anthropic 38,065.7, OpenAI 1,091.4, Perplexity 194.8, Google 5.4; purpose classed "based on operator disclosures and industry sources". |
| [AI crawler traffic by purpose](https://blog.cloudflare.com/ai-crawler-traffic-by-purpose-and-industry/) | Yes | Aug 28, 2025: training "nearly 80%" of AI bot crawling in July 2025; ChatGPT-User nearly three quarters of User action requests. |
| [From Googlebot to GPTBot](https://blog.cloudflare.com/from-googlebot-to-gptbot-whos-crawling-your-site-in-2025/) | Yes | Jul 1, 2025: AI and search crawling "grew by 18% from May 2024 to May 2025" on a fixed set of customers; AI-only shares GPTBot 5% to 30%, Meta-ExternalAgent new at 19%, Bytespider 42% to 7%, ClaudeBot 27% to 21%, Amazonbot 21% to 11%. See Review notes on the rejected claim. |
| [crawl-to-refer ratio](https://blog.cloudflare.com/ai-search-crawl-refer-ratio-on-radar) | Yes | Jul 1, 2025: legacy search crawlers scanned content "a couple of times, or less, for each visitor sent"; Claude's native app sends no Referer header, so ratios "may overstate" the gap. The table's figures are from other posts; see Review notes. |
| [Introducing pay per crawl](https://blog.cloudflare.com/introducing-pay-per-crawl/) | Yes | Jul 1, 2025: "in private beta"; flat per-request price set by the site; HTTP 402 Payment Required with a `crawler-price` header; Cloudflare is Merchant of Record, charges the crawler and pays the publisher; crawlers sign requests with Web Bot Auth (Ed25519, HTTP Message Signatures) to prevent spoofing. |
| [Digiday on Google AI Overviews and referral traffic](https://digiday.com/media/google-ai-overviews-linked-to-25-drop-in-publisher-referral-traffic-new-data-shows) | Yes | Aug 15, 2025: DCN data from 19 publishers, May-June 2025, Google referrals down 1% to 25%, median 10%, blamed on AI Overviews. Lead only. |
| [Wikimedia on bot bandwidth](https://www.theregister.com/2025/04/03/wikimedia_foundation_bemoans_bot_bandwidth/) | Yes | Apr 3, 2025 (redirects to a tollbit.theregister.com address): multimedia bandwidth up 50% since Jan 2024; bots at least 65% of the most expensive traffic but about 35% of page views. Lead only. |
| [Search Engine Journal on server costs](https://www.searchenginejournal.com/ai-bots-keep-over-servers-should-website-owners-keep-paying/579018/) | Yes | Jun 11, 2026: summarises a Kinsta report on bot load on dynamic pages; no cost or bandwidth figures. Lead only. |
| [Digiday on agents that look like buyers](https://digiday.com/media/when-bots-look-like-buyers-agentic-traffic-causing-new-publisher-headaches) | Yes | Nov 12, 2025: a Salon buyer pulled spend after an invalid-traffic alert; IAS counts AI bots as general invalid traffic. Lead only. |
| [the RSL licensing spec](https://www.theregister.com/2025/12/10/really_simple_licensing_spec_takes/) | Yes | Dec 10, 2025 (redirects to a tollbit.theregister.com address): RSL 1.0 released, machine-readable licensing terms for AI crawlers, backed by Cloudflare, Akamai, AP and others. Lead only. |
| [Tow Center tracker of AI deals and lawsuits](https://cjr.org/tow_center/who-wins-who-sues-who-pays-the-price-tow-ai-deals-tracker-lawsuits-complex-geographic-inequities.php) | Yes | Oct 29, 2026: tracker of AI-publisher deals, lawsuits and grants; no deal values disclosed. Lead only. |
| [AI preferences group](https://datatracker.ietf.org/doc/charter-ietf-aipref/) | Yes | Charter approved, updated 2025-04-09: vocabulary for AI usage preferences, attached via robots.txt and HTTP headers; enforcement and crawler authentication out of scope. Lead only. |
| [Web Bot Auth draft](https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/) | Yes | draft-ietf-webbotauth-httpsig-protocol-01, Oct 29, 2026, Web Bot Auth working group: bots sign requests with RFC 9421 HTTP Message Signatures and publish keys in a directory. From the Web Bot Auth group, not the AI preferences group; see Review notes. |
| [IAB AI-control report](https://datatracker.ietf.org/doc/draft-iab-ai-control-report-02) | Yes | Draft -02, Sep 6, 2025, on the Sep 2024 IAB AI-CONTROL workshop on robots.txt and AI opt-outs; since published as RFC 9969. Lead only. |
| [EU AI Act copyright guidance](https://news.bloomberglaw.com/ip-law/eu-ai-act-guidelines-draft-hones-copyright-specifications) | Yes | Mar 28, 2025: third draft of the General-Purpose AI Code of Practice; providers' crawlers must follow robots.txt and honour machine-readable opt-outs. A draft, not final guidance. Lead only. |
| [critique of Cloudflare as a gatekeeper](https://techpolicy.press/cloudflares-troubling-shift-from-guardian-to-gatekeeper) | Yes | Jul 9, 2025, Hogg and Hwang: Cloudflare's default blocking and pay-to-crawl make it a toll operator for much of the web. Lead only. |

## Review notes

Every source in the table was opened and each one supports what the report uses it for, with the differences below. The Imperva 2025 report is a PDF, so it was downloaded and searched as text. The Akamai release refused a direct download, so its wording comes from WebFetch only.

**Wording that doesn't match a source:**

- **Imperva's 2025 split:** the 2026 blog post gives only "more than 53%" bots and 47% humans. The 40% bad and 13% good split isn't on either linked Imperva page. Of the 13 to 17 trillion range, the 2025 report has 13 trillion for 2024; the 17 trillion end isn't on either page. The workflow's findings attribute 40/13 and 17.2 trillion to press coverage of the 2026 edition, which wasn't opened.
- **Six years running:** the 2025 report says bad bots rose "for the sixth consecutive year" through 2024. The 2026 post doesn't say whether 2025 made it seven.
- **Full-year averages of about 48% to 43.5%:** not in the Year in Review. The report says they come from press coverage and links none.
- **Ratio table:** the cited crawl-to-refer post only has a 19-26 June 2025 example (Anthropic about 70,900:1). The July 2025 figures are from Crawlers, clicks and AI bots, and the peaks and the Google range from the Year in Review. OpenAI's March peak is 3,700:1 in the Year in Review but 2,217 in the monthly table of Crawlers, clicks and AI bots.
- **Anthropic couldn't check Cloudflare's method:** none of the Cloudflare pages says this. The workflow's evidence credits it to secondary reports, which aren't linked.
- **Crawler purpose:** Cloudflare says purpose comes from "operator disclosures and industry sources", not from the operator alone.
- **80/18/2 split:** only Crawlers, clicks and AI bots has it. AI crawler traffic by purpose gives "nearly 80%" training and the three-quarters ChatGPT-User share, which the Year in Review doesn't give.
- **Pay Per Use:** the July 2026 rename has no link in the report and wasn't checked.
- **"Its Web Bot Auth draft":** can be read as the AI preferences group's. The draft is from the separate Web Bot Auth working group; the AI preferences charter rules out crawler authentication.

**The two rejected claims:**

- **Akamai on analytics and ads:** according to WebFetch, the release says publishers are "seeing corrupted analytics and collapsing ad revenues" from bots "extracting value without giving any in return". It gives no figures and doesn't say the bots are unpaid.
- **ChatGPT-User 2,825% and PerplexityBot 157,490%:** From Googlebot to GPTBot gives both figures, for the broader AI and search crawler set, with shares of 1.3% and 0.2%. The rest of the rejected claim, that user-triggered fetchers grew far faster than training crawlers, wasn't checked.

**Leads that weren't checked by the run.** Each one was opened for this review:

- **Digiday on AI Overviews:** 19 DCN publishers lost 1% to 25% of Google referrals in May-June 2025, median 10%; 25% is the top of the range.
- **Wikimedia:** multimedia bandwidth up 50% since January 2024, and bots made at least 65% of the costliest traffic but about 35% of page views; no money figures.
- **Search Engine Journal:** describes bot load on uncached pages from a Kinsta report, but gives no cost or bandwidth numbers.
- **Digiday on agents as buyers:** one advertiser pulled spend from Salon after an invalid-traffic alert, and verification firms can't yet tell agents from other invalid traffic; anecdotal, no measured distortion.
- **RSL:** version 1.0 shipped in December 2025 with backing from Cloudflare, Akamai and AP, but no AI company is reported as honouring it and no bots were being billed yet.
- **Tow Center:** tracks deals, lawsuits and grants but gives no deal values, so it doesn't say whether deals make up for lost referrals.
- **AI preferences group:** chartered to define a vocabulary for AI usage preferences in robots.txt and HTTP headers, without enforcement.
- **Web Bot Auth draft:** an active -01 working group draft from October 2026 by Cloudflare and Google authors, listing implementations but not how many crawlers use it.
- **IAB AI-control report:** workshop participants called robots.txt inadequate for AI opt-outs; the linked -02 draft has since become RFC 9969.
- **EU AI Act:** the March 2025 third draft of the Code of Practice would have crawlers follow robots.txt and machine-readable opt-outs; the final text wasn't checked.
- **Cloudflare critique:** two Foundation for American Innovation fellows argue default blocking and pay-to-crawl make Cloudflare a gatekeeper; opinion, not data.

So the vendor figures hold on their own pages with the gaps above, the key wording of both rejected claims is on their pages, and the leads show where evidence on costs, ads, licensing and standards exists, though none of it was checked by the run.
