# Problem Economics, Competitive Truth, Positioning & Value Capture — With API/Data Sources

⸻

## 1. Problem Economics

What You Need
	•	Quantified impact of customer pain points
	•	Real cost data on workflows, failures, and inefficiencies
	•	Market size and growth backed by solid data
	•	ROI timeframe validated by customer/pilot data

Key Data Points & Recommended APIs/Data Sources

### Data Point	Description	APIs / Data Sources
Current Workflow Costs	Spend on existing workflows	Global Financials API (company-level R&D and expense data)
Failure/Inefficiency Costs	Cost impact of errors/delays	Industry loss reports, market analyst datasets (no direct APIs, look for sector reports)
Market Size and Growth	TAM & CAGR by sector	Statista API, PitchBook API, CB Insights API, Crunchbase API
Adoption ROI Timeframe	Time to return on investment	Customer interviews, pilot program data (internal, no API)
Cost Breakdown	Compute, labor, infrastructure cost components	Cloud provider pricing APIs (AWS, GCP, Azure HPC pricing)
Economic Impact Scenarios	Modeled cost savings and risk scenarios	Internal models — build with above data


⸻

## 2. Competitive Truth

What You Need
	•	Competitor landscape & product capabilities
	•	Market shares & revenue estimates
	•	Pricing structures and customer sentiment

Key Data Points & Recommended APIs/Data Sources

### Data Point	Description	APIs / Data Sources
Competitor List	Comprehensive company database	Crunchbase API, PitchBook API, CB Insights API
Market Share	Revenue / customer base estimates	Analyst reports (e.g., Gartner, Forrester), company filings
Pricing Models	Pricing plans and ranges	Competitor websites (manual scraping or use tools like PhantomBuster)
Feature Sets	Detailed product features comparison	Public datasheets, product websites, manual research
Customer Satisfaction	Reviews, NPS, retention rates	G2Crowd API, TrustRadius API, user review sites
Partnerships & Alliances	Strategic partnerships that strengthen rivals	Press releases, partner websites (manual or automated web scraping)


⸻

## 3. Positioning & Value Capture

What You Need
	•	Validated unique value proposition and pricing strategy
	•	Customer willingness-to-pay and revenue models
	•	Monetization and upsell pathways

Key Data Points & Recommended APIs/Data Sources

### Data Point	Description	APIs / Data Sources
Value Drivers	What customers value most	Customer surveys, CRM data (internal)
Price Sensitivity	Willingness to pay at various price points	Pilot results, surveys (Qualtrics, SurveyMonkey API)
Revenue Potential	Revenue forecast based on pricing & market	Market sizing (Statista API, PitchBook API)
Cost to Serve	Delivery cost data	Internal finance systems
Competitive Pricing	Competitor pricing comparisons	Competitor websites, Price2Spy API (price monitoring)
Monetization Strategy	SaaS, licensing, upsell models	Business plans, pilot sales data


⸻

Practical API Examples & Links

API / Data Source	What It Covers	Notes
Global Financials API￼	Company financials including R&D spend	Paid, commercial data for public/private companies
Crunchbase API￼	Company & funding data	Commercial, good for competitor landscape
PitchBook API￼	Market, competitor & financial data	Paid, industry standard
Statista API￼	Market sizing, industry data	Paid; good for TAM, sector stats
G2Crowd API￼	User reviews & customer satisfaction	Useful for competitor assessment
Qualtrics API￼	Customer survey data	For price sensitivity & value driver surveys
Cloud Provider Pricing APIs:	AWS, Azure, GCP HPC and compute costs	Free, use for building cost models
Public Government APIs:	OECD, Eurostat, data.gov.uk, datos.gob.es	Macro R&D and industry expenditure data


⸻

Timeline & Milestones

Week	Task
Week 1	Set up data sources & access APIs; start gathering public data
Week 2	Populate sheets with R&D, market sizing, competitor data
Week 3	Conduct customer surveys or pilot data collection
Week 4	Finalize competitive matrix, pricing models, value capture analysis
Month End	Compile all findings into due diligence decks & docs


⸻

Final Tips
	•	Start with free/public APIs & data portals to build your foundation
	•	Use advisor input to fill gaps and validate assumptions
	•	Prioritize data that supports key economic arguments VCs care about (cost savings, TAM, competitive edge)
	•	Automate data pulls where possible (Apps Script, Python) to save time
	•	Document all data sources for credibility
