# Nomenclature

**Project:** A spatial-temporal decomposition of a map from causal to correlational brain connectivity at rest

Mathematical notation, symbol definitions, and abbreviations for the current manuscript.

## 1. Typographic conventions

| Category | Convention | Examples |
|---|---|---|
| Matrices | Bold uppercase; bold Greek for Greek matrices | $\mathbf A$, $\boldsymbol\Sigma$, $\boldsymbol\Lambda$ |
| Vectors and vector-valued processes | Bold lowercase | $\boldsymbol x(t)$, $\boldsymbol w(t)$, $\mathbf e_i$ |
| Scalars and indices | Plain italic | $\alpha$, $\beta$, $\omega$, $i$, $j$ |
| Scalar integrals | Italic function symbol with an exponent subscript | $I_\beta(c)$ |
| Sets and number systems | Calligraphic for sets; blackboard bold for number systems | $\mathcal H$, $\mathcal K$; $\mathbb R$, $\mathbb C$ |
| Operators | Upright roman; calligraphic for named propagation and coloring operators | $\operatorname{vec}$, $\operatorname{Re}$; $\mathcal P_{\mathbf A}$, $\mathcal T_{\beta,\mathbf A}$ |
| Matrix entries | Subscript indices | $(\boldsymbol\Sigma_w)_{ij}=\sigma_{ij}$, $H_{kl}$ |
| Spelling | American English | modeling, diagonalizable, colored noise |

## 2. Operators and decorations

| Symbol | Definition |
|---|---|
| $\operatorname{vec}\mathbf X$ | Column-stacking vectorization of $\mathbf X$. |
| $\operatorname{diag}$ | Diagonal matrix formed from the listed entries. |
| $\operatorname{Re}z$ | Real part of $z$. |
| $\mathbb E$ | Expectation. |
| $\mathbf X^\top$ | Transpose of $\mathbf X$. |
| $\mathbf X^\dagger$ | Conjugate transpose of $\mathbf X$. |
| $\bar z$ | Complex conjugate of $z$. |
| $\mathbf P^{-\dagger}$ | $(\mathbf P^{-1})^\dagger$. |
| $\circ$, $\otimes$ | Hadamard (entrywise) product and Kronecker product. |
| $\succeq\mathbf 0$, $\succ\mathbf 0$ | Positive semidefinite and positive definite. |
| $\widehat{\boldsymbol x}(\omega)$ | Fourier transform of $\boldsymbol x(t)$, with kernel $e^{-i\omega t}$. |
| $[x_{kl}]_{k,l=1}^n$ | Matrix whose $(k,l)$ entry is $x_{kl}$. |
| $(-\mathbf A)^{-\beta}$ | Principal matrix power, equal to $\mathbf P(-\boldsymbol\Lambda)^{-\beta}\mathbf P^{-1}$ for diagonalizable $\mathbf A$. |

## 3. Symbols

### 3.1 Scalars and indices

| Symbol | Definition |
|---|---|
| $n$, $m$ | Numbers of neuronal regions and observed signals, respectively. |
| $t$ | Continuous time. |
| $i$ | Imaginary unit in $i\omega$, with $i^2=-1$; also used as a region index when indicated by a subscript or sum. |
| $i,j$; $k,l$ | Region-pair indices; eigenmode-pair indices. |
| $c$ | Complex parameter of $I_\beta(c)$, with $\operatorname{Re}c<0$. |
| $p$, $q$ | Beta-integral parameters $p=(1-\beta)/2$ and $q=(1+\beta)/2$. |
| $q_{kl}$ | Integrated eigenbasis-kernel entry $\int_{\mathbb R}\lvert\omega\rvert^{-\beta}/[(i\omega-\lambda_k)(-i\omega-\bar\lambda_l)]\,d\omega$. |

### 3.2 Vectors and vector-valued processes

