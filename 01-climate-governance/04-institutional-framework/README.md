# Exercise 8B · Who makes climate decisions?

Seyram Amedede · Climate governance workshop

![Three treaty bodies, their mandates and first meetings](comparative_governance.svg)

The conference brings these meetings together. The arrows group sessions by treaty. Each body exercises its own mandate. A Convention Party that has joined Kyoto but has yet to join Paris can participate in COP and CMP decisions and attend the CMA as an observer.

## Reproduce the figure

Install [Graphviz](https://graphviz.org/download/) and ensure the dot executable is on your PATH. From this directory run

```bash
python -m pip install -r requirements.txt
python comparative_governance.py
```

The Python dictionary supplies the labels. The loop generates each branch and exports the [editable DOT file](comparative_governance.gv), [PNG](comparative_governance.png), [SVG](comparative_governance.svg) and [PDF](comparative_governance.pdf).

## Treaty sources

- [Convention, Article 7](https://unfccc.int/sites/default/files/convention_text_with_annexes_english_for_posting.pdf)
- [Kyoto Protocol, Article 13](https://unfccc.int/resource/docs/convkp/kpeng.html)
- [Paris Agreement, Article 16](https://unfccc.int/files/essential_background/convention/application/pdf/english_paris_agreement.pdf)

Independent, AI-assisted coursework based on the UN CC:Learn participant guide.
