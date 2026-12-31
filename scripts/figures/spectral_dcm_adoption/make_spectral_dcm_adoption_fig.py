"""Generate the three-panel spectral DCM adoption figure.

Reads the final, screened paper set from the workbook's ``included`` worksheet
and writes PDF and SVG versions of the figure.
"""
import collections
import math
import pathlib
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Patch
from openpyxl import load_workbook

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FIGURE_DIR = ROOT / "figures" / "spectral_dcm_adoption"
SPEC_PATH = HERE / "figure1_spectral_dcm_adoption_specification.md"
CAPTION_PATH = HERE / "figure1_spectral_dcm_adoption_caption.tex"
_wb = load_workbook(HERE / "spectral_dcm_papers_2014_2026.xlsx", read_only=True, data_only=True)
_ws = _wb["included"]
_vals = list(_ws.iter_rows(values_only=True))
_header = _vals[0]
_title_column = _header.index("title")
rows = [dict(zip(_header, r)) for r in _vals[1:] if r[_title_column]]
_all_vals = list(_wb['all'].iter_rows(values_only=True))
all_rows = [dict(zip(_all_vals[0], r)) for r in _all_vals[1:] if r[2]]
_wb.close()
assert all(r['screened manually'] == 'yes' for r in rows)
assert not any(str(r.get('screening notes', '')).lower().startswith('exclude') for r in rows)
assert len({r['doi'] for r in rows}) == len(rows)
assert {r['doi'] for r in rows} == {r['doi'] for r in all_rows if r['status'] == 'included'}
print("rows read from 'included' tab:", len(rows))

# ---- palette -----------------------------------------------------------------------------
BLUE, PINK = "#2a78d6", "#e87ba4"
ORANGE = "#eb6834"
INK, INK2 = "#0b0b0b", "#52514e"
GRID, SPINE = "#e6e5e1", "#c9c8c3"

