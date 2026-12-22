# PC-1556 | Surface waves in dispersive three-dimensional crystals

The [paper](output/pdf/PC1556.pdf) and [source](PC1556.tex) provide a **conditional partial solution** to the [surface-wave question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-001556) at a fixed tangential Bloch vector, including probes lying inside a propagating bulk band of a complementary sector.

## Results and scope

* **One termination.** Theorem 1 counts localized modes in a projected gap using a compact difference of endpoint projections and bulk parallel transport.
* **A full cycle.** Theorem 2 computes signed spectral flow as a difference of two bulk Chern numbers. Translation of the right crystal to the left by a cell gives the right occupied rank. A particular cut can still have zero modes.
* **Loss and radiation.** Theorems 3 and 4 continue the count to complex poles. The initial transparent interval needs positive material and energy derivative. For symmetry breaking, the open channels must be regular, away from thresholds, with no trapped mode of the complementary sector. Section 19 proves the last test is equivalent to invertibility of its weighted outgoing operator.
* **Two distinct three-dimensional crystals.** Theorem 5 and Sections 16–20 prove exactly one lossless crossing over the sliding cycle and nonzero leakage after mirror symmetry breaking. They establish the finite-modulation attenuation expansions $-\operatorname{Im} z = A(\rho)\gamma + B_{\mathrm{rad}}(\rho)\delta^2 + O(\gamma^2+\gamma\delta^2+\delta^4)$ and $\operatorname{Im} k_y = [A(\rho)\gamma + B_{\mathrm{rad}}(\rho)\delta^2]/v_y(\rho) + O(\gamma^2+\gamma\delta^2+\delta^4)$ with positive $A(\rho) = 5/64 + O(\rho)$, $B_{\mathrm{rad}}(\rho) = 3q\cos^2(q\pi/4)/(338\pi) + O(\rho)$ ($q=\sqrt{3}/2$), and modulation-dependent energy velocity $v_y(\rho) = 3/16 + O(\rho^2)$ (yielding zero-modulation $\rho=0$ limits $0.078125$, $0.00147891961739331$, $0.416666666666667$, $0.00788757129232953$ and layered-limit structural slope $9/16$). The pair is reciprocal.
* **Lowest positive Maxwell bands.** Sections 21–24 construct a regularized projection on the entire three-dimensional Bloch torus, including zero wave vector. With a complete gap, its boundary class is the interface class of the physical operator frozen at the probe. This addresses the regularization question in [Feistl and Schulz-Baldes, Section 6, page 47](https://arxiv.org/abs/2612.01223v1). Along a tangential loop, only the projected gap on that loop is needed.
* **The moving cut.** Sections 25 and 26 determine the sign and exact quadratic coefficient of the displacement in the genuinely three-dimensional model. The two one-sided slopes at the original cut differ.

The results extend Silva, Fernandes, Morgado, and Silveirinha (*Phys. Rev. B* **105**, 155133, 2022; `arXiv:1912.11271`, Secs. II–III, Eqs. (5), (6), (11) and Appendix A) from 1D-periodic full-gap / impedance-matching and dispersionless non-Hermitian slab models to 3D dispersive vector Maxwell pencils via frozen-probe reduction, single-cut endpoint indices, and outgoing continuation with a propagating complementary sector. The open-channel result assumes periodic tails outside a bounded strip, regular separated open channels away from thresholds, and no complementary trapped mode; the full-torus boundary class requires a complete frozen-probe gap. The extension to asymptotically periodic weights in Section 24 concerns the boundary class. The theorem gives an open small-perturbation range. It does not supply a numerical design tolerance, a guarantee at a channel threshold or a measured propagation distance.

## Checks

Use Python 3 with mpmath, NumPy and SciPy. Keep assertions enabled. Run the following commands from this directory.

    python3 check_surface.py
    python3 ../independent/PC1556-zeta.py
    python3 ../independent/PC1556-corner.py

The first computation solves the outgoing layer-matching problem at 75 decimal digits. It tests twelve complex frequencies, two complex tangential wave numbers and both displacement directions. The second tests the [regularization identities](../independent/PC1556-zeta.md) on 126 matrix cases including zero wave vector. The third tests the [three-dimensional perturbation coefficient](../independent/PC1556-corner.md) on five meshes with two domain lengths. The extrapolated displacement coefficient is approximately −0.03678551490. Strict signs follow from the analytical estimates.

These programs do not formally verify the operator proofs. The direct matching runs at zero modulation. The scalar second-variation check concerns the exact quadratic coefficient at zero modulation. Neither is a full finite-modulation three-dimensional simulation. The nonzero modulation assertions in the paper follow by analytic perturbation and uniform estimates.

## Rebuilding the paper

Use LaTeX with NewTX, ReportLab and pypdf.

    mkdir -p tmp/pdfs
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs PC1556.tex
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs PC1556.tex
    python3 typeset.py

The paper cites the [earlier homogeneous sheet calculation](https://github.com/OpenRSI-Foundation/physics-commons/issues/3080). Its own worked interface uses two different spatially periodic media without a sheet. The proof includes all diffraction orders.
