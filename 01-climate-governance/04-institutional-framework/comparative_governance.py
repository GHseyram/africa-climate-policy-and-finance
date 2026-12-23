"""Generate the Exercise 8B governance diagram with Graphviz."""
from pathlib import Path
from graphviz import Digraph

bodies = {
    "COP": ("UNFCCC | Article 7", "Berlin, 1995", "Convention implementation", "#16324F"),
    "CMP": ("Kyoto Protocol | Article 13", "Montreal, 2005", "Kyoto commitments", "#2878B5"),
    "CMA": ("Paris Agreement | Article 16", "Marrakech, 2016", "Paris Agreement implementation", "#16856B"),
}

def build():
    dot = Digraph("Comparative_Governance")
    dot.attr(rankdir="TB", bgcolor="white", pad="0.5", nodesep="0.6",
             ranksep="0.7", dpi="120", fontname="DejaVu Sans Bold", fontsize="22",
             fontcolor="#16324F", label="COMPARATIVE CLIMATE GOVERNANCE FRAMEWORK", labelloc="t")
    dot.attr("node", shape="box", style="rounded,filled", fontname="DejaVu Sans",
             fontsize="12", margin="0.20,0.15", penwidth="1.5")
    dot.attr("edge", color="#64748B", penwidth="1.5", arrowsize="0.8")
    dot.node("A", "UN Climate Change Conference", fillcolor="#16324F",
             fontcolor="white", color="#16324F")
    for body, (agreement, location, responsibility, color) in bodies.items():
        dot.node(body, f"{body}\n{agreement}", fillcolor=color, fontcolor="white", color=color)
        dot.node(body+"_details", f"First meeting\n{location}\n\n{responsibility}",
                 fillcolor="#F1F5F9", fontcolor="#16324F", color=color)
        dot.edge("A", body)
        dot.edge(body, body+"_details")
    return dot

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    dot = build()
    dot.save(str(folder / "comparative_governance.gv"))
    for fmt in ("png", "svg", "pdf"):
        (folder / f"comparative_governance.{fmt}").write_bytes(dot.pipe(format=fmt))
