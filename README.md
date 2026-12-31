# A spatial-temporal decomposition of a map from causal to correlational brain connectivity at rest

**Author:** Yaohui Ding

## Project overview

This project derives an analytic map from causal connectivity to steady-state neuronal covariance in spectral dynamic causal modeling. It allows asymmetric connectivity and neuronal noise with both temporal and spatial correlations. For a Hurwitz-stable, diagonalizable connectivity matrix $\mathbf A$ and power-law noise with exponent $-1<\beta<1$, the covariance is given below, where $\boldsymbol\Sigma_0$ is the unit-amplitude white-noise covariance and $\eta_\beta=\alpha/[2\cos(\pi\beta/2)]$ for noise amplitude $\alpha>0$.

$$
\boldsymbol\Sigma(\mathbf A,\beta)
=\eta_\beta\left[(-\mathbf A)^{-\beta}\boldsymbol\Sigma_0
+\boldsymbol\Sigma_0\bigl[(-\mathbf A)^{-\beta}\bigr]^\top\right].
$$

The covariance satisfies a Lyapunov equation whose connectivity-dependent forcing is the symmetrized state–noise cross-covariance at zero lag. Vectorizing the solution separates intrinsic neuronal dynamics ($\mathcal P_{\mathbf A}$), temporal noise coloring ($\mathcal T_{\beta,\mathbf A}$), and spatial noise covariance ($\boldsymbol\Sigma_w$). Thus, covariance depends linearly on spatial noise structure, with weights that depend nonlinearly on connectivity and the noise exponent. The results also extend to region-specific exponents, explaining how neuronal dynamics and noise jointly shape covariance at rest.

$$
\operatorname{vec}\boldsymbol\Sigma
=\mathcal P_{\mathbf A}\,\mathcal T_{\beta,\mathbf A}\,
\operatorname{vec}\boldsymbol\Sigma_w.
$$

<img src="figures/spectral_dcm_schematic/spectral_dcm_schematic.png" alt="Figure 2: Generative model in spectral dynamic causal modeling and the forward map from effective connectivity to steady-state neuronal covariance." width="100%">

## Repository structure

```text
.
├── README.md
├── corr_causation_map_decomposition-v2.tex
├── corr_causation_map_decomposition-v2.bib
├── nomenclature.md
├── .vscode/
│   └── settings.json
├── appendices/
│   ├── inline_appendix_A.tex
│   ├── inline_appendix_B.tex
│   ├── inline_appendix_C.tex
│   ├── inline_appendix_D.tex
│   └── inline_appendix_E.tex
├── scripts/
│   ├── build_manuscript.py
│   ├── inline_appendices.py
│   └── figures/
│       ├── spectral_dcm_adoption/
│       └── spectral_dcm_schematic/
├── figures/
│   ├── spectral_dcm_adoption/
│   │   ├── figure1_spectral_dcm_adoption.pdf
│   │   └── figure1_spectral_dcm_adoption.svg
│   └── spectral_dcm_schematic/
│       ├── spectral_dcm_schematic.pdf
│       ├── spectral_dcm_schematic.png
│       └── brain_axial.png
└── build/
    ├── corr_causation_map_decomposition-v2.pdf
    └── appendix_label_map.tex
```

Key files and directories:

- `corr_causation_map_decomposition-v2.tex` is the main manuscript. It includes the canonical Appendix A–E sources directly.
- `corr_causation_map_decomposition-v2.bib` contains references cited in the manuscript and appendices. The manuscript uses `biblatex-apa` and Biber for APA-style references; its `\nocite` command retains appendix citations in the consolidated reference list.
- `appendices/inline_appendix_A.tex` and `inline_appendix_B.tex` reduce the matrix-valued covariance integral to scalar integrals and evaluate them.
- `appendices/inline_appendix_C.tex` derives the basis-free covariance, Lyapunov equation, and vectorized solution. `inline_appendix_D.tex` interprets the forcing through state–noise cross-covariance. `inline_appendix_E.tex` treats region-specific noise exponents.
- `nomenclature.md` records notation and terminology.
- `scripts/figures/spectral_dcm_adoption/spectral_dcm_papers_2014_2026.xlsx` contains the screened Figure 1 literature records. The other figure scripts and assets are under `scripts/figures/` and `figures/`.
- `scripts/build_manuscript.py` builds the combined PDF. `scripts/inline_appendices.py` generates the appendix equation-label map from the five inline sources.
- `build/` holds the combined PDF, the generated label map, and compiler intermediates. The tree shows the main project files; Python caches and compiler logs are omitted.

## Reproducibility

### Reproducing Figure 2

Install NumPy, SciPy, and Matplotlib, then run:

```bash
python3 scripts/figures/spectral_dcm_schematic/spectral_dcm_schematic.py
```

The script writes PDF and PNG versions of the generative-model schematic to `figures/spectral_dcm_schematic/`. It checks that its illustrative $\mathbf A$ is Hurwitz stable, $\boldsymbol\Sigma_w$ is positive definite, and the $\beta=0$ frequency integral agrees with the white-noise Lyapunov solution. It uses the supplied `brain_axial.png` and `brain_axial.json`. To regenerate those assets, install Nilearn and Pillow and run `python3 scripts/figures/spectral_dcm_schematic/make_brain_axial.py` first.

### Building the manuscript

Install Python 3 and a TeX distribution with `latexmk`, Biber, and `biblatex-apa`. From the repository root, run:

```bash
python3 scripts/build_manuscript.py
```

The build script generates `build/appendix_label_map.tex`, compiles the main manuscript with its inline appendices, and writes `build/corr_causation_map_decomposition-v2.pdf`. The VS Code LaTeX Workshop recipe in `.vscode/settings.json` runs the same script. Edit the sources in `appendices/` directly; all five appendices are compiled as part of the main document.
