# Ghana’s climate commitments under three international agreements

[Read the policy analysis](comparative-analysis.md) · [Inspect inputs](data/ghana-ndc.csv) · [Check sources](references.md) · [Open notebook](notebooks/ghana-ndc-analysis.ipynb)

**Research question** — How much of Ghana’s 2030 mitigation target depends on additional support, and what can country reporting tell us about delivery?

![Conditional shares](figures/conditional.svg)

## Reproduce the results

Run all cells in the notebook from this directory or the notebooks folder with a Python 3.9+ kernel. Alternatively, run `python notebooks/analyse.py` from this directory. The script uses only the Python standard library and regenerates the figure. The notebook runs the same script.

The CSV records positive reduction magnitudes in millions of tonnes of CO₂ equivalent. The target row is the sum of the first two rows. The reported row is a separate indicator with no measure count. See the [extraction notes](references.md) before updating any figures.
