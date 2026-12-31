# Research record (2026-12-30)

## Primary and contemporary evidence
- SmartRecruiters, Global Recruitment Benchmarks 2025–2026: 73 applicants, 3 interviewed, 1 offer per role. Earlier research covered 89M applications, 1.5M jobs, 95 countries. This is an aggregate, not an early-career or startup-specific funnel. https://ta.smartrecruiters.com/rs/664-NIC-529/images/Recruiting-Benchmarks%202025-2026.pdf https://customers.smartrecruiters.com/discussion/2616/recruiting-benchmarks-2025
- Ashby 2026 Talent Trends: applications per hire tripled 2021–2024 and remained elevated; 52% of hires inbound across Ashby customers; referred/internal candidates more likely to progress interview-to-offer. This refutes the broad claim that most hiring is through referrals. https://www.ashbyhq.com/ashby-one/2026/san-francisco/talent-trends-inside-the-data-shaping-hiring-today
- Microsoft FY2026 annual report: LinkedIn $19,817 million revenue, FY2025 $17,812 million. Includes all LinkedIn offerings, not recruiter revenue alone. https://www.microsoft.com/investor/reports/ar26/index.html
- Recruit FY2025 (ended Mar 31 2026) HR Technology segment $9,674M; parent company includes staffing and marketing matching. https://recruit-holdings.com/en/ir/library/upload/Recruit_202603Q4_summary_en.html
- PitchBook, Recruit parent market capitalization $140B as of Dec 25 2026; public valuation, not addressable market or comparable startup valuation. https://pitchbook.com/profiles/company/57356-74
- US Census 2025 ABS, reference year 2024, approximately 6M employer firms; December 2026 press release. https://cdn.www.census.gov/newsroom/press-releases/2026/characteristics-of-employer-and-nonemployer-business-owners.html
- BLS JOLTS, 59.044M US private hires in 2025 (hires, not unique people or paying customers). https://www.bls.gov/news.release/jolts.t17.htm

## Market model
TAM ceiling: 6M US employers x $1,200 annual employer subscription (assumed $100/month) = $7.2B. This is a maximum illustrative revenue scenario, not a measured market spend. SAM: hypothetical 5% of employer universe = 300k x $1,200 = $360M. SOM: illustrative 1,000 paying employers x $1,200 = $1.2M ARR (0.33% of SAM, not a time-bound forecast). All pricing, adoption, reachable share and geography assumptions must be tested. Candidate revenue excluded to avoid double-counting. Initial founder-led technical hiring segment needs independently measured firm counts, candidate density and willingness to pay. Sensitivity: 1k employers at $50/$100/$150 monthly = $0.6M/$1.2M/$1.8M ARR.
Do not add incumbent revenues, market caps, total staffing spend or hires to TAM.

## Competition
- Tsenta https://tsenta.com/pricing and https://tsenta.com/ai-disclosure: 25 lifetime free; global published $19/600, $39/1500, $99/4500 per 30 days, Power enables autonomous selection/submission, region varies. Supports MCP and CLI; practical overlap with Profily automation, no assertion that recruiter discovery is absent everywhere. https://help.tsenta.com/plans-and-pricing
- Wellfound Reach https://help.wellfound.com/article/1215-what-is-wellfound-reach: AI sourcing from external and opt-in candidate pools, startup outreach, skills inference; very close competing employer experience.
- Fika Jobs https://techcrunch.com/2026/06/23/fika-jobs-raises-4m-to-build-a-video-first-hiring-platform-where-ai-agents-interview-candidates/ : $4M pre-seed, reusable candidate profiles and video AI interviews. No complete fundraising deck verified.
- Other alternatives to validate in customer interviews: Simplify, JobCopilot, LinkedIn Recruiter, Indeed Smart Sourcing, Instahyre, Mercor and employment verification providers such as Checkr. Category-level comparison, not exhaustive feature test.

