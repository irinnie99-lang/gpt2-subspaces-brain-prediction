# Interpretable Subspaces and Brain Prediction in GPT-2

Yujie Luo · Neural Networks in Brains and Computers · Saarland University, 2026

Do some parts of GPT-2’s sentence representation predict brain activity during reading better than equally sized parts chosen at random? I used a published method called neighbour distance minimisation (NDM) to split the sentence representations from one layer of GPT-2 Small into 11 subspaces. For each subspace, I trained a regression model to predict readers’ fMRI responses and tested it on passages held out from training.

On the first set of 384 sentences, S04 beat its random controls for six of nine readers and S07 for eight of nine. On the second set of 243 sentences, each beat its controls for only one of six readers. Using principal component analysis (PCA) to select the same number of dimensions gave better predictions overall on both sets. [Read the full seminar report (PDF)](report/luo-nnbc-report.pdf).

![Figure 2. Brain prediction on 384 sentences. S04 and S07 are the only subspaces with a positive median difference from random controls.](figures/figure-2.png)

**How to read Figure 2.** The top panel compares each subspace (diamond) with 20 random subspaces of the same size (grey dots). The dashed line is the score for the full layer. In the bottom panel, each blue dot is one reader’s score for that subspace minus their average score across the random controls. The orange bar is the median across nine readers.

### Redraw the figure

From this folder, using Python 3.11, run

```sh
python -m pip install -r requirements.txt
python plot_figure.py
```

The script reads [the saved prediction scores](data/figure-2-scores.csv) and writes `figures/figure-2.png`. Each row contains one reader’s score for one condition, based on the correlation between predicted and measured fMRI responses. The figure can be redrawn on a laptop.

I used ChatGPT and Codex to help write and debug the analysis code, including the Python script that plots Figure 2 from the saved scores. [Appendix C of the report](report/luo-nnbc-report.pdf#page=15) describes how I used these tools throughout the project.

**Sources.** The subspaces come from [Huang and Hahn](https://openreview.net/forum?id=SI2OZJuvPO). The fMRI data come from [Pereira et al.](https://doi.org/10.1038/s41467-018-03068-4), using the release described by [Hadidi et al.](https://doi.org/10.1038/s41467-026-72253-7).