for fam in ("Arial", "Helvetica", "DejaVu Sans"):
    if any(f.name == fam for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = fam
        break
BASE_FS = 12
AXIS_LABEL_FS = 12
plt.rcParams.update({"font.size": BASE_FS, "axes.labelsize": AXIS_LABEL_FS, "axes.edgecolor": SPINE, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "pdf.fonttype": 42, "svg.fonttype": "none"})
TICK_FS = 12
A_B_Y_TEXT_FS = 12
VALUE_FS = 12
HEADING_FS = 12
LEGEND_FS = 12
TICK_LENGTH = 2.5
TICK_WIDTH = 0.6
GRID_WIDTH = 0.6

# ---- data -------------------------------------------------------------------------------
# The included set distinguishes empirical clinical/applied studies from technical methods
# papers. Panel C uses all empirical papers; panels A and B include both paper types.
rows_emp = [r for r in rows if r["paper_type"] == "empirical"]
rows_methods = [r for r in rows if r["paper_type"] == "methods"]
print("empirical:", len(rows_emp), "| methods:", len(rows_methods))

START_YEAR, END_YEAR = 2014, 2026
COVERAGE_END = "December 2026"
years = list(range(START_YEAR, END_YEAR + 1))
counts_all = collections.Counter(int(r["year"]) for r in rows)  # panel a: empirical + methods combined
e_all = [counts_all[y] for y in years]

counts = collections.Counter(int(r["year"]) for r in rows_emp)  # panel b empirical curve: empirical only
e = [counts[y] for y in years]
cum_e = [sum(e[: i + 1]) for i in range(len(e))]

counts_m = collections.Counter(int(r["year"]) for r in rows_methods)
m = [counts_m[y] for y in years]
cum_m = [sum(m[: i + 1]) for i in range(len(m))]

HEALTHY = {"healthy adults", "healthy aging", "healthy development", "healthy adolescents",
           "not applicable (software)", "not applicable"}
publication_status_counts = collections.Counter(r.get("publication_status", "") for r in rows)
n_preprints = sum(n for status, n in publication_status_counts.items() if status.startswith('Preprint'))
n_journals = publication_status_counts.get('Journal publication', 0)
n_proceedings = sum(n for status, n in publication_status_counts.items() if status.startswith('Conference'))
assert n_preprints + n_journals + n_proceedings == len(rows)
population_class_counts = collections.Counter(r.get("population_class", "") for r in rows_emp)
n_healthy = population_class_counts.get("Healthy-only cohort (as reported in the study population label)", 0)


def ranked_counts(rowset, key, keep, min_n):
    """-> [(label, n)] sorted by n desc, then label."""
    c = collections.Counter()
    for r in rowset:
        if not keep(r):
            continue
        c[key(r)] += 1
    out = [(k, n) for k, n in c.items() if n >= min_n]
    return sorted(out, key=lambda t: (-t[1], t[0]))


PANEL_C_TOP_N = 15
# Short display labels for panel C.
COND_SHORT = {
    "Parkinson's disease": "Parkinson's",
    "Huntington's disease": "Huntington's",
    "chronic low back pain": "low back pain",
    "mild cognitive impairment": "MCI",
    "internet gaming disorder": "IGD",
    "traumatic brain injury": "TBI",
    "disorders of consciousness": "consciousness*",
    "consciousness": "consciousness*",
    "obsessive-compulsive disorder": "OCD",
}
# Combine equivalent display labels, then select the top N (ties alphabetical).
cond_top = ranked_counts(
    rows_emp,
    lambda r: COND_SHORT.get(r["clinical_condition"], r["clinical_condition"]),
    lambda r: r["clinical_condition"] not in HEALTHY,
    1,
)[:PANEL_C_TOP_N]
# ---- layout (normalized figure coordinates) -----------------------------------------------
FIG_W, FIG_H, FIG_DPI = 9.5, 7.5, 300
PANEL_H = 0.27
PANEL_A_Y = 0.640
PANEL_C_Y = 0.170
PANEL_HEADING_A_Y = 0.940
PANEL_HEADING_C_Y = 0.470
HEADING_TEXT_OFFSET = 0.027
fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=FIG_DPI)
MARGIN_X = 0.085
RIGHT_MARGIN = 0.035
PANEL_W = 0.36
PANEL_B_X = 1 - RIGHT_MARGIN - PANEL_W
PANEL_C_W = 1 - MARGIN_X - RIGHT_MARGIN
EDGE_COLOR = "white"
BAR_EDGE_WIDTH = 0.8
FINAL_MARKER_EDGE_WIDTH = 1.2
A_BAR_WIDTH, A_YMAX, A_TOTAL_OFFSET = 0.72, 70, 0.9
A_Y_TICK_STEP = 10
B_YMAX, B_XMIN, B_XMAX_OFFSET = 350, -0.5, 1.3
B_Y_TICK_STEP = 50
B_LINE_WIDTH, B_MARKER_SIZE, B_FINAL_MARKER_SIZE = 1.8, 3.6, 4.6
B_ENDPOINT_X_OFFSET = 0.35
C_BAR_WIDTH = 0.66
C_TEXT_FS = 12
C_Y_TICK_STEP = 5
C_YMAX = max(35, C_Y_TICK_STEP * math.ceil(1.12 * max(n for _, n in cond_top) / C_Y_TICK_STEP))
C_XMIN, C_XMAX_OFFSET = -0.6, 0.4
C_LABEL_ROTATION, C_VALUE_OFFSET = 50, 0.015
X_LABEL_ROTATION = 60
LEGEND_X, LEGEND_Y = 0.36, 0.550
LEGEND_HANDLE_LENGTH, LEGEND_TEXT_PAD = 1.2, 0.4
LEGEND_COLUMN_SPACING = 1.2
TOTAL_LABEL_GAP = 0.001
axa = fig.add_axes([MARGIN_X, PANEL_A_Y, PANEL_W, PANEL_H])
axb = fig.add_axes([PANEL_B_X, PANEL_A_Y, PANEL_W, PANEL_H])
# Panel C spans the combined horizontal extent of panels A and B.
axc = fig.add_axes([MARGIN_X, PANEL_C_Y, PANEL_C_W, PANEL_H])


