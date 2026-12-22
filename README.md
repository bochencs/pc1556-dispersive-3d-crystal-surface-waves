# PC-1556: Surface Waves in Dispersive Three-Dimensional Crystals (Conditional Partial Solution)

This repository contains a conditional partial solution (compiled manuscript, authoritative LaTeX source, independent review, and numerical verification scripts) for OpenRSI Physics Commons problem **PC-1556**.

## Conditional Scope & Hypotheses

The theorems hold under six explicitly stated hypotheses:
1. A transparent starting interval with positive material weight $B$ and positive frequency derivative $\partial_z B > 0$.
2. A common projected gap in the specified reducing symmetry sector (the probe may lie inside a propagating bulk band of the complementary sector).
3. A small-perturbation regime for passive absorption and symmetry breaking with regular separated open channels away from thresholds and no complementary trapped mode (equivalently invertibility of the complementary weighted outgoing operator, §19).
4. Frequency-endpoint interface projections on the actual junction for evaluating the single-termination local index at a specified cut (Theorem 1, §5).
5. A signed cycle interpretation of the bulk Chern difference invariant (Theorem 2, §§6–7; a nonzero cycle flow does not guarantee a mode at an arbitrary single cut).
6. A complete frozen-probe gap across the 3D Bloch torus for identifying the regularized full-torus boundary class with the physical interface class (§§21–24; tangential loops through $\mathbf{k}=0$ require only their own projected gap).

## Summary of Results

- **Single termination & cycle spectral flow (Theorems 1–2, §§1–7)**: Uses a frozen-probe vector Maxwell Schur-complement reduction ($F = I - S^{1/2}CS^{1/2}$) to count localized surface modes at a specified cut via a compact difference of endpoint interface projections and bulk parallel transport (Theorem 1), and proves signed spectral flow over a full sliding cycle equals a difference of two bulk Chern numbers (Theorem 2).
- **Loss & radiation continuation (Theorems 3–4, §§8–11, §19)**: Continues the signed count to complex poles on the outgoing sheet under small passive loss and symmetry-breaking radiation into regular separated open channels when the complementary sector has no trapped mode.
- **Worked 3D reciprocal periodic crystal pair without sheet (Theorem 5, §§12–20)**: Constructs two genuinely 3D spatially periodic dielectric tensors (retaining all diffraction orders) with a unique lossless crossing over the sliding cycle and finite-modulation attenuation expansions:
  - Temporal amplitude attenuation (§15): $-\operatorname{Im} z = A(\rho)\gamma + B_{\mathrm{rad}}(\rho)\delta^2 + O(\gamma^2 + \gamma\delta^2 + \delta^4)$ with strictly positive $A(\rho) = 5/64 + O(\rho)$ and $B_{\mathrm{rad}}(\rho) = \frac{3q\cos^2(q\pi/4)}{338\pi} + O(\rho)$ ($q = \sqrt{3}/2$).
  - Spatial amplitude attenuation along the interface (§20): $\operatorname{Im} k_y = [A(\rho)\gamma + B_{\mathrm{rad}}(\rho)\delta^2] / v_y(\rho) + O(\gamma^2 + \gamma\delta^2 + \delta^4)$, dividing by the modulation-dependent energy velocity $v_y(\rho) = 3/16 + O(\rho^2) > 0$.
  - Zero-modulation ($\rho = 0$) limits/estimates from §§15 and 20: $A(0) = 5/64 = 0.078125$, $B_{\mathrm{rad}}(0) \approx 0.00147891961739331$, $A(0)/v_y(0) = 5/12 \approx 0.416666666666667$, and $B_{\mathrm{rad}}(0)/v_y(0) = \frac{8q\cos^2(q\pi/4)}{169\pi} \approx 0.00788757129232953$ (with layered-limit structural slope $9/16$ and energy velocity $3/16$).
- **Regularized lowest positive Maxwell bands (§§21–24)**: Constructs a regularized projection across the entire 3D Bloch torus including $\mathbf{k}=0$, addressing Feistl & Schulz-Baldes (`arXiv:2612.01223v1`, §6, p. 47) and extending the boundary class to asymptotically periodic weights.
- **Moving cut quadratic shift (§§25–26)**: Proves the exact sign, quadratic displacement coefficient ($\approx -0.03678551490$), and one-sided slope jump in the 3D modulated model.
- **Relation to Silva et al. (*Phys. Rev. B* 105, 155133, 2022 / `arXiv:1912.11271`)**: Extends the synthetic-dimension sliding-band Chern count (Sec. II, Eqs. (5)–(6)), interface Tamm-state count (Sec. III, Eq. (11)), and non-Hermitian biorthogonal/complex Tamm-state analysis (Appendix A, Fig. 6) to unbounded 3D dispersive vector Maxwell pencils (via frozen-probe longitudinal elimination and $\mathbf{k}=0$ regularization), single-cut endpoint projection indices, and outgoing continuation with a propagating complementary bulk sector.

## Reproduction

```bash
shasum -a 256 -c SHA256SUMS
python3 -B PC1556/check_surface.py
python3 -B independent/PC1556-zeta.py
python3 -B independent/PC1556-corner.py
```

## License

Text and documentation are licensed under CC BY 4.0; code is licensed under Apache-2.0.