## Investor guidance and funded deck evidence
- YC design guide: https://www.ycombinator.com/library/4T-how-to-design-a-better-pitch-deck — prioritize 5–7 memorable ideas, make slides legible and simple.
- YC seed fundraising guide: https://www.ycombinator.com/library/4A-a-guide-to-seed-fundraising
- Sequoia: https://sequoiacap.com/article/writing-a-business-plan — purpose, problem, solution, why now, market, competition, business model, team, financials, vision.
- Sequoia investor presentation: https://articles.sequoiacap.com/how-to-present-to-investors — bottom-up market and candid competition; leave room for discussion.
- Reported actual 2025 pre-seed deck: ThriveAI $1.2M, 16 slides, May 2025; narrow agent role, reliability and founder credentials. https://www.businessinsider.com/pitch-deck-ai-product-management-startup-thriveai-preseed-round-2025-5
- RMFG $4.5M pre-seed, Dec 2025, publicly redacted 18 slides; concrete customer/production outcomes. https://www.businessinsider.com/rmfg-texas-ai-manufacturing-startup-pitch-deck-2025-12
- Dalet Labs $7M pre-seed late 2025, reported Oct 2026; five-page presentation, founder expertise plus technology shift. https://www.businessinsider.com/dalet-labs-raises-preseed-millions-shopping-app-scene-pitch-deck-2026-10
- Fika Jobs funded June 2026, but no public deck verified (above). Other publicly posted 2026 pre-seed decks with unverified funding outcomes were excluded. These are press-reported examples, not a comprehensive slide-by-slide statistical sample.
- Practical structure: cover, problem, why now, shared solution early; show candidate journey and founder filter before market. One business model slide. Master adds the profile feedback and network effects, TAM/SAM/SOM, economics and milestones. No invented outcomes. One main claim and at most 2–3 supporting peer elements per slide; evidence qualifier on same slide. Short deck 12 slides, detailed deck 17 including two appendices.

## Repository sources and scope
- docs/PRD.md, docs/PRODUCT-STRATEGY.md, docs/PRODUCT-AUDIT.md, docs/JOB-FEED-AUTOMATION-DECISION.md, docs/ADR-2026-11-03-OUTREACH-FIRST-LAUNCH.md, issues #5 #7 #9 #10 #12 #13 #20 #22 #23 #24 #28 #29.
- Existing current public scope is personalized one-to-one Gmail-connected outreach, Free only; separate Google auth and gmail.send. Hiring marketplace and auto-apply deferred. #24 controlled portal tests, #28 controlled packaged browser checks, not production acceptance. No application code or release decisions changed by investor materials.
- Founder anecdote, candidate preferences and proposed long-term positioning from conversation summarized in issue #32.

- LinkedIn Recruiter candidate sourcing: https://business.linkedin.com/hire/candidate-sourcing ; AI-assisted search: https://www.linkedin.com/help/recruiter/answer/a1673615 .
- Dropbox DocSend pitch deck research: https://www.dropbox.com/resources/docsend-pitch-deck-research . Concise flow for initial outreach and longer narrative for follow-up; no inference that slide count guarantees funding.

## Global market context (follow-up)
- World Employment Confederation, Industry Impact Report 2026, 2024 calendar-year data, figures 1 and 11: €81B global direct recruitment agency sales revenue and 2.5M people placed through direct recruitment agencies. Agency work (temporary staffing) and managed services spend are distinct and excluded. This is adjacent industry spending, not Profily's TAM or revenue. The report draws on federation data and SIA. https://wecglobal.org/uploads/2026/03/Industry-Impact-Report-2026.pdf and https://weceurope.org/publication-post/industry-impact-report-2026/
- First customer segment is lean technical teams hiring directly, not a US-only market. The older US hypothetical subscription scenario remains above as internal sensitivity only; it is not part of either slide deck. Independently count reachable founder-led employers by geography and role and measure willingness to pay before pricing or revenue forecasts.
- YC design reference, with actual sample slides: https://www.ycombinator.com/library/4T-how-to-design-a-better-pitch-deck and https://www.ycombinator.com/blog/practical-design-pitching/ . Applied large single-purpose callouts, aligned text, clearer reading order, and equal visual treatment of parallel paths. Prior deck research and source links retained.