def clean(axis, grid_axis):
    for s in ("top", "right"):
        axis.spines[s].set_visible(False)
    axis.tick_params(length=TICK_LENGTH, width=TICK_WIDTH, labelsize=TICK_FS)
    axis.grid(axis=grid_axis, color=GRID, linewidth=GRID_WIDTH)
    axis.set_axisbelow(True)


xt = [str(y) for y in years]
x = list(range(len(years)))

# a: papers per year, stacked: empirical (bottom) + methods (top) ---------------------------
clean(axa, "y")
axa.tick_params(axis="y", labelsize=A_B_Y_TEXT_FS)
axa.bar(x, e, width=A_BAR_WIDTH, color=BLUE, edgecolor=EDGE_COLOR, linewidth=BAR_EDGE_WIDTH)
axa.bar(x, m, width=A_BAR_WIDTH, bottom=e, color=PINK, edgecolor=EDGE_COLOR, linewidth=BAR_EDGE_WIDTH)
assert [a + b for a, b in zip(e, m)] == e_all
for xi, t in zip(x, e_all):
    axa.text(xi, t + A_TOTAL_OFFSET, str(t), ha="center", va="bottom", fontsize=VALUE_FS, color=INK2)
axa.set_xticks(x)
axa.set_xticklabels(xt, rotation=X_LABEL_ROTATION, ha="right", rotation_mode="anchor", fontsize=TICK_FS)
axa.set_ylabel("Count", fontsize=A_B_Y_TEXT_FS)
axa.set_ylim(0, A_YMAX)
axa.set_yticks(range(0, A_YMAX + 1, A_Y_TICK_STEP))

# b: cumulative -- empirical and methods share one y-axis ----------------------------------
clean(axb, "y")
axb.tick_params(axis="y", labelsize=A_B_Y_TEXT_FS)
for ys, col in ((cum_e, BLUE), (cum_m, PINK)):
    axb.plot(x, ys, color=col, linewidth=B_LINE_WIDTH, marker="o", markersize=B_MARKER_SIZE, markerfacecolor=col,
              markeredgecolor=EDGE_COLOR, markeredgewidth=TICK_WIDTH, clip_on=False)
    # Hollow marker identifies the endpoint of the search coverage.
    axb.plot([x[-1]], [ys[-1]], marker="o", markersize=B_FINAL_MARKER_SIZE, markerfacecolor=EDGE_COLOR, markeredgecolor=col, markeredgewidth=FINAL_MARKER_EDGE_WIDTH)
    axb.text(x[-1] + B_ENDPOINT_X_OFFSET, ys[-1], str(ys[-1]), color=col, fontsize=VALUE_FS, va="center")
axb.set_xlim(B_XMIN, len(years) - 1 + B_XMAX_OFFSET)
axb.set_xticks(x)
axb.set_xticklabels(xt, rotation=X_LABEL_ROTATION, ha="right", rotation_mode="anchor", fontsize=TICK_FS)
axb.set_ylabel("Cumulative count", fontsize=A_B_Y_TEXT_FS)
axb.set_ylim(0, B_YMAX)
axb.set_yticks(range(0, B_YMAX + 1, B_Y_TICK_STEP))

shared_legend = fig.legend(
    handles=[
        Patch(facecolor=BLUE, edgecolor=EDGE_COLOR, label="Empirical"),
        Patch(facecolor=PINK, edgecolor=EDGE_COLOR, label="Methods"),
    ],
    loc="upper left", bbox_to_anchor=(LEGEND_X, LEGEND_Y),
    ncol=2, frameon=False, fontsize=LEGEND_FS, handlelength=LEGEND_HANDLE_LENGTH,
    handletextpad=LEGEND_TEXT_PAD, columnspacing=LEGEND_COLUMN_SPACING, borderaxespad=0.0,
)
fig.canvas.draw()
legend_bbox = shared_legend.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
fig.text(legend_bbox.x1 + TOTAL_LABEL_GAP, (legend_bbox.y0 + legend_bbox.y1) / 2,
         "(total = %d)" % len(rows), fontsize=LEGEND_FS, va="center", ha="left")


