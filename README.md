# Andrew R. Goad

**Senior Analytics & Applied Data Science Leader · Enterprise Data Strategy · Consumer Credit & Risk · Analytical Product Development**

**I build analytical products around the people who use them: what they need to understand and what they need to do next. I lead that work by setting clear priorities and helping colleagues deliver with confidence.**

My 16+ years span Wells Fargo, the Office of the Comptroller of the Currency and the U.S. Census Bureau. At Wells Fargo, I developed and owned Collateral Protection Insurance (CPI) and other Consumer Auto remediation analytics representing $1B+ in exposure and customer impact, connecting recurring production and regulatory response to customer outcomes. In this independent, synthetic, non-production portfolio, I develop analytical products that connect business requirements, data and decision logic, validation, and business-facing interpretation.

> **No Cold Handoffs:** Logic, Controls, Validation, Evidence, and Interpretation travel together.

[LinkedIn][linkedin] · [Résumé](Andrew_R_Goad_Senior_Analytics_Applied_Data_Science_Resume.pdf) · [Recommendations](Andrew_R_Goad_Recommendation_Letters.pdf) · [Performance record](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Performance_Review_Summary.pdf) · [MSBF research](#msbf) · [Other analytical products](#other-analytical-products) · [AI leadership](#leadership-method) · [Domain tools](#domain-tools) · [Professional foundation](#professional-foundation)

<a name="featured-work"></a>
<a name="msbf"></a>

## Merchant Sales-Based Financing

A small business needs money to repair its equipment. It can repay an advance with a share of each day’s sales. How much financing can the business support, and what happens if sales weaken before the advance is repaid?

I built a decision engine to explore that question. It evaluates the same synthetic merchants under Baseline and Recession Energy, from the original request through underwriting, counteroffers, funding and 120 days of repayment. Five completed studies establish that the engine works under the modeled conditions. Whether its decisions serve real businesses well remains an open research question.

**[Explore the five studies][msbf-research]** · [Design an experiment in the Windows GUI][msbf-experiment] · [Inspect the code and requirements][msbf-guide]

### One equipment repair, two repayment paths

In the **750 · Local GUI** study, merchant 000462 received **$146,600** in both scenarios and agreed to remit **9.7672% of eligible daily sales**. The balances moved together for 60 days. On day 61, the modeled sales shock began to affect collections. Baseline paid off on day 111. Under stress, **$3,743.44** remained on day 120.

[![Outstanding balance for merchant 000462 over 120 days. The two paths match through day 60. Baseline reaches zero on day 111 and Recession Energy ends with $3,743.44 outstanding.][msbf-merchant-chart]][msbf-merchant]

### What changes at portfolio scale?

In the **25,000 · AWS GUI** study, the share of funded merchants still owing money at day 120 fell from **5.27% in Baseline** (176 of 3,337) to **4.28% under stress** (43 of 1,005). But who qualified also changed. Among the **same 1,005 merchants funded in both scenarios**, the number still owing money **rose from 36 to 43**. A lender evaluating tighter underwriting needs both comparisons. The run produced **50,000 decisions and 521,040 daily monitoring records in 15 h 26 min** on AWS EC2. [Explore the 25,000-merchant study][msbf-scale].

<a name="msbf-tableau"></a>
<a name="msbf-power-bi"></a>

| To explore the work | Start here |
| --- | --- |
| Compare decisions in Tableau or follow a funded account in Power BI Desktop | [Reports by campaign][msbf-reports] · [Download the workbooks][msbf-downloads] |
| Understand the product and the research behind it | [Try the daily repayment calculator][msbf-mechanics] · [Watch the research introduction][msbf-sources] |
| Trace a requirement through SQL, validation and acceptance | [Architecture and audit film][msbf-architecture-film] · [Study evidence][msbf-evidence] · [Source repository][msbf] |
| Run a policy comparison on Windows | [Setup, parameter guide and configuration checks][msbf-experiment] |

<a name="mci-presentation"></a>

Each study includes a short captioned film showing how the campaign ran and what happened to a merchant. The original [3:48 Power BI and Tableau walkthrough][msbf-presentation] follows an application from the portfolio view into servicing.

---

## Other analytical products

<a name="cds"></a>
### Enterprise Credit Decisioning Strategy Simulator

**How do policy choices—and changes to the analytical foundation—alter a credit decision?**  
PostgreSQL · SAS reconciliation · Power BI

I built a five-product synthetic bank application portfolio and configurable credit-strategy engine, with adjustable population size, product/score mix, selected product bounds, policy thresholds and counteroffer settings. I executed **39 runs of 50,000 synthetic applications each: 1.95 million decision evaluations**, not 1.95 million unique borrowers. Source-consistent comparisons within appropriate scenario groups expose access, affordability, exposure and review/decline tradeoffs.

The synthetic foundation also evolved through four Module 1 workstreams: **mortgage realism, risk-proxy dispersion, scenario design and revolving-payment sensitivity**. For example, revolving-payment estimates were revised so that APR changes affect payment burden—making the synthetic foundation more useful for strategy testing.

<a name="cds-power-bi"></a>
#### Power BI: what changed, for whom, and why?

This two-page report is **Module 1 v1.0 → v2.0 release/version validation**, not a dashboard of the separate Module 2 strategy campaign.

The **Executive Summary** establishes the full matched population, affected applications and field-level differences. The **Application Release Impact Explorer** lets a reviewer select an application, inspect before/after values and read an automated DAX narrative connecting the changes to documented Module 1 workstream themes.

[![CDS Application Release Impact Explorer: matched application lookup, version-one/version-two values, changes and an automated workstream-linked Analyst Interpretation.][cds-explorer-image]][cds-explorer]

*Original application-level release evidence. `ESTIMATED_PD` and `EXPECTED_LOSS_AMOUNT` belong to the **Current Portfolio — synthetic estimated-PD proxy, LGD, EAD/exposure, and comparative Expected Loss** framework. Rounded display values do not replace precise reconciliation values; workstream associations are not exclusive causal attribution. [Open full resolution][cds-explorer].*

The report reconciles **50,000 matched applications**, distinguishing **21,326 affected applications** from **58,382 application-variable differences**. I used ERR/SAS reconciliation in this version-analysis workflow, connecting the data comparison to both executive and application-level understanding.

**[Power BI file (.pbix)][cds-pbix] · [Executive validation report preview][cds-executive] · [Application change explorer][cds-explorer]**

<details>
<summary><strong>View the executive release-validation summary</strong></summary>

[![CDS Module 1 executive release-validation summary: 50,000 matched applications, 21,326 affected, 58,382 variable-change records and seven changed functional variables.][cds-executive-image]][cds-executive]

*These are synthetic version-comparison counts, not a campaign approval rate. Risk/loss fields use the **Current Portfolio — synthetic estimated-PD proxy, LGD, EAD/exposure, and comparative Expected Loss** formulation. [Full-resolution summary][cds-executive].*

</details>

[Explore CDS][cds] · [Campaign run evidence][cds-campaign] · [Module 1 workstreams][cds-workstreams] · [Validation summary][cds-validation] · [System architecture][cds-architecture] · [Development conversations][cds-chat-history]

---

<a name="ssf"></a>
### Survival Strategy Framework

**When does customer-attrition risk emerge, and how do configured scenarios change the same cohort's predicted survival?**  
Python · pandas · scikit-learn · lifelines

I directed development and executed a configurable time-to-event workflow for **synthetic customer-retention analysis**. Descriptive K-Means personas remain separate from regularized Cox proportional-hazards modeling. Input contracts, cross-validation, out-of-fold calibration, proportional-hazards review and risk stratification connect the fitted model to scenario analysis and stakeholder reports.

[![SSF: predicted survival curves for identical target IDs under baseline, no-change control, improvement assumptions and service-friction stress.][ssf-scenarios-image]][ssf-scenarios]

*Same target IDs; different configured assumptions. These curves show modeled sensitivity—not measured retention improvement or causal treatment effects. Retained validation posture: **PASS_WITH_REVIEW**, with documented proportional-hazards sensitivity and calibration limitations. Late-horizon support is limited: the [retained calibration evidence][ssf-calibration] has no records remaining at risk at the 24-month endpoint. [Open full resolution][ssf-scenarios].*

The demonstration uses **7,500 synthetic records** and compares **six scenarios on the same 1,875-record target cohort**. Changing a base feature also rebuilds its interactions and squared terms before rescoring. Neutral and adverse controls keep the comparison from becoming a showcase of favorable outcomes alone.

[Explore SSF][ssf] · [Python implementation][ssf-source] · [Executive deck][ssf-executive] · [Technical evidence][ssf-technical] · [Validation and review posture][ssf-validation]

---

<a name="leadership-method"></a>
## Applied AI Leadership

### Human-in-the-Loop Analytical Leadership

**A case study in directing cross-functional, task-specific AI workstreams.**

Using Merchant Sales-Based Financing as the case, I coordinated specialized reporting, remediation/build and separate review conversations while retaining responsibility for business decisions. The report shows the original interactions, the questions that redirected the work, and the evidence used to verify the results.

**[Read the full case study · 35 pages][hitl-report] · [Browse the LinkedIn carousel · 13 pages][hitl-carousel] · [Explore original conversations and HITL evidence guide](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/tree/main/docs/project_history)**

[![Agree on direction. Delegate the work. Retain judgment. Original human instruction authorizing substantial AI-assisted execution after context and strategy were established, with key decisions reserved for human judgment.][hitl-mandate-image]][hitl-report]

*Original instruction from the case study: context supplied, execution delegated, judgment retained. [Open the instruction at full resolution][hitl-mandate].*

- **Prepare the work for substantial execution.** Bring requirements and evidence across workstreams, agree on direction, and define when consequential decisions must return for human judgment.
- **Keep questioning after initial project acceptance.** Challenge an accepted rule, investigate behavior that does not make business sense, and propose a mechanism the evidence can test.
- **Verify the change and teach the method.** Reconcile both the intended correction and the facts that should remain unchanged, obtain separate challenge, and make the reasoning usable by another person.

*Independent, synthetic, non-production case. The conversations were human-coordinated and did not communicate autonomously. Separate AI-assisted project review is not external professional assurance.*

<details>
<summary><strong>Take the method into your next analytical problem</strong></summary>

**Frame → Trace → Challenge → Test → Reconcile → Review → Return → Teach**

[![Eight reusable analytical leadership questions: frame the business concern, trace source evidence, challenge the rule, test explanations, reconcile changes and unchanged facts, seek review, return to reporting, and teach the reasoning.][hitl-method-image]][hitl-method]

*Stay accountable across the loop, including after an acceptance milestone. [Open the method at full resolution][hitl-method] · [See the verification and reconciliation example][hitl-reconcile].*

</details>

**Do not stop at the output. Challenge the reasoning. Teach the method.**

<a name="chat-continuity"></a>
### When the Chat Ends, the Work Continues

**Use established AI context to challenge the successor—and verify the corrections.**

My Credit Decisioning Strategy Simulator already had two Module 1 releases and **251 pages of business requirements and validation documentation** when I opened the Module 2 build chat. I used **two experienced chats to refine the handoff and audit the new builder’s first 13 build responses**, then reconciled their advice, issued instructions, and checked whether the changes landed.

One late review caught a missing requirement that ensured policy comparisons used the same underlying data. I restored it before full-script assembly.

**[Read the full case study · 26 pages][chat-continuity-report] · [Follow all 13 audits in the original chats][cds-handoff-guide]**

[![When the Chat Ends, the Work Continues: Andrew R. Goad's case study on preserving project knowledge through a human-directed AI handoff and 13 response audits.][chat-continuity-cover]][chat-continuity-report]

**Final release evidence, after execution QA and corrections:** **39 runs / 1.95 million synthetic decision rows**, **20 matched comparisons with zero source-field mismatches**, and **10 of 10 final readiness gates passed**. [Inspect the controls and campaign evidence][chat-continuity-results].

[See a correction verified][chat-continuity-correction] · [Reuse the handoff method][chat-continuity-method] · [Browse the CDS chat history][cds-chat-history]

### Practical playbook: How to Use AI to Streamline Your Job Search

I turned my résumé-refinement and application-preparation workflow into a reusable playbook. It includes career-evidence inputs, full prompts, research and tailoring steps, and a separate audit and human-review loop—freeing up time for submissions, interview preparation, networking and marketing your strengths.

**[Read the playbook](How_to_Use_AI_to_Streamline_Your_Job_Search/How_to_Use_AI_to_Streamline_Your_Job_Search.pdf) · [Copy the prompts](How_to_Use_AI_to_Streamline_Your_Job_Search/AI_Job_Search_Copy_Paste_Prompts.txt) · [See the résumé case study](How_to_Use_AI_to_Streamline_Your_Job_Search/Andrew_Goad_Resume_Process_Carousel.pdf)**

---

<a name="domain-tools"></a>
## Furnishing and remediation strategy

### Metro 2 Credit-Reporting & Remediation Sandbox

**How should a proposed reporting correction interact with the underlying account-performance history?**

With adjustable population size and account-profile mix, this PostgreSQL testbed lets users explore credit-reporting remediation on synthetic histories before live implementation. It links account-month history and Payment History Profiles to Account Status, Payment Rating, DOFD, Date of Account Information and Date Closed, then exposes simulated before/after changes and eligible unresolved cases for manual follow-up.

The domain distinction matters: **reporting cleanup is not evidence of behavioral cure**. Recovery, cure, deletion and review remain different questions. This is a methodology sandbox—not a production furnishing or ongoing monitoring service.

[Explore the sandbox][metro2] · [Reporting-population generator][metro2-generator] · [Impact, cure and treatment logic][metro2-treatment]

## Data tools and financial-remediation methods

These supporting tools cover data quality, reconciliation and customer remediation.

**[Forensic Data Integrity][fdi] · Python**  
Which selected column-level data-fitness issues deserve investigation? Inspect hidden-null screening, scoring assumptions and hypothetical cleanup—not a claim that data have been repaired. [Diagnostic source][fdi-source].

**[Enterprise Reconciliation Reporting][err] · SAS**  
What changed between datasets? Compare key coverage, schema/type/format and within-key values, with configurable tolerance and normalization logic. [Analyst guide][err-guide] · [Source][err-source].

**[Insurance Coverage Reconciliation][icr] · SAS**  
How should customer proof and configurable short-gap treatment affect coverage adjustment? Make the date-window methodology inspectable; an adjustment factor is not payment authority. [Coverage logic][icr-source].

**[Financial TVM Optimization][tvm] · SAS**  
How does an overcharge grow while a customer waits for redress? This SAS example applies daily Treasury rates and compounds accrued interest on account anniversaries. [Calculation source][tvm-source].

I used Enterprise Reconciliation Reporting to compare releases of the Credit Decisioning Strategy Simulator. The simulator’s counteroffer research also informed the design of MSBF.

---

<a name="professional-foundation"></a>
## Professional foundation

My employment record supplies the institutional context; the independent projects above supply inspectable work samples.

**Wells Fargo · Consumer Auto:** developed and owned analytics for Collateral Protection Insurance (CPI) and other Consumer Auto remediation programs representing $1B+ in exposure and customer impact. Seven years of CPI work connected proof-of-insurance intake and redress recalculation to recurring production, credit-reporting and tax delivery, and regulatory response supporting consent-order clearance efforts. Built and validated SAS feeds for dashboards that helped complaint handlers and Audit investigators trace account-level decisions and leaders track delivery progress.

Led **15+ additional remediation workstreams**, including Tier 1 servicemember benefits and disaster relief. Compared treatment alternatives, presented recommendations to senior Decision Forums, and documented resolved strategic differences in Risks, Issues, and Decision logs; carried approved decisions into execution. Coordinated business and control partners and strengthened delivery through peer review, mentoring, knowledge-base guidance and training. Validated source/attribute suitability and impact-period coverage; documented QA for population inclusion, exclusion and redress calculations.

Installed governance protecting favorable credit reporting against later overwrites. In a separate credit-reporting strategy, challenged overbroad execution and designed targeted updates by account and affected month that preserved customer protections and reduced cost by **~$60K per credit-reporting submission**, carrying the approach through governance and department-wide training.

**Office of the Comptroller of the Currency:** supported 16 Credit Risk Analysis Division economists in credit-risk research and bank examination/stress-testing work, including DFAST. Engineered longitudinal bureau data and pricing inputs for economist-led research on long-term auto-loan risk and pricing; developed and tested CECL/lifetime-PD approaches; independently recalculated and validated evidence. Delivered Tableau views and explanations to support investigation and review. Research contributions were acknowledged in the *Journal of Credit Risk* and an OCC working paper. Research support is distinct from final model, publication or supervisory ownership.

**U.S. Census Bureau:** optimized Annual Capital Expenditures Survey (ACES) and Annual Retail Trade Survey (ARTS) cycles through analytical products directing analysts toward high-impact nonresponse follow-up and data validation. Coordinated a six-analyst nightly ACES production workflow and handled processing and data-quality escalations; ARTS workbooks supported on-demand analysis. Managers could use industry and company views to monitor progress, reallocate resources and communicate results.

The recurring thread is practical: **make the data usable, challenge the method, explain the result and preserve the next person's ability to act on it.**

**Professional recommendations:** [Read letters from 11 colleagues](Andrew_R_Goad_Recommendation_Letters.pdf) on analytical rigor, delivery, partnership and mentoring. Reference contact details available upon request.

**Performance record:** [Review six annual ratings and selected manager feedback](https://github.com/andrew-goad/andrew-goad/blob/main/Andrew_R_Goad_Performance_Review_Summary.pdf), including Exceeds ratings in 2020, 2022 and 2025 and comments on analytical judgment, credit-reporting expertise, delivery and mentoring.

**Entrepreneurial experience · Pittsburgh #GoadLife:** I launched a Pittsburgh short-term rental in March 2025, generating $70K+ in gross bookings as of September 2026. I have maintained [Airbnb Superhost](https://airbnb.com/h/pittsburgh-goadlife) and [Vrbo Premier Host](https://www.vrbo.com/4496537) recognition continuously since September 2025. I manage the property remotely, coordinating local housekeeping, landscaping and maintenance vendors, and use AI to assist with guest feedback, supply reorders, pricing and accounting.

## How I work

**Build and review:** SAS · SQL/Teradata · Python · Tableau; professional Power BI report use and validation. Independent portfolio development includes PostgreSQL, Power BI/Power Query/DAX and interactive Tableau scenario review.  
**Challenge:** source and output reconciliation · benchmark/challenger comparisons · sensitivity analysis · model diagnostics.  
**Deliver:** requirements and code · usable analytical views · executive interpretation · documented operating handoffs.

I use AI to accelerate implementation, testing, documentation and iteration while retaining responsibility for requirements, analytical judgment, validation and final acceptance. I publish business requirements, validation evidence and AI conversation records alongside the code so reviewers can examine and challenge the development process—not just the finished product. **TRUTH made visible.** Project-specific sources distinguish implemented capability, demonstrated runs, review qualifications and future work. Synthetic examples do not establish employer deployment, commercial adoption or realized customer outcomes.

**Let’s connect about senior analytics, credit strategy, decision systems and analytical product leadership.** [LinkedIn][linkedin] · [All repositories][github]

[msbf-research]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/
[msbf-experiment]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/experiment
[msbf-guide]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/PROJECT_GUIDE.html
[msbf-merchant]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/repayment
[msbf-scale]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#25000/repayment
[msbf-reports]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#25000/reports
[msbf-downloads]: https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/tag/msbf-research-assets-2026-11
[msbf-mechanics]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/mechanics
[msbf-sources]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/sources
[msbf-architecture-film]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/project
[msbf-evidence]: https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/evidence/index.html
[msbf-merchant-chart]: https://raw.githubusercontent.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/0a30e5d67fe1599a98c60607c3e358ec0f25c4e2/research-site/figures/merchant_462_receivable.png
[msbf]: https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator
[msbf-presentation]: https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/tree/main/docs/presentation
[cds]: https://github.com/andrew-goad/credit_decisioning_strategy
[ssf]: https://github.com/andrew-goad/survival-strategy-framework
[err]: https://github.com/andrew-goad/enterprise-reconciliation-reporting
[tvm]: https://github.com/andrew-goad/financial-tvm-optimization
[icr]: https://github.com/andrew-goad/insurance-coverage-reconciliation
[metro2]: https://github.com/andrew-goad/metro2-remediation-sandbox
[fdi]: https://github.com/andrew-goad/forensic-data-integrity
[linkedin]: https://www.linkedin.com/in/andrewrgoad
[github]: https://github.com/andrew-goad?tab=repositories
[cds-explorer]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/module1_v1_v2_release_impact_explorer.png
[cds-explorer-image]: https://raw.githubusercontent.com/andrew-goad/credit_decisioning_strategy/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/module1_v1_v2_release_impact_explorer.png
[cds-executive]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/module1_v1_v2_release_validation_executive_summary.png
[cds-executive-image]: https://raw.githubusercontent.com/andrew-goad/credit_decisioning_strategy/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/module1_v1_v2_release_validation_executive_summary.png
[ssf-scenarios]: https://github.com/andrew-goad/survival-strategy-framework/blob/620991e428942b0cc09faaafc111670ad35deca2/outputs/baseline_vs_scenario_survival.png
[ssf-scenarios-image]: https://raw.githubusercontent.com/andrew-goad/survival-strategy-framework/620991e428942b0cc09faaafc111670ad35deca2/outputs/baseline_vs_scenario_survival.png
[cds-pbix]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/Module1_V1_V2_Release_Validation.pbix
[cds-workstreams]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/docs/Enterprise_Credit_Decisioning_Simulator_Module1_Synthetic_Application_Risk_Engine_BRD_v2.0.pdf
[cds-validation]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_1_Synthetic_Application_%26_Risk_Modeling_Engine/v2.0/tests/Enterprise_Credit_Decisioning_Simulator_Module1_Validation_Summary_v2.0.pdf
[cds-campaign]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_2_Credit_Policy_Strategy_%26_Decision_Outcome_Simulation_Engine/v1.0/outputs/module2_credit_policy_strategy_decision_outcome_simulation_engine_v1.0_OUTPUT_strategy_run_campaign_registry.csv
[cds-architecture]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/1361046fa7f4e61dfa4cfc6105577e50f53af083/Module_2_Credit_Policy_Strategy_%26_Decision_Outcome_Simulation_Engine/v1.0/docs/Enterprise%20Credit%20Decisioning%20Strategy%20Module%202%20Architecture.png
[ssf-technical]: https://github.com/andrew-goad/survival-strategy-framework/blob/620991e428942b0cc09faaafc111670ad35deca2/outputs/Technical_Model_Evidence.pdf
[ssf-validation]: https://github.com/andrew-goad/survival-strategy-framework/blob/620991e428942b0cc09faaafc111670ad35deca2/tests/Survival_Strategy_Framework_Validation_Summary.pdf
[ssf-calibration]: https://github.com/andrew-goad/survival-strategy-framework/blob/620991e428942b0cc09faaafc111670ad35deca2/outputs/calibration_metrics.csv
[ssf-source]: https://github.com/andrew-goad/survival-strategy-framework/blob/620991e428942b0cc09faaafc111670ad35deca2/src/survival_strategy_framework.py
[ssf-executive]: https://github.com/andrew-goad/survival-strategy-framework/blob/620991e428942b0cc09faaafc111670ad35deca2/outputs/Survival_Strategy_Deck.pptx
[metro2-generator]: https://github.com/andrew-goad/metro2-remediation-sandbox/blob/1201adcc0b3a74a0f81e8f456a9e3d901f0aaca7/src/module_01_metro2_synthetic_portfolio_generator.sql
[metro2-treatment]: https://github.com/andrew-goad/metro2-remediation-sandbox/blob/1201adcc0b3a74a0f81e8f456a9e3d901f0aaca7/src/module_02_metro2_remediation_engine.sql
[fdi-source]: https://github.com/andrew-goad/forensic-data-integrity/blob/6654869c244e74eaaad9794e3130c6151b9882a2/src/forensic_diagnostic_engine.py
[err-guide]: https://github.com/andrew-goad/enterprise-reconciliation-reporting/blob/a6f8c2dfeefe24b0489094b5e619fc48fdf7b272/docs/reconciliation_learning_aid.sas
[err-source]: https://github.com/andrew-goad/enterprise-reconciliation-reporting/blob/a6f8c2dfeefe24b0489094b5e619fc48fdf7b272/src/enterprise_reconciliation_diagnostic.sas
[icr-source]: https://github.com/andrew-goad/insurance-coverage-reconciliation/blob/9fd3b4dd83aeb9466600656d7b7b1ae5257fba79/src/policy_coverage_reconciliation.sas
[tvm-source]: https://github.com/andrew-goad/financial-tvm-optimization/blob/81cc82ef88e022830c5ec862c5dcb582380b3ce2/src/high_scale_tvm_engine.sas

[hitl-report]: https://github.com/andrew-goad/andrew-goad/blob/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/Human_in_the_Loop_Analytical_Leadership.pdf
[hitl-carousel]: https://github.com/andrew-goad/andrew-goad/blob/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/Human_in_the_Loop_Analytical_Leadership_LinkedIn_Carousel.pdf
[hitl-mandate]: https://github.com/andrew-goad/andrew-goad/blob/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/HITL_Page_02_Operating_Mandate.png
[hitl-mandate-image]: https://raw.githubusercontent.com/andrew-goad/andrew-goad/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/HITL_Page_02_Operating_Mandate.png
[hitl-method]: https://github.com/andrew-goad/andrew-goad/blob/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/HITL_Page_33_Reusable_Method.png
[hitl-method-image]: https://raw.githubusercontent.com/andrew-goad/andrew-goad/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/HITL_Page_33_Reusable_Method.png
[hitl-reconcile]: https://github.com/andrew-goad/andrew-goad/blob/03cbea711f1b3d06ce1b77599286eb700dedb313/Human_in_the_Loop_Analytical_Leadership/HITL_Page_28_Verify_and_Reconcile.png

[chat-continuity-report]: When_the_Chat_Ends_the_Work_Continues/When_the_Chat_Ends_Case_Study.pdf
[chat-continuity-cover]: When_the_Chat_Ends_the_Work_Continues/Chat_Continuity_Page_01_Cover.png
[chat-continuity-correction]: When_the_Chat_Ends_the_Work_Continues/Chat_Continuity_Page_17_Verify_the_Correction.png
[chat-continuity-method]: When_the_Chat_Ends_the_Work_Continues/Chat_Continuity_Page_24_Reusable_Method.png
[chat-continuity-results]: When_the_Chat_Ends_the_Work_Continues/Chat_Continuity_Page_25_Controls_and_Campaign_Evidence.png
[cds-handoff-guide]: https://github.com/andrew-goad/credit_decisioning_strategy/blob/main/Chat_History/HANDOFF_READING_GUIDE.md
[cds-chat-history]: https://github.com/andrew-goad/credit_decisioning_strategy/tree/main/Chat_History
