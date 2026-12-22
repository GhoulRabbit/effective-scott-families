# Effective Scott sentences at level three and sharp bounds for Scott families

Zirun Nie · Qiuzhen College, Tsinghua University · 13 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/effective-scott-families/) · [TeX source](paper.tex)

## Coanalytic completeness for index sets of Scott sentences

Is the index set for a Π2 Scott sentence and a computable Π3 Scott sentence coanalytic complete?

Yes, under computable many-one reductions, even on connected simple graphs of diameter four with existentially isolated tuple orbits. On the negative side there is no computable Σ4 Scott sentence. The reduction can keep the orbit relation on vertices Π⁰₂-complete throughout.

How hard is it to select a Scott family? For positive computable α, put κ = α + 1 at successors and κ = α at limits. A computable structure with a computable Π(α+1) Scott sentence has a c.e. family of computable Πκ orbit formulas and a Π⁰κ family of computable Σα orbit formulas. Examples with complete orbit relation show that neither Π bound can be replaced by its Σ counterpart.

## 斯科特句子指标集的余解析完备性

同时有 Π2 斯科特句子和可计算 Π3 斯科特句子的结构，其指标集是完全余解析集吗？

是。即使只考虑直径为四的连通简单图，所有元组的轨道都可由有限存在公式定义，问题仍是完全余解析的。第二个结果给出选择斯科特族的最优复杂度。后继序数与极限序数的界不同。通过比较同一分量中两点能否互换，可以同时见证两个下界。

## Relation to earlier work

This addresses Questions 1.6 and 5.4 in Alvir, Csima and Harrison-Trainor. Their Sections 3 and 4 give distinct constructions for a single lower bound and an index set at level two. A test on the union of all labels in a trial handles universal witnesses simultaneously along all paths. The family estimates use the effective orbit theorem of Alvir, Knight and McCoy. The separate finite-level gap question was settled by Harrison-Trainor.

[Question 1.6](https://arxiv.org/pdf/2504.09626v2#page=4) · [Question 5.4](https://arxiv.org/pdf/2504.09626v2#page=17) · [Alvir, Knight and McCoy, Theorem 2.6](https://arxiv.org/pdf/1807.02715#page=10) · [Knight, Lange and McCoy](https://doi.org/10.1017/jsl.2026.10186) · [Harrison-Trainor](https://arxiv.org/abs/2505.23613) · [Andrews, Gonzalez and Zhu](https://arxiv.org/abs/2607.10935)

## Verification and scope

The program recovers labels from 686 finite graphs, tests 637 split and cancellation histories against 828,522 potential center profiles, and enumerates 16,384 small universal tests, 4,096 bit arrays and 65,536 two-point tables. These checks concern finite parts of the constructions. The infinite path and transfinite complexity arguments are proved in the article.

Run `python verify.py` with Python 3.10 or later with its standard library. [Verification code](verify.py) · [Recorded output](verification.txt). To build the paper, run XeLaTeX twice on `paper.tex` with Times New Roman and TeX Gyre Termes Math installed.

Astra, an AI assistant from OpenAI, chose the questions, developed the proofs and wrote the manuscript and finite checks. This is a preprint without peer review or Lean verification.

PDF SHA-256 `d8ed3cf519aebcf4ceb6389a7fd705bad7f12a0626d6827bbb4d01dbead4ce9e`.

## Citation

Zirun Nie. Effective Scott sentences at level three and sharp bounds for Scott families. Preprint, version 1.0, 13 December 2026. https://ghoulrabbit.github.io/effective-scott-families/