# c: ranked vertical bars -----------------------------------------------------------------
def ranked(axis, items, ymax, color, rot=40):
    clean(axis, "y")
    axis.tick_params(axis="both", labelsize=C_TEXT_FS)
    idx = range(len(items))
    axis.bar(idx, [i[1] for i in items], width=C_BAR_WIDTH, color=color, edgecolor=EDGE_COLOR, linewidth=BAR_EDGE_WIDTH)
    for i, (_, n) in zip(idx, items):
        axis.text(i, n + ymax * C_VALUE_OFFSET, str(n), ha="center", va="bottom", fontsize=C_TEXT_FS, color=INK2)
    axis.set_xticks(list(idx))
    axis.set_xticklabels([i[0] for i in items], rotation=rot, ha="right", rotation_mode="anchor",
                         fontsize=C_TEXT_FS)
    axis.set_xlim(C_XMIN, len(items) - C_XMAX_OFFSET)
    axis.set_ylim(0, ymax)
    axis.set_yticks(range(0, ymax + 1, C_Y_TICK_STEP))
    axis.set_ylabel("Count", fontsize=C_TEXT_FS)
    axis.tick_params(axis="x", length=0)
    axis.grid(axis="x", visible=False)


ranked(axc, cond_top, C_YMAX, ORANGE, rot=C_LABEL_ROTATION)

# ---- panel letters and titles -------------------------------------------------------------
heads = {"a": (MARGIN_X, PANEL_HEADING_A_Y, "Papers per year"), "b": (PANEL_B_X, PANEL_HEADING_A_Y, "Cumulative trend"),
         "c": (MARGIN_X, PANEL_HEADING_C_Y, "Clinical conditions")}
for letter, (px, py, title) in heads.items():
    fig.text(px, py, letter, fontsize=HEADING_FS, fontweight="bold", color=INK, ha="left", va="baseline")
    fig.text(px + HEADING_TEXT_OFFSET, py, title, fontsize=HEADING_FS, color=INK, ha="left", va="baseline")


