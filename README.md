# Andrew R. Goad

**Senior analytics and applied data science leader · Consumer credit and risk**

[Open my interactive portfolio](https://andrew-goad.github.io/) · [Run a tool](https://andrew-goad.github.io/#run)

At Wells Fargo, I led analytic product development for the [Collateral Protection Insurance remediation](https://www.consumerfinance.gov/enforcement/actions/wells-fargo-bank-na-2018/) and 15+ additional Consumer Auto efforts representing more than $1 billion in exposure and customer impact. I defined the business requirements and wrote the SAS and SQL that identified affected borrowers and calculated what they were owed. I tested the results and used account-level evidence to answer questions from regulators, Audit, senior leaders and business users. I recommended treatment options to senior leaders, coordinated sign-off with Compliance, Legal, Finance and Credit Furnishing, and mentored data leads.

At the Office of the Comptroller of the Currency (OCC), I supported 16 credit risk economists on auto lending, stress testing and expected credit losses. For one study, I built and validated 875,516 auto-loan histories for risk and pricing research. The authors of the [OCC working paper on long-term auto loan risk and pricing](https://www.occ.gov/publications-and-resources/publications/economics/working-papers-banking-perf-reg/pub-econ-working-paper-puzzle-long-term-auto-loans.pdf#page=1) and [*Risks of Long-Term Auto Loans*](https://www.risk.net/journal-of-credit-risk/7954991/risks-of-long-term-auto-loans) in the *Journal of Credit Risk* acknowledged my research support. Earlier, at the U.S. Census Bureau, I built survey dashboards that helped managers prioritize follow-up and reassign staff.

My independent portfolio brings my banking experience and my work with AI together. I built six analytical frameworks spanning lending policy, repayment forecasting, credit-reporting remediation, reconciliation and data assurance, with interactive demonstrations, recorded validation and selected tools for users’ own data.

[Two-page résumé](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Senior_Analytics_Applied_Data_Science_Resume.pdf) · [Recommendation letters](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Recommendation_Letters.pdf) · [Performance review summary](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Performance_Review_Summary.pdf) · [LinkedIn](https://www.linkedin.com/in/andrewrgoad)

<a name="featured-work"></a>
## Pick a project

Published synthetic studies: 1.95 million credit decisions across 39 recorded baseline/challenger runs; 29,750 merchant-financing applications across studies; and 873,193 account-month observations in the 25,000-account credit-reporting remediation study. The merchant-financing tools also support daily lifecycle monitoring.

The teaching cases open in your browser. For CDS, MSBF and Metro 2, this edition offers recorded studies, individual-record investigations, evidence downloads and selected browser illustrations. Native engines and new execution interfaces remain private; this edition does not run new native studies. The other project guides describe their retained tools and workflows.

### Lending decisions and customer treatment

<a name="msbf"></a>
<a name="msbf-tableau"></a>
<a name="msbf-power-bi"></a>
<a name="mci-presentation"></a>
- **[Merchant Sales-Based Financing](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/)**. Explore an advance repaid from a share of daily sales. The private framework tests what the merchant can afford and the lender can earn, then monitors daily collections under stress. The largest study ran [25,000 applications on AWS EC2](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/index.html?study=aws25000). A [$146,600 advance](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/index.html?study=take4#merchant-case) paid off on day 111 in the baseline economy. Under stress, $3,743 remained on day 120. [Understand counteroffer experiment design](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/operator-experiment.html). [View the Power BI and Tableau reporting chapter](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/portfolio.html?study=aws25000#reports).

<a name="cds"></a>
<a name="cds-power-bi"></a>
- **[Credit Decisioning Strategy Simulator](https://andrew-goad.github.io/credit_decisioning_strategy/)**. Explore recorded baseline and challenger comparisons for five lending products. The private framework can vary risk limits, affordability tests and counteroffer rules while holding applications fixed. One challenger made [589 more offers](https://andrew-goad.github.io/credit_decisioning_strategy/?comparison=CG18#portfolio) while reducing total principal offered by $187.54 million, as eligibility and product-sizing rules changed together. [Explore the policy parameters](https://andrew-goad.github.io/credit_decisioning_strategy/architecture.html). [Inspect the recorded Module 1 validation](https://andrew-goad.github.io/credit_decisioning_strategy/workstreams.html). The editable Power BI workbook remains private.

<a name="domain-tools"></a>
- **[Metro 2 Remediation Sandbox](https://andrew-goad.github.io/metro2-remediation-sandbox/)**. After a bank error, use payment history profile (PHP) records to decide which months to correct or preserve, when to propose deleting a tradeline and what evidence would close the case. For [account 24064](https://andrew-goad.github.io/metro2-remediation-sandbox/scale/index.html#account=24064), a two-month error led to five proposed monthly corrections. The bank still needed evidence of recovery. [Compare the recorded cure rules](https://andrew-goad.github.io/metro2-remediation-sandbox/run.html#comparison).

<a name="forecasting-version-control-and-data-quality"></a>

### Forecasting, data reconciliation and data quality

<a name="ssf"></a>
- **[Survival Strategy Framework](https://andrew-goad.github.io/survival-strategy-framework/)**. Forecast time to payoff, failure or another event while retaining cases still open. In the recorded merchant study, the method with the lowest individual probability error forecast about 1,872 payoffs while 1,576 occurred. [Investigate both judgments](https://andrew-goad.github.io/survival-strategy-framework/docs/showcase/index.html#model-judgment) for 3,157 held-out financing paths still open at day 30, with payoff assessed by day 60. Other applications examine different decisions, including whether Pittsburgh should spend its final challenge on a strike-three call. [Should Nick Gonzales challenge or save it?](https://andrew-goad.github.io/survival-strategy-framework/docs/showcase/abs-replay.html) If he passed, the model put the chance of a more valuable call to overturn later at 39%. That opportunity followed 29% of comparable passes in later games. [Build a study from a CSV](https://andrew-goad.github.io/survival-strategy-framework/docs/showcase/input-guide.html).

- **[Enterprise Reconciliation Reporting](https://andrew-goad.github.io/enterprise-reconciliation-reporting/)**. Reconcile records by business key, then define which business values must agree. [A-003 keeps its Counteroffer label while the amount falls from $20,000 to $16,000](https://andrew-goad.github.io/enterprise-reconciliation-reporting/index.html#comparison-contract). The decision-only definition misses that $4,000 change. I also applied the system to 20 credit-policy comparisons, tracing portfolio changes to individual applicants and the rules behind them. In a credit-policy replay, smaller rounding steps put offers within existing limits for [65 declined applications](https://andrew-goad.github.io/enterprise-reconciliation-reporting/campaign-insights.html#engine-quality). [Use your own files](https://andrew-goad.github.io/enterprise-reconciliation-reporting/run-your-own.html).

- **[Forensic Data Integrity](https://andrew-goad.github.io/forensic-data-integrity/)**. Test whether a cleaner file supports a valid business conclusion. A [deliberate bad copy](https://andrew-goad.github.io/forensic-data-integrity/#repair-proof) raised the profile score from 88 to 100 while creating 2,332 invalid apparent payoffs; the purpose check rejected the claim and the supported count remained 962. Profile your own local CSV in the browser, then use the Python kit for declared key/format checks and Excel or PowerPoint reports. Other cases show why the population matters: during a New York blizzard, [51% of flights with arrival-delay data](https://andrew-goad.github.io/forensic-data-integrity/#public-story) were on time. Across all 930 scheduled flights, the figure was 25%. In a controlled test, [one duplicated credit offer](https://github.com/andrew-goad/forensic-data-integrity/blob/main/docs/CASE_STUDIES.md#lending--what-was-the-average-offer) inflated proposed principal by $12,601.65. The field score stayed at 94, but the ID check flagged both rows. [Score a local CSV](https://andrew-goad.github.io/forensic-data-integrity/#run).

<a name="leadership-method"></a>
<a name="chat-continuity"></a>
## What I check before release

I call my approach **No Cold Handoffs**. The next analyst should be able to trace the logic, rerun the controls and explain what the result means. I set the requirements, build decision engines that surface quality checks and data-driven narratives as they run, and ask independent AI reviewers to look for cases where the rules break down. I check their findings against the underlying records and make the final release decision.

- [Human-in-the-Loop Analytical Leadership](https://andrew-goad.github.io/portfolio/ai-evidence.html#hitl) · [Full curated presentation (PDF)](https://github.com/andrew-goad/andrew-goad/blob/main/Human_in_the_Loop_Analytical_Leadership/Human_in_the_Loop_Analytical_Leadership.pdf). Why I challenged the timing of repayment alerts and how I checked the correction against the same funded accounts.
- [When the Chat Ends, the Work Continues](https://andrew-goad.github.io/portfolio/ai-evidence.html#chat-ends) · [Full curated presentation (PDF)](https://github.com/andrew-goad/andrew-goad/blob/main/When_the_Chat_Ends_the_Work_Continues/When_the_Chat_Ends_Case_Study.pdf). How I carried credit-policy decisions between chats and used a separate review to recover a missing same-data check.
- [How to Use AI to Streamline Your Job Search](https://github.com/andrew-goad/andrew-goad/blob/main/How_to_Use_AI_to_Streamline_Your_Job_Search/How_to_Use_AI_to_Streamline_Your_Job_Search.pdf). A workflow you can run with an approved career brief and two employer boards. You review the files and own the submission. [Get the reusable prompts](https://github.com/andrew-goad/andrew-goad/blob/main/How_to_Use_AI_to_Streamline_Your_Job_Search/AI_Job_Search_Copy_Paste_Prompts.txt).
