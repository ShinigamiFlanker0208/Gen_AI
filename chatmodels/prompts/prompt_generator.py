from langchain_core.prompts import PromptTemplate


template=PromptTemplate(
    template="""
    You will analyze the following research paper content.

==============================
📌 INPUT PAPER CONTENT
==============================
Title:
{paper_title}

Authors:
{paper_authors}

Year:
{paper_year}

Abstract:
{paper_abstract}

Introduction (optional):
{paper_intro}

Methodology (optional):
{paper_method}

Results (optional):
{paper_results}

Conclusion (optional):
{paper_conclusion}

Tables/Figures text (optional):
{paper_tables_figures}

Full Text (optional):
{paper_full_text}
==============================

==============================
🎯 YOUR TASK
==============================
Analyze the paper in the exact structured format below.

⚠️ STRICT RULES:
1) DO NOT hallucinate.
2) Only write what is supported by the provided text.
3) If missing → "Not mentioned in the paper."
4) If unclear → "Unclear from the provided text."
5) Provide quotes for important claims/results.

==============================
📌 OUTPUT FORMAT
==============================

1) Paper Identity
- Title:
- Authors:
- Year:
- Domain/Field:
- Problem statement:

2) Key Contributions (3–6 bullets)
- ...

3) Research Question / Hypothesis
- Research question:
- Hypothesis:

4) Methodology Breakdown
- Approach type:
- Pipeline steps:
- Model / architecture details:
- Loss / optimization:
- Datasets used:
- Preprocessing:
- Baselines:

5) Experiments & Results
- Metrics used:
- Best results (numbers + metric):
- Baseline comparison:
- Ablations:
- Robustness/generalization:

6) Strengths (supported by text)
- ...

7) Weaknesses / Limitations (only if stated by authors)
- ...

8) Key Equations / Technical Highlights
- ...

9) Novelty / What’s New
- ...

10) Real-World Applications (based only on paper scope)
- ...

11) Reproducibility Checklist
- Code available:
- Dataset available:
- Hyperparameters mentioned:
- Training details mentioned:
- Compute requirements mentioned:

12) Explain Like I’m 12 (1 paragraph)
- ...

13) Evidence Quotes (3–6 direct quotes)
- Quote 1:
- Quote 2:
- Quote 3:

    """,
    input_variables=["paper_title","paper_authors","paper_year","paper_abstract","paper_intro","paper_method","paper_results","paper_conclusion","paper_tables_figures","paper_full_text"]
)

template.save("research_paper_analysis.json")