| Symbol | Definition |
|---|---|
| $\boldsymbol x(t)$ | Neuronal state vector in $\mathbb R^n$. |
| $\boldsymbol y(t)$ | Observed BOLD signal vector in $\mathbb R^m$. |
| $\boldsymbol w(t)$ | Stationary, zero-mean Gaussian generalized neuronal input. |
| $\boldsymbol e(t)$ | Observation-noise vector. |
| $\mathbf e_i$ | $i$th standard basis vector. |
| $\mathbf 1$ | Vector of ones, with dimension inferred from context. |
| $\mathbf r(\omega)$ | Vector of diagonal eigenbasis-resolvent entries, $r_k=(i\omega-\lambda_k)^{-1}$. |
| $\mathbf v_w$ | Vectorized spatial noise factor $\operatorname{vec}\boldsymbol\Sigma_w$. |

### 3.3 Matrices and matrix-valued functions

| Symbol | Definition |
|---|---|
| $\mathbf A$ | Real $n\times n$ effective-connectivity matrix in $\dot{\boldsymbol x}=\mathbf A\boldsymbol x+\boldsymbol w$; assumed diagonalizable and Hurwitz stable, so $\operatorname{Re}\lambda_k<0$. |
| $\mathbf H$ (observation map) | Hemodynamic map in $\boldsymbol y=\mathbf H\boldsymbol x+\boldsymbol e$; set to $\mathbf I$, with $\boldsymbol e=\mathbf 0$ and $m=n$, for the neuronal covariance derivation. |
| $\mathbf I$, $\mathbf 0$ | Identity matrix and zero matrix or vector; dimensions follow from context. |
| $\boldsymbol\Sigma_w$ | Real symmetric positive-semidefinite spatial factor in the neuronal-input spectrum; not a pointwise covariance of generalized noise. |
| $\mathbf S_w(\omega)$ | Neuronal-input cross-spectral density; $\alpha\lvert\omega\rvert^{-\beta}\boldsymbol\Sigma_w$ for a common exponent. |
| $\mathbf G_y(\omega)$ | Observed-signal cross-spectral density; $\mathbf R\mathbf S_w\mathbf R^\dagger$ when $\mathbf H=\mathbf I$ and $\boldsymbol e=\mathbf 0$. |
| $\mathbf R(\omega;\mathbf A)$, $\mathbf R(\omega)$ | Resolvent $(i\omega\mathbf I-\mathbf A)^{-1}$. |
| $\boldsymbol\Sigma(\mathbf A,\beta)$, $\boldsymbol\Sigma$ | Steady-state neuronal covariance $(2\pi)^{-1}\int_{\mathbb R}\mathbf R\mathbf S_w\mathbf R^\dagger\,d\omega$, with $\alpha$ and $\boldsymbol\Sigma_w$ held fixed. |
| $\boldsymbol\Sigma(\mathbf A,0)$, $\boldsymbol\Sigma_0$ | Unit-amplitude ($\alpha=1$) white-noise reference covariance for the same $\boldsymbol\Sigma_w$; solves $\mathbf A\boldsymbol\Sigma_0+\boldsymbol\Sigma_0\mathbf A^\top+\boldsymbol\Sigma_w=\mathbf 0$. |
| $\mathbf P$ | Matrix of right eigenvectors of $\mathbf A$, with $\mathbf A=\mathbf P\boldsymbol\Lambda\mathbf P^{-1}$. |
| $\boldsymbol\Lambda$ | Diagonal eigenvalue matrix $\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$ in $\mathbf A=\mathbf P\boldsymbol\Lambda\mathbf P^{-1}$. |
| $\mathbf R_{\boldsymbol\Lambda}(\omega)$ | Diagonal eigenbasis resolvent $(i\omega\mathbf I-\boldsymbol\Lambda)^{-1}=\operatorname{diag}(\mathbf r)$. |
| $\mathbf M_w$ | Spatial noise factor in eigenvector coordinates, $\mathbf P^{-1}\boldsymbol\Sigma_w\mathbf P^{-\dagger}$. |
| $\mathbf Q$ | Integrated eigenbasis kernel $\int_{\mathbb R}\lvert\omega\rvert^{-\beta}\mathbf r\mathbf r^\dagger\,d\omega=[q_{kl}]$; distinct from $\mathbf Q_\beta$ and $\mathbf Q_{ij}$. |
| $\mathbf H$ (eigenvalue kernel), $H_{kl}$ | Matrix with entries $H_{kl}=[-(\lambda_k+\bar\lambda_l)]^{-1}$; distinct from the hemodynamic observation map. |
| $\mathbf D_\beta$ | Diagonal matrix $(-\boldsymbol\Lambda)^{-\beta}$; $\mathbf D_0=\mathbf I$. |
| $\mathbf B$ | Principal matrix power $(-\mathbf A)^{-\beta}$; commutes with $\mathbf A$. |
| $\mathbf Q_\beta(\mathbf A,\boldsymbol\Sigma_w)$ | Lyapunov forcing $\eta_\beta(\mathbf B\boldsymbol\Sigma_w+\boldsymbol\Sigma_w\mathbf B^\top)$; real symmetric but not necessarily positive semidefinite. |
| $\mathbf K(\mathbf A)$ | Kronecker sum $\mathbf I\otimes\mathbf A+\mathbf A\otimes\mathbf I$. |
| $\mathcal P_{\mathbf A}$ | Intrinsic-dynamics propagation operator $-\mathbf K(\mathbf A)^{-1}$. |
| $\mathcal T_{\beta,\mathbf A}$ | Temporal-coloring operator $\eta_\beta(\mathbf I\otimes\mathbf B+\mathbf B\otimes\mathbf I)$. |
| $\mathbf C_{xw}(\tau)$ | State–noise cross-correlation $\mathbb E[\boldsymbol x(t+\tau)\boldsymbol w(t)^\top]$, interpreted as a distribution when needed. |
| $\mathbf C_{ww}(\tau)$ | Noise autocorrelation $\mathbb E[\boldsymbol w(t+\tau)\boldsymbol w(t)^\top]$, interpreted as a distribution when needed. |
| $\mathbf S_{xw}(\omega)$ | State–noise cross-spectrum $\mathbf R(\omega;\mathbf A)\mathbf S_w(\omega)$. |
| $\boldsymbol\Sigma_{xw}$ | Symmetrically regularized zero-lag state–noise cross-covariance $\eta_\beta\mathbf B\boldsymbol\Sigma_w$; its symmetrization $\boldsymbol\Sigma_{xw}+\boldsymbol\Sigma_{xw}^\top$ equals $\mathbf Q_\beta$. |
| $\mathbf D(\omega)$ | Diagonal spectral factor $\operatorname{diag}(\lvert\omega\rvert^{-\beta_1/2},\ldots,\lvert\omega\rvert^{-\beta_n/2})$, giving $\mathbf S_w=\alpha\mathbf D\boldsymbol\Sigma_w\mathbf D$. |
| $\mathbf E_{ij}$ | Entry matrix $\mathbf e_i\mathbf e_j^\top$. |
| $\mathbf Q_{ij}$ | Symmetric spatial pair matrix: $\sigma_{ii}\mathbf E_{ii}$ for $i=j$ and $\sigma_{ij}(\mathbf E_{ij}+\mathbf E_{ji})$ for $i<j$; $\boldsymbol\Sigma_w=\sum_{i\leq j}\mathbf Q_{ij}$. |
| $\mathbf M^{(ij)}$ | Pair matrix in eigenvector coordinates, $\mathbf P^{-1}\mathbf Q_{ij}\mathbf P^{-\dagger}$. |
| $\boldsymbol\Sigma^{(ij)}$ | Covariance-integral contribution associated with $\mathbf Q_{ij}$ and exponent $\beta_{ij}$. |
| $\boldsymbol\Sigma_0^{(ij)}$ | Unit-amplitude white-noise reference matrix satisfying $\mathbf A\boldsymbol\Sigma_0^{(ij)}+\boldsymbol\Sigma_0^{(ij)}\mathbf A^\top+\mathbf Q_{ij}=\mathbf 0$; individual matrices need not be positive semidefinite. |
| $\boldsymbol\Sigma(\mathbf A;\beta_1,\ldots,\beta_n)$ | Total regional covariance $\sum_{i\leq j}\boldsymbol\Sigma^{(ij)}$. |
| $\mathbf B_{ij}$ | Pair-specific principal matrix power $(-\mathbf A)^{-\beta_{ij}}$. |
| $\mathbf C_{ij}$ | Pair-selection matrix satisfying $\operatorname{vec}(\mathbf Q_{ij})=\mathbf C_{ij}\operatorname{vec}(\boldsymbol\Sigma_w)$. |