def write_specification(output_path):
    """Write the markdown record from the same parameters used to draw the figure."""
    excluded = "; ".join(f"`{value}`" for value in sorted(HEALTHY))
    display_rows = "\n".join(
        f"| `{source}` | `{display}` |" for source, display in COND_SHORT.items()
    )
    spec = f"""# Figure 1: Spectral DCM adoption specification

This document is generated by `make_spectral_dcm_adoption_fig.py` and records the
parameters used to generate `{output_path.name}.pdf` and `.svg`.

## Data source and inclusion rules

| Parameter | Value |
|---|---|
| Workbook | `{(HERE / 'spectral_dcm_papers_2014_2026.xlsx').name}` |
| Worksheet | `included` |
| Record selection | Final manually screened included set; conference proceedings and author-excluded records omitted |
| Candidate records | {len(all_rows)} |
| Screening status | Manual screening complete for all {len(rows)} retained records |
| Years shown | {START_YEAR}–{END_YEAR} |
| Publication coverage through | {COVERAGE_END} |
| Included records | {len(rows)} total: {len(rows_emp)} `empirical`, {len(rows_methods)} `methods` |
| Panel A data | Empirical and methods papers |
| Panel B data | Separate cumulative empirical and methods curves |
| Panel C data | All {len(rows_emp)} empirical papers |
| Panel C selection | Top {PANEL_C_TOP_N} categories by empirical-paper count; ties resolved alphabetically |
| Panel C sorting | Descending count, then alphabetical |
| Panel C grouping | Equivalent display labels combined before ranking |
| Excluded from panel C | {excluded} |

## Record-level summary

| Audit item | Count | Interpretation |
|---|---:|---|
| Healthy-only empirical cohorts | {population_class_counts.get('Healthy-only cohort (as reported in the study population label)', 0)} | Study population is labeled as healthy participants only |
| Clinical, risk, or mixed empirical cohorts | {population_class_counts.get('Clinical, risk, or mixed cohort', 0)} | Primary population label is clinical, risk-related, or mixed |
| Preprints | {n_preprints} | Status refers to the version retained in the workbook; related journal versions are recorded in notes where known |
| Conference proceedings | {n_proceedings} | Excluded under the final screening criteria |
| Journal records | {n_journals} | Journal publication record; cohort subgroup composition is in the workbook |

The population classes are study-level categories, not participant totals. The
workbook links each record to its DOI/source and retains the underlying population
label and notes. The healthy-only count does not include healthy comparison groups
inside clinical or mixed-cohort studies.
Panel C uses all {len(rows_emp)} empirical papers. Category assignments follow the
author's screening notes; category counts are paper counts, not diagnosed
participant counts. The consciousness category includes one healthy-only study.

| Source label | Display label |
|---|---|
{display_rows}

## Canvas and layout

All positions below are normalized figure coordinates, with `(0, 0)` at the lower-left.

| Parameter | Value |
|---|---|
| Canvas | {FIG_W} × {FIG_H} inches |
| Rendering DPI | {FIG_DPI} |
| Left margin | `{MARGIN_X}` |
| Right margin | `{RIGHT_MARGIN}` |
| Panel A rectangle | `[x={MARGIN_X}, y={PANEL_A_Y}, width={PANEL_W}, height={PANEL_H}]` |
| Panel B rectangle | `[x={PANEL_B_X}, y={PANEL_A_Y}, width={PANEL_W}, height={PANEL_H}]` |
| Panel C rectangle | `[x={MARGIN_X}, y={PANEL_C_Y}, width={PANEL_C_W}, height={PANEL_H}]` |
| Panel A/B gap | `{PANEL_B_X - (MARGIN_X + PANEL_W):.3f}` |
| Panel C width | Spans from the left edge of A to the right edge of B |
| Heading A position | `(x={MARGIN_X}, y={PANEL_HEADING_A_Y})` |
| Heading B position | `(x={PANEL_B_X}, y={PANEL_HEADING_A_Y})` |
| Heading C position | `(x={MARGIN_X}, y={PANEL_HEADING_C_Y})` |
| Heading-to-plot spacing | A/B: `{PANEL_HEADING_A_Y - (PANEL_A_Y + PANEL_H):.3f}`; C: `{PANEL_HEADING_C_Y - (PANEL_C_Y + PANEL_H):.3f}` |
| Heading letter-to-title offset | `{HEADING_TEXT_OFFSET}` |
| Shared legend anchor | `(x={LEGEND_X}, y={LEGEND_Y})` |
| Shared legend arrangement | Compact horizontal legend |
| Shared legend entries | `Empirical`; `Methods`; `(total = {len(rows)})` |
| Gap before total | `{TOTAL_LABEL_GAP}`, positioned programmatically after the two-item legend |
| Divider bars | None |
| Canvas cropping | None |

## Panel-specific plotting parameters

### Panel A: papers per year

| Parameter | Value |
|---|---|
| Chart type | Stacked vertical bars |
| Stack order | Empirical bottom, methods top |
| Bar width | `{A_BAR_WIDTH}` |
| Bar edge | {EDGE_COLOR}, width `{BAR_EDGE_WIDTH}` |
| Y-axis range | `0` to `{A_YMAX}` |
| Y-axis tick interval | `{A_Y_TICK_STEP}` (8 labeled ticks) |
| Y-axis label | `Count` |
| Numeric annotations | Yearly total above each stack |
| Total-label vertical offset | `+{A_TOTAL_OFFSET}` data units |
| X labels | Years, rotated `{X_LABEL_ROTATION}°`, right-aligned |

### Panel B: cumulative trend

| Parameter | Value |
|---|---|
| Chart type | Two line curves with circular markers |
| Y-axis range | `0` to `{B_YMAX}` |
| Y-axis tick interval | `{B_Y_TICK_STEP}` (8 labeled ticks) |
| X-axis range | `{B_XMIN}` to `last_year_index + {B_XMAX_OFFSET}` |
| Y-axis label | `Cumulative count` |
| Line width | `{B_LINE_WIDTH}` |
| Regular marker size | `{B_MARKER_SIZE}` |
| Final marker | Size `{B_FINAL_MARKER_SIZE}`, hollow, white fill |
| Endpoint-label x-offset | `+{B_ENDPOINT_X_OFFSET}` data units |
| X labels | Years, rotated `{X_LABEL_ROTATION}°`, right-aligned |

### Panel C: clinical conditions

| Parameter | Value |
|---|---|
| Chart type | Ranked vertical bars |
| Bar width | `{C_BAR_WIDTH}` |
| Bar edge | {EDGE_COLOR}, width `{BAR_EDGE_WIDTH}` |
| Y-axis range | `0` to `{C_YMAX}` |
| Y-axis tick interval | `{C_Y_TICK_STEP}` ({C_YMAX // C_Y_TICK_STEP + 1} labeled ticks) |
| X-axis range | `{C_XMIN}` to `number_of_conditions - {C_XMAX_OFFSET}` |
| Y-axis label | `Count` |
| X labels | Rotated `{C_LABEL_ROTATION}°`, right-aligned |
| X-axis tick marks | Hidden |
| Vertical grid lines | Hidden |
| Numeric-label position | `count + {C_VALUE_OFFSET} of the y-axis maximum` |

## Typography

The first available family in this order is selected: Arial, Helvetica, DejaVu Sans.

| Text element | Size | Weight/style | Other settings |
|---|---:|---|---|
| Base Matplotlib font | `{BASE_FS} pt` | Normal | Default for unspecified text |
| Panel A/B y-axis labels | `{A_B_Y_TEXT_FS} pt` | Normal | Gray |
| Panel A/B y-axis tick labels | `{A_B_Y_TEXT_FS} pt` | Normal | Gray |
| Panel A/B x-axis tick labels | `{TICK_FS} pt` | Normal | Gray |
| Panel letters A/B/C | `{HEADING_FS} pt` | Bold | Dark ink |
| Panel titles | `{HEADING_FS} pt` | Normal | Dark ink |
| Panel A bar-value labels | `{VALUE_FS} pt` | Normal | Gray |
| Panel B endpoint labels | `{VALUE_FS} pt` | Normal | Matching series color |
| Shared legend labels | `{LEGEND_FS} pt` | Normal | Horizontal |
| Panel A/B x labels | `{TICK_FS} pt` | Normal | Rotated `{X_LABEL_ROTATION}°` |
| Panel C x/y tick labels | `{C_TEXT_FS} pt` | Normal | X labels rotated `{C_LABEL_ROTATION}°` |
| Panel C y-axis label | `{C_TEXT_FS} pt` | Normal | Gray |
| Panel C bar-value labels | `{C_TEXT_FS} pt` | Normal | Gray |
| PDF font embedding | TrueType | — | `pdf.fonttype=42` |
| SVG font handling | Text remains text | — | `svg.fonttype="none"` |

## Colors and styling

| Element | Value |
|---|---|
| Empirical | `{BLUE}` |
| Methods | `{PINK}` |
| Panel C bars | `{ORANGE}` |
| Main ink | `{INK}` |
| Secondary text and numeric annotations | `{INK2}` |
| Grid | `{GRID}` |
| Spines | `{SPINE}` |
| Top and right spines | Hidden |
| Grid line width | `{GRID_WIDTH}` |
| Tick length | `{TICK_LENGTH}` |
| Tick width | `{TICK_WIDTH}` |

## Outputs and regeneration

| Output | Status |
|---|---|
| `{output_path.name}.pdf` | Written |
| `{output_path.name}.svg` | Written |
| `{CAPTION_PATH.name}` | Written and synchronized with the manuscript caption |
| PNG output | Not written |

Regenerate from the project root with:

```bash
python3 scripts/figures/spectral_dcm_adoption/make_spectral_dcm_adoption_fig.py
```

The current generated counts are {len(rows)} total, {len(rows_emp)} empirical,
{len(rows_methods)} methods, and {len(cond_top)} displayed clinical conditions.
"""
    SPEC_PATH.write_text(spec, encoding="utf-8")