### AI application saturation
- Ashby, [Recruiter Productivity, 2026 Talent Trends Report](https://www.ashbyhq.com/talent-trends-report/reports/2023-recruiter-productivity-trends-report): applications per hire tripled from 2021 to 2024 and remained above 300 in 2025. This does not isolate AI as the cause. The future willingness of employers to subscribe to structured candidate discovery is Profily's hypothesis, not an observed commercial result.


## 18-slide revision: market evidence and decision
- Fortune Business Insights, Recruitment Software Market, 2025 estimate $3.41B: https://www.fortunebusinessinsights.com/industry-reports/recruitment-software-market-100081
- IMARC, Recruitment Software Market, 2025 estimate $2.5B: https://www.imarcgroup.com/recruitment-software-market
- World Employment Confederation, Industry Impact Report 2026, 2.5M direct recruitment placements in 2024: https://weceurope.org/publication-post/industry-impact-report-2026/
- India Press Information Bureau, 2026: 207,135 DPIIT-recognized startups as of 31 December 2025. Cumulative registrations, not the number of active hiring customers: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2227597&lang=1&reg=3
- Eurostat, ICT specialists – statistics on hard-to-fill vacancies in enterprises, 2023 recruitment data: 57.5% of enterprises recruiting or trying to recruit ICT specialists reported difficulties filling vacancies. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=ICT_specialists_-_statistics_on_hard-to-fill_vacancies_in_enterprises
- Do not present the published software estimates as Profily TAM or sum them with agency placements or incumbent revenue. Bottom-up reachable revenue = active hiring teams in the chosen segments × validated annual subscription value; validate both inputs before asserting a number. The old US illustrative scenario remains historical research, not a deck claim.

## Final submission: updated benchmark and financial scale (2026-12-30)
- Greenhouse, The Hire Standard, fall 2026: 161.8 million applications across 9,473 US companies through August 2026; per 1,000 applications, 75 screened, 32 interviewed and 5 hired (rounded). https://www.greenhouse.com/recruiting-benchmarks
- Greenhouse, 16 April 2026: applications per recruiter had increased by more than 411% since 2022, equivalent to more than 5.11 times the baseline; shown conservatively as 5.1×. Measures workload, not per-opening applications; the observed increase alone does not isolate the role of AI. https://www.greenhouse.com/uk/blog/screening-candidates-finding-talent-recruiting-roadshow
- Global direct recruitment agency sales revenue €81 billion calendar 2024: WEC Industry Impact Report 2026, Figure 11, page 18. https://wecglobal.org/uploads/2026/03/Industry-Impact-Report-2026.pdf#page=18
- Recruit HR Technology $9.67B annual revenue FY2025 (ended March 2026): https://recruit-holdings.com/en/ir/library/upload/report_202603Q4_ar_en/
- LinkedIn total annual revenue $19.817B (rounded $19.82B), FY2026 ended June 2026, Microsoft report: https://www.microsoft.com/investor/reports/ar26/
- Recruit Holdings approximate $140B market capitalization 25 December 2026: https://pitchbook.com/profiles/company/57356-74
- Fika Jobs reported $4M pre-seed: https://techcrunch.com/2026/06/23/fika-jobs-raises-4m-to-build-a-video-first-hiring-platform-where-ai-agents-interview-candidates/
- Category estimates, incumbent revenues and market capitalization are separate observations, not components of a sum or a measured Profily TAM. The reachable market framework remains a validation exercise. 2.5M agency placements removed from the slide to preserve legible monetary context, retained in the evidence above.


## Investor submission refinement (2026-12-30)
- Wellfound homepage, accessed 30 Dec 2026: 27,000+ startups hiring on Wellfound, a platform-reported snapshot, not unique reachable customers or paying seats. https://wellfound.com/
- Wellfound Recruit Pro support: published $499 per seat per month, advanced searching, preferences and recruiting tools. https://help.wellfound.com/article/710-what-is-recruit-pro
- Bottom-up comparison: 27,000 benchmark hiring teams × one seat × $499/month × 12 months = $161,676,000/year (~$162M). This is an intentionally illustrative annualized envelope at an incumbent's price and full annual usage, NOT competitor sales, Profily pricing, measured TAM/SAM/SOM, a forecast or assumed adoption. No candidate-side revenue counted. Active eligible and reachable teams, region-specific price acceptance, time subscribed, and retention still need verification. No extrapolation from cumulative DPIIT registrations.
- PIB Dec 24 2026 retrospective: 250,046 recognized startups as at 27 Oct 2026 and 2.542M jobs reported cumulatively. https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=161183&id=161183&lang=1&reg=39 ; Dec 22 year-end review reports 260k+ cumulative, but use dated October snapshot for precision. https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352952&lang=1&reg=3
- Eurostat 57.5% of enterprises in the EU attempting ICT hiring in 2023 had difficulty filling those vacancies; not all enterprises. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=ICT_specialists_-_statistics_on_hard-to-fill_vacancies_in_enterprises
- Rechecked WEC figure 11, Microsoft annual report, Recruit financial results, IMARC and Fortune estimates. PitchBook snapshot accessed Dec 30 shows $138B market cap rather than prior rounded $140B. https://pitchbook.com/profiles/company/57356-74
- Greenhouse fall benchmark rechecked: 161.8M applications in 9,473 US companies Jan–Aug 2026; 75 screened, 32 first interviews, 5 hires per thousand. Applications were flat Jan–Aug while hires increased 27.7%; do not claim continuous acceleration in 2026 or attribute workload growth exclusively to AI. April 2026 separate report: >411% increase in applications per recruiter since 2022.
- Indeed's limited Apply For Me test paused automated application mode on Aug 4, 2026 following feedback. https://www.indeed.com/news/releases/indeed-tests-apply-for-me-job-search . This underscores incumbent overlap and uncertainty around adoption; not proof of recruiter demand for Profily. Simplify supports submitting user-selected jobs via Autopilot: https://simplify.jobs/copilot . LinkedIn supports natural-language recruiter filters and automated screening: https://www.linkedin.com/help/recruiter/answer/a1673601 and https://business.linkedin.com/hire/candidate-screening . Tsenta and Wellfound offerings overlap; avoid exclusivity or unverified absence claims.
- Sequoia and YC guidance rechecked. Market after purpose/problem/why-now/solution and commercial thesis, before detailed product journeys. Founder details excluded by owner. Three design-partner pilots are a planning target from #7, not traction. Scope remains deferred per #24/#29/#30; #9 retains workload-based cost sizing before a specific raise. No fabricated funding amount, adoption or operating economics.

### Competition refresh (2026-12-31)
- [Tsenta, YC S26 company profile](https://www.ycombinator.com/companies/tsenta): company-reported approximately $3M annualized revenue in three months; 90,000+ job seekers; launch description includes account creation and end-to-end portal submission. The founders also explicitly describe plans to build the employer side. The pitch uses only a brief market-validation reference, not Profily traction.
- [Simplify FAQ](https://simplify.jobs/faq): AI talent search against candidate profiles and recruiting services, alongside candidate applications.
- [Greenhouse November 2026 employer survey](https://www.greenhouse.com/newsroom/nine-in-ten-employers-believe-theyve-turned-away-real-candidates-as-ai-floods-job-applications): 90% of US employers surveyed believed they had rejected genuine candidates whose applications looked fake or AI-generated; perception, not measured false-negative rate. Survey spans 1,347 recruiting/hiring professionals across five countries.