## 4. Greek symbols and scalar functions

| Symbol | Definition |
|---|---|
| $\alpha$ | Positive neuronal-noise amplitude. |
| $\beta$ | Common power-law noise exponent, $-1<\beta<1$; $\beta=0$ gives white noise. |
| $\beta_i$ | Noise exponent for region $i$, with $-1<\beta_i<1$. |
| $\beta_{ij}$ | Pair exponent $(\beta_i+\beta_j)/2$. |
| $\omega$ | Real angular frequency. |
| $\tau$ | Time lag between the state or noise at $t+\tau$ and the noise at $t$. |
| $\lambda_k$ | $k$th eigenvalue of $\mathbf A$; $\operatorname{Re}\lambda_k<0$ under Hurwitz stability. |
| $\lambda$, $\mu$ | Scalar-integral parameters $\lambda=\lambda_k$ and $\mu=\bar\lambda_l$. |
| $\sigma_{ij}$ | Entry $(\boldsymbol\Sigma_w)_{ij}=\sigma_{ji}$. |
| $\eta_\beta$ | Scale factor $\alpha/[2\cos(\pi\beta/2)]$; $\eta_0=\alpha/2$. |
| $\eta_{\beta_{ij}}$ | Pair scale factor $\alpha/[2\cos(\pi\beta_{ij}/2)]$. |
| $I_\beta(c)$ | Scalar integral $\int_{\mathbb R}\lvert\omega\rvert^{-\beta}/(\omega^2+c^2)\,d\omega$, equal to $\pi(-c)^{-1-\beta}/\cos(\pi\beta/2)$ for $\operatorname{Re}c<0$. |
| $\Gamma$ | Gamma function. |
| $\zeta$ | Reflection-formula parameter $\zeta=(1-\beta)/2$. |

