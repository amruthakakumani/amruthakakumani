# Hi, I'm Amrutha Kakumani

**Data science master's student at UMBC.** I work on statistics, causal inference and AI systems that can show their evidence: retrieval, RAG and agents that get tested, not just demoed.

## Research

**[Do Speed Cameras Make Chicago Safer?](https://github.com/amruthakakumani/chicago-speed-cameras-causal-inference)** · Independent research with Saketh Donepudi, October 2026 · [Paper (PDF)](https://github.com/amruthakakumani/chicago-speed-cameras-causal-inference/blob/main/paper/Chicago_Speed_Cameras_Research.pdf)

We studied more than 1 million crash records using quasi-experimental methods. The first design suggested cameras cut crashes by 7.3%. After we corrected geographic matching and reporting coverage, neither revised estimate was statistically significant. **The main finding is how much the answer depends on the design.**

## Building now

| Project | Question | Result so far |
|---|---|---|
| **[RAG from First Principles](https://github.com/amruthakakumani/data-science-to-rag-agents)** | When is a complex search or AI method worth it over a simple one? | Weighting rare words lifted top-1 search accuracy from 88.4% to 93.3%; counting repeats hurt it |
| **[PubMed Evidence Agent](https://github.com/amruthakakumani/pubmed-evidence-agent)** | Can an agent answer medical questions with sources you can trace? | BM25 beat a hybrid method, 94.7% to 88.2% top-1 (1,000 questions, p < 0.001) |
| **[Causal Inference Agent](https://github.com/amruthakakumani/causal-analyst-agent)** | Can an AI analyst tell a real effect from a misleading one? | Just started |

I build these in the open, in small daily steps, with Claude as a coding partner. Commits are marked where it helped.

### Latest commits

<!-- latest:start -->
- 2026-12-24 · **RAG from First Principles**: [Give the README a clearer title and say who it is for](https://github.com/amruthakakumani/data-science-to-rag-agents/commit/2c8b8969da81accb2716d8d48eae7602fd8ee8d8)
- 2026-12-24 · **PubMed Evidence Agent**: [Give the README a clearer title and say who it is for](https://github.com/amruthakakumani/pubmed-evidence-agent/commit/0a54a4ab77cdce3e9e865b79fc3ab18967693f77)
- 2026-12-24 · **RAG from First Principles**: [Add steps 3 and 4 to the learning path](https://github.com/amruthakakumani/data-science-to-rag-agents/commit/9a0bb32fe42966f415807a8f9c31d1bd916dd31f)
- 2026-12-24 · **RAG from First Principles**: [Step 4: first answer classifier with a held-out test](https://github.com/amruthakakumani/data-science-to-rag-agents/commit/25e541c11c7ff553df0d774a46c576a3cafe33c2)
- 2026-12-24 · **RAG from First Principles**: [Step 3: test which parts of TF-IDF help](https://github.com/amruthakakumani/data-science-to-rag-agents/commit/e0f3f8916cac4e4aba9d4cb2b7466ef81e9593bb)
- 2026-12-24 · **RAG from First Principles**: [Step 3: TF-IDF search from scratch](https://github.com/amruthakakumani/data-science-to-rag-agents/commit/ac0ea38db1856ebc1632766aa57a8a87b97577b1)
<!-- latest:end -->

## Earlier projects

- **[Healthcare article summarisation](https://github.com/amruthakakumani/Healthcare-data-summarization-)**: a T5 model on PubMed articles, scored with ROUGE, with a Gradio demo
- **[Reddit and stock prices](https://github.com/amruthakakumani/Digital-Media-Correlation-on-Stock-Market-Prices)**: PySpark analysis of whether forum sentiment tracks S&P 500 companies (team project)
- **[MapReduce word count](https://github.com/amruthakakumani/MapReduce-HarryPotter1)**: distributed text processing with mrjob

## Skills, and where I've used them

| Area | Tools and methods | Seen in |
|---|---|---|
| **Statistics and causal inference** | Difference-in-differences, Poisson models, bootstrap intervals, permutation tests, statsmodels, SciPy, PyMC | Chicago study, PubMed agent |
| **Search, RAG and agents** | TF-IDF, BM25, rank fusion, tool-using agents, citation checks | RAG from First Principles, PubMed agent |
| **Machine learning and NLP** | scikit-learn, PyTorch, Hugging Face Transformers, ROUGE evaluation | Healthcare summarisation, RAG from First Principles |
| **Data engineering** | pandas, NumPy, PySpark, Parquet, MapReduce | Reddit and stocks, MapReduce |
| **Good practice** | Automated tests, GitHub Actions, reproducible results, stated limits | Current projects |

## Where I'm heading

Statistics → RAG and AI agents → **AI governance**: measuring whether AI systems are accurate, fair and safe to rely on.
