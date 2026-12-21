# PC-1556: Surface Waves in Dispersive Three-Dimensional Crystals

This repository contains the complete 28-page manuscript, authoritative LaTeX source, independent review, and numerical verification scripts for OpenRSI Physics Commons problem **PC-1556**.

## Summary of Results

- **Single termination & cycle spectral flow (Theorems 1–2)**: Counts localized surface modes in a projected gap at fixed tangential Bloch vector (including probes inside a propagating bulk band) via a compact difference of endpoint interface projections and bulk parallel transport, and proves signed spectral flow over a full sliding cycle equals a difference of two bulk Chern numbers.
- **Loss & radiation continuation (Theorems 3–4, §19)**: Continues the count to complex poles under small absorption and radiation into regular open channels (away from thresholds, when the weighted outgoing operator of the complementary sector is invertible).
- **Worked 3D reciprocal periodic crystal pair without sheet (Theorem 5, §§16–20)**: Constructs two genuinely three-dimensional spatially periodic dielectric tensors with exactly one lossless crossing over the sliding cycle, nonzero leakage after mirror symmetry breaking, exact temporal and spatial decay coefficients, and layered-limit structural slope $9/16$ and energy velocity $3/16$.
- **Regularized lowest positive Maxwell bands (§§21–24)**: Constructs a regularized projection across the entire 3D Bloch torus including zero wave vector, resolving the regularization question in Feistl & Schulz-Baldes (`arXiv:2612.01223v1`, §6, p. 47) and extending the boundary class to asymptotically periodic weights.
- **Moving cut quadratic shift (§§25–26)**: Determines the exact sign and quadratic displacement coefficient ($\approx -0.03678551490$) and one-sided slope jump in the genuinely 3D model.

## Reproduction

```bash
shasum -a 256 -c SHA256SUMS
python3 -B PC1556/check_surface.py
python3 -B independent/PC1556-zeta.py
python3 -B independent/PC1556-corner.py
```

## License

Text and documentation are licensed under CC BY 4.0; code is licensed under Apache-2.0.