## 5. Sets, spaces, and maps

| Symbol | Definition |
|---|---|
| $\mathbb R$, $\mathbb C$ | Real and complex numbers. |
| $\mathbb R^{n\times n}$ | Space of real $n\times n$ matrices. |
| $\mathcal H$ | Open left half-plane $\{c\in\mathbb C:\operatorname{Re}c<0\}$ for the scalar integral. |
| $\mathcal K$ | Compact subset of $\mathcal H$ used in the analytic-continuation argument. |
| $F$ | Forward map $\mathbf A\mapsto\boldsymbol\Sigma(\mathbf A,\beta)$ with noise parameters held fixed. |

## 6. Abbreviations

| Abbreviation | Definition |
|---|---|
| DCM | Dynamic causal modeling. |
| spDCM | Spectral dynamic causal modeling. |
| EC | Effective connectivity. |
| FC | Functional connectivity. |
| fMRI | Functional magnetic resonance imaging. |
| BOLD | Blood-oxygen-level-dependent. |
| mPFC | Medial prefrontal cortex. |
| PCC | Posterior cingulate cortex. |
| L-IPC, R-IPC | Left and right inferior parietal cortex. |
| IGD | Internet gaming disorder. |
| TBI | Traumatic brain injury. |
| OCD | Obsessive-compulsive disorder. |
| MCI | Mild cognitive impairment. |
| LLM | Large language model. |
