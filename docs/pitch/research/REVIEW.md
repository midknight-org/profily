# Investor challenge and presentation review (2026-12-30)

## Review passes

| Objection or defect | Revision / decision | Remaining validation |
|---|---|---|
| Auto-apply is a commodity; why invest? | Put application elimination on the cover, shared profile on the solution slide, direct recruiter discovery beside hands-free automation, and network transition in master. | Measure employer repeat usage, availability and candidate-to-employer density. |
| Why would a founder buy this? | Explicit founder problem and natural-language filter example early in both decks, then lean technical-hiring pilots. | Recruit 5–10 design partners and measure time to shortlist and willingness to pay. |
| Why now? | Sourced hiring funnel and application-per-hire trend rather than unsupported claims about AI or referrals. Founder referrals treated as anecdote only. | Validate target-segment baselines and interview rates. |
| Is the market inflated? | Dated company revenue and parent market cap clearly distinct from an illustrative bottom-up US employer scenario; assumptions and sensitivity in SOURCES.md. | Count reachable technical-hiring firms, choose initial geography, validate price and penetration. |
| Can competitors do this? | Named direct overlap (Tsenta, Wellfound, Fika Jobs), incumbent networks, no exclusivity claims. | Comparative product tests and customer switching interviews. |
| What are we actually funding? | Current outreach release vs controlled experiments vs future capabilities separated. One monetization slide, roadmap, cost discipline, use of funds and measurable milestones. | Founder's ask, burn/runway, team, live proof of relevant submissions, paid pilot usage. |
| Does automation destroy trust? | Eligibility before applying, candidate opt-in, truthful resumes, lawful portal access, reviewed field expansion and evidence-based reports. | Privacy/security review and moderated, appealable trust policies. |
| Does the deck read cleanly? | Replaced dense opening with a visual promise, three problem rows, proportional funnel, why-now metric, shared-profile diagram and sequential workflow; disabled awkward automatic hyphenation; made prompt and generated criteria consistent and directed arrows toward destinations. Solly palette, Lato and consistent rounded panels. | Re-render on any content change. |

## Render checks

Native XeLaTeX compilation, two passes per deck, 26 and 12 pages. Review at slide resolution of all master layouts and the two short-only layouts, plus contact sheets for both decks. Automated checks assert page count, 960×540 bp format, safe word bounds, cross-block word collisions and no overfull horizontal boxes in compiler logs. Workflow configured for manual dispatch; hosted Actions execution has not been verified because the repository's Actions quota was reported exhausted. Generated PDFs are snapshots for immediate reading.

## Decision

Investor-ready *narrative draft*, not a guaranteed investment outcome. The strongest investment case is a standalone acquisition wedge that produces useful structured profiles, then employer-side recurring revenue even as manual applications decline. The largest remaining objections are actual live reliability, differentiated matching economics, paid employer demand, credible market segmentation and an explicit funding ask/runway. No invented traction, price or financial forecast.

## Follow-up: shared matching workflow

Both decks now show the candidate giving context to the AI profile agent, the shared candidate data and filters, and two branches for eligible job applications and recruiter invitations. The employer example explicitly supports manual filters and natural-language requirements, and the master profile evolution slide uses plain language. Three layout/copy passes refined arrows, headings, and reading order. The final local XeLaTeX build passed the existing checks for both 26 and 12-page PDFs. Every page was rendered; changed pages (master 5, 6, 7, 9 and investor 4, 5, 6) were inspected at slide resolution. The remaining 31 pages were pixel-identical to the previously reviewed PDFs; contact sheets were reviewed again. Same local build produced the 26 and 12-section Markdown transcripts plus the exact rendered workflow PNGs. No Actions run was required. The workflow and employer use case remain proposed, not claimed live.

## Final approved redesign (supersedes earlier slide counts and report design)

Three native LaTeX layout passes: (1) reorganized around the application-free promise, founder problem, why-now evidence and shared-profile workflow; removed internal progress, anecdote and technical slides; (2) shortened the final application-flow label to prevent container overflow, improved native TikZ leading, clarified recruiter downvotes and removed a proposed numerical credit allowance from the slide; (3) clarified manual/AI filters and ATS-based matching costs, normalized diagram headings and condensed process labels. All problems remain documented. The simple report/downvote does not require an evidence attachment. A lower recruiter-specific rank reduces repeat screening, and repeated reports prompt a profile correction; broader use of the ranking signal calls for safeguards. No progress or launch-readiness claims appear in the slides. 

The approved 17-page master and 12-page concise deck share 10 slides, one business model slide each, and the same Solly-derived theme. Market numbers and pilot targets are explicitly scenarios, not observed outcomes, and ask/runway are pending. The external investor deck contains no private repository or issue references. Local XeLaTeX compilation, PDF geometry and collision checks, and Markdown exports replace dependency on hosted CI. 

Final verification: both PDFs compiled twice, 17 and 12 pages, validation passed for dimensions, safe text bounds, word collisions, and overfull boxes. All 19 unique slide layouts visually reviewed; revised slides inspected at presentation size. All 29 pages rendered; the 10 shared investor slides are pixel-identical to master slides above the page-number area, and the last build changed only master 4–7/13 and concise 4–6 compared with the previous reviewed render. The exact PDF and Markdown snapshots and workflow images are synchronized. Hosted Actions remains unverified due to prior quota exhaustion; no CI run needed for this release.
