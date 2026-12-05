# Andrew R. Goad

**Senior analytics and applied data science leader · Consumer credit and risk**

[Open my interactive portfolio](https://andrew-goad.github.io/) · [Run a tool](https://andrew-goad.github.io/#run)

At Wells Fargo, I led analytic product development for the [Collateral Protection Insurance remediation](https://www.consumerfinance.gov/enforcement/actions/wells-fargo-bank-na-2018/) and 15+ additional Consumer Auto efforts representing more than $1 billion in exposure and customer impact. I defined the business requirements and wrote the SAS and SQL that identified affected borrowers and calculated what they were owed. I tested the results and used account-level evidence to answer questions from regulators, Audit, senior leaders and business users. I recommended treatment options to senior leaders, coordinated sign-off with Compliance, Legal, Finance and Credit Furnishing, and mentored data leads.

At the Office of the Comptroller of the Currency (OCC), I supported 16 credit risk economists on auto lending, stress testing and expected credit losses. For one study, I built and validated 875,516 auto-loan histories for risk and pricing research. The authors of the [OCC working paper on long-term auto loan risk and pricing](https://www.occ.gov/publications-and-resources/publications/economics/working-papers-banking-perf-reg/pub-econ-working-paper-puzzle-long-term-auto-loans.pdf#page=1) and [*Risks of Long-Term Auto Loans*](https://www.risk.net/journal-of-credit-risk/7954991/risks-of-long-term-auto-loans) in the *Journal of Credit Risk* acknowledged my research support. Earlier, at the U.S. Census Bureau, I built survey dashboards that helped managers prioritize follow-up and reassign staff.

My independent portfolio brings my banking experience and my work with AI together. I built six tools that let you design custom synthetic credit portfolios, test lending policy, forecast repayment, reconstruct a borrower’s credit history after a bank error, and trace portfolio results to individual records and decision rules.

[Two-page résumé](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Senior_Analytics_Applied_Data_Science_Resume.pdf) · [Recommendation letters](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Recommendation_Letters.pdf) · [Performance review summary](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Performance_Review_Summary.pdf) · [LinkedIn](https://www.linkedin.com/in/andrewrgoad)

<a name="featured-work"></a>
## Pick a project

Published synthetic studies: 1.95 million credit decisions across 39 recorded baseline/challenger runs; 29,750 merchant-financing applications across studies; and 873,193 account-month observations in the 25,000-account credit-reporting remediation study. The merchant-financing tools also support daily lifecycle monitoring.

The teaching cases open in your browser. The run guides show the inputs, software and outputs for a new analysis.

### Lending decisions and customer treatment

<a name="msbf"></a>
<a name="msbf-tableau"></a>
<a name="msbf-power-bi"></a>
<a name="mci-presentation"></a>
- **[Merchant Sales-Based Financing](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/)**. Set terms for an advance repaid from a share of daily sales. Test what the merchant can afford and the lender can earn, then monitor daily collections under stress. The largest study ran [25,000 applications on AWS EC2](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#studies). A [$146,600 advance](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/repayment) paid off on day 111 in the baseline economy. Under stress, $3,743 remained on day 120. [Run a counteroffer experiment](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/operator-experiment.html). [View the Power BI and Tableau reporting chapter](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#25000/reports).

<a name="cds"></a>
<a name="cds-power-bi"></a>
- **[Credit Decisioning Strategy Simulator](https://andrew-goad.github.io/credit_decisioning_strategy/)**. Design your own baseline and challenger policies for five lending products. Change risk limits, affordability tests or counteroffer rules and compare the offers on identical applications. One challenger made [589 more offers](https://andrew-goad.github.io/credit_decisioning_strategy/?comparison=CG18#portfolio) while reducing total principal offered by $187.54 million, as eligibility and product-sizing rules changed together. [Set up a policy comparison](https://andrew-goad.github.io/credit_decisioning_strategy/#parameter-guides). [Open the model-validation Power BI workbook](https://github.com/andrew-goad/credit_decisioning_strategy/blob/65e7cc84528008ea40c6f9bb70a02745df592f4c/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/Module1_V1_V2_Release_Validation.pbix).

<a name="domain-tools"></a>
- **[Metro 2 Remediation Sandbox](https://andrew-goad.github.io/metro2-remediation-sandbox/)**. After a bank error, use payment history profile (PHP) records to decide which months to correct or preserve, when to propose deleting a tradeline and what evidence would close the case. For [account 24064](https://andrew-goad.github.io/metro2-remediation-sandbox/scale/index.html#account=24064), a two-month error led to five proposed monthly corrections. The bank still needed evidence of recovery. [Run a remediation study](https://andrew-goad.github.io/metro2-remediation-sandbox/run.html).

<a name="forecasting-version-control-and-data-quality"></a>

### Forecasting, data reconciliation and data quality

<a name="ssf"></a>
- **[Survival Strategy Framework](https://andrew-goad.github.io/survival-strategy-framework/)**. Forecast time to payoff, failure or another event while retaining cases still open. Compare four models on held-out cases and check how the predicted portfolio total compares with what happened. Strike three. Pittsburgh had one challenge left. [Should Nick Gonzales challenge or save it?](https://andrew-goad.github.io/survival-strategy-framework/docs/showcase/abs-replay.html) If he passed, the model put the chance of a more valuable call to overturn later at 39%. That opportunity followed 29% of comparable passes in later games. [Build a study from a CSV](https://andrew-goad.github.io/survival-strategy-framework/docs/showcase/input-guide.html).

- **[Enterprise Reconciliation Reporting](https://andrew-goad.github.io/enterprise-reconciliation-reporting/)**. Reconcile decisions and amounts across data sources. I applied the system to 20 credit-policy comparisons, tracing portfolio changes to individual applicants and the rules behind them. In a credit-policy replay, smaller rounding steps put offers within existing limits for [65 declined applications](https://andrew-goad.github.io/enterprise-reconciliation-reporting/campaign-insights.html#engine-quality). [Use your own files](https://andrew-goad.github.io/enterprise-reconciliation-reporting/run-your-own.html).

- **[Forensic Data Integrity](https://andrew-goad.github.io/forensic-data-integrity/)**. Explore field distributions in a local CSV. Use the Python kit to flag duplicate keys and format violations, then share the Excel audit ledger or PowerPoint scorecard. During a New York blizzard, [51% of flights with arrival-delay data](https://andrew-goad.github.io/forensic-data-integrity/#public-story) were on time. Across all 930 scheduled flights, the figure was 25%. In a controlled test, [one duplicated credit offer](https://github.com/andrew-goad/forensic-data-integrity/blob/main/docs/CASE_STUDIES.md#lending--what-was-the-average-offer) inflated proposed principal by $12,601.65. The field score stayed at 94, but the ID check flagged both rows. [Score a local CSV](https://andrew-goad.github.io/forensic-data-integrity/#run).

<a name="leadership-method"></a>
<a name="chat-continuity"></a>
## What I check before release

I call my approach **No Cold Handoffs**. The next analyst should be able to trace the logic, rerun the controls and explain what the result means. I set the requirements, build decision engines that surface quality checks and data-driven narratives as they run, and ask independent AI reviewers to look for cases where the rules break down. I check their findings against the underlying records and make the final release decision.

- [Human-in-the-Loop Analytical Leadership](https://andrew-goad.github.io/portfolio/ai-evidence.html#hitl) · [Full curated presentation (PDF)](https://github.com/andrew-goad/andrew-goad/blob/main/Human_in_the_Loop_Analytical_Leadership/Human_in_the_Loop_Analytical_Leadership.pdf). Why I challenged the timing of repayment alerts and how I checked the correction against the same funded accounts.
- [When the Chat Ends, the Work Continues](https://andrew-goad.github.io/portfolio/ai-evidence.html#chat-ends) · [Full curated presentation (PDF)](https://github.com/andrew-goad/andrew-goad/blob/main/When_the_Chat_Ends_the_Work_Continues/When_the_Chat_Ends_Case_Study.pdf). How I carried credit-policy decisions between chats and used a separate review to recover a missing same-data check.
- [How to Use AI to Streamline Your Job Search](https://github.com/andrew-goad/andrew-goad/blob/main/How_to_Use_AI_to_Streamline_Your_Job_Search/How_to_Use_AI_to_Streamline_Your_Job_Search.pdf). A workflow you can run with an approved career brief and two employer boards. You review the files and own the submission. [Get the reusable prompts](https://github.com/andrew-goad/andrew-goad/blob/main/How_to_Use_AI_to_Streamline_Your_Job_Search/AI_Job_Search_Copy_Paste_Prompts.txt).