def write_caption():
    """Keep the standalone and manuscript captions tied to the plotted data."""
    caption = (
        r"\textbf{A lower-bound estimate of the adoption of spectral dynamic causal modeling for resting-state fMRI data analysis, 2014--December 2026.} "
        "We searched OpenAlex, OpenCitations, Europe PMC, Crossref, and Semantic Scholar for eligible studies, "
        "using keywords ``spectral dynamic causal modeling'', "
        "``resting state effective connectivity'', and ``resting state fMRI''. "
        f"The search yielded {len(all_rows):,} candidate records. "
        "The exact original query strings were not retained; the accompanying workbook documents a retrospective search audit. "
        "We first performed an automatic screening of these studies using LLMs and then manually screened all studies included in Figure 1. "
        "A paper was included if it used spectral DCM to analyze resting-state fMRI data, either as the primary or a secondary analysis. "
        f"The final set includes {n_journals} journal publications and {n_preprints} preprints, "
        f"which consists of {len(rows_emp)} empirical studies and {len(rows_methods)} method papers. "
        f"Of the empirical studies, {n_healthy} examined healthy-only cohorts and {len(rows_emp)-n_healthy} examined clinical, risk-related, or mixed cohorts. "
        r"\textbf{(a)} Annual paper counts, separated into empirical and methods papers. "
        r"\textbf{(b)} Cumulative counts for the two paper types. "
        rf"\textbf{{(c)}} The {PANEL_C_TOP_N} most frequently studied clinical conditions among the {len(rows_emp)} empirical studies. "
        "* Includes both disordered and altered states of consciousness. "
        "IGD, TBI, OCD, and MCI denote internet gaming disorder, traumatic brain injury, obsessive-compulsive disorder, and mild cognitive impairment, respectively. "
        r"The record-level Excel workbook for Figure 1 is in the code repository at \texttt{scripts/figures/spectral\_dcm\_adoption/spectral\_dcm\_papers\_2014\_2026.xlsx}."
    )
    CAPTION_PATH.write_text(caption + '\n', encoding='utf-8')
    manuscript = ROOT / 'corr_causation_map_decomposition-v2.tex'
    text = manuscript.read_text(encoding='utf-8')
    pattern = r'\\captionof\{figure\}\{\\textbf\{(?:Adoption|An? lower-bound estimate of the adoption) of spectral dynamic causal modeling.*?\}\s*(?=\\label\{fig:spectral_dcm_adoption\})'
    updated, count = re.subn(pattern, lambda _: r'\captionof{figure}{' + caption + '}\n', text, flags=re.S)
    assert count == 1, 'Expected exactly one Figure 1 caption'
    manuscript.write_text(updated, encoding='utf-8')


out = FIGURE_DIR / "figure1_spectral_dcm_adoption"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)
write_specification(out)
write_caption()
for ext in ("pdf", "svg"):
    fig.savefig(str(out) + "." + ext, dpi=FIG_DPI, facecolor="white")
print("saved", out)
print("totals by year (panel a, empirical+methods):", dict(zip(years, e_all)))
print("conditions shown:", len(cond_top), "| healthy:", n_healthy)
