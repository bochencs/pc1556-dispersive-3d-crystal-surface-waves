# The shifted crossing and the seam at nonzero three-dimensional contrast

Use the model and normalization of [PC1556 §§12–17](../PC1556/PC1556.tex), with \(\gamma=\delta=0\), \(t_0=2/3\), \(a_0=\pi/4\), \(L=3a_0\), and \(\mathcal N=16\pi/3\). Here \(\rho\) is real. Fourier coefficients use normalized tangential cell measure. The normal coordinate is x. Let \(u\) be the field of §14 and write \(e_*(x)\) for the layered dielectric at \(t_0\), equal to \(17/4\) in the central high layer.

The joint secant limit of §17 holds. There is, however, a genuine corner for each sufficiently small fixed \(\rho\ne0\). The unique crossing is strictly to the left of that corner. Below are signs and exact formulas for both effects.

## The exact second variation

Remove the tangential Bloch phase. Let \(f_{p,l}\) be the Fourier coefficients of \(g\,u\) at tangential increments \((10p,10l)\) at \(t=t_0\). They vanish unless \(p,l=\pm1\). In these four cases, with \(K=1/2+10p\),
\[
 f_{p,l}(x)=
 \begin{cases}
  \frac14\cos(8x/3)u(x),&x<0,\\
  -\frac{ip}{2}\cos(8(x+2a_0)/3)u(x),&x>0 ,
 \end{cases}
 \qquad
 D_p=-\partial_x^2+K^2+99 e_*(x).
\]
Each \(D_p\) is strictly positive on the whole line. With the expansion \(\lambda(t_0,\rho)=1+\lambda_2\rho^2+O(\rho^4)\), I obtain
\[
 \lambda_2=\frac{99}{\mathcal N}\sum_{p,l=\pm1}
             \langle f_{p,l},D_p^{-1}f_{p,l}\rangle>0 .       \tag{1}
\]
Only four orders enter this coefficient. Higher orders are present in the exact perturbed field.

Indeed translation through half the w period preserves the mirror sector at \(k_w=0\) and changes \(\rho\) to \(-\rho\). The simple frequency is even and analytic at this fixed cut. The first-order electric correction Y on an excited order solves
\[
  (\nabla\times\nabla\times-I)Y=j f_w,\qquad
  j=(e_*-1)Y_w+f_{p,l},
\]
where \(f_w\) is the unit vector in the w direction. Taking the divergence gives \(\nabla\cdot Y=-\partial_w j\). In the w component this yields
\[
 (-\partial_x^2+K^2+(10l)^2-1)Y_w=(1-(10l)^2)j,
 \qquad Y_w=-99D_p^{-1} f_{p,l}.
\]
This is a distributional derivation. No normal derivative acts on the discontinuous coefficient. The resulting component belongs to \(H^2(\mathbb R)\). The unexcited first-order fundamental field can differ by a multiple of the original mode. This term has zero pairing with \(g\,u\) and vanishes in its w trace at x equal to zero. Project the second-order six-component equation onto the original field. Its scalar equation is
\(\lambda_2\mathcal N=-\sum\langle f_{p,l},Y_w\rangle\), proving (1).

## A nonzero trace at the seam

Let \(\Gamma_{p,l}=-99(D_p^{-1} f_{p,l})(0)\). In fact every \(\Gamma_{p,l}\) is nonzero. For the real part only the left forcing matters. The Green kernel \(G_p\) of \(D_p^{-1}\) satisfies
\[
   e^{-24r}/48\le G_p(0,-r)\le e^{-14r}/28,\qquad r>0.
\]
The potential lies between \(14^2\) and \(24^2\). Positivity follows by testing the equation with the negative part for nonnegative data. Comparison with constant potentials follows from the resolvent identity on such data. Point evaluation is continuous on the images of the inverses, giving the stated integral comparison.

On \(0<r<3\pi/16\), the real forcing at \(-r\) is negative. On \(0<r<1/10\) use \(\sin(2r)\ge r\) and \(\cos(8r/3)\ge1/2\). After removing the common factor \(1/4\), its contribution in absolute value is at least \(e^{-2.4}/19200\). All possible opposite signs after \(3\pi/16\) contribute at most \(e^{-21\pi/8}/392\), strictly less. Here \(|u|\le1\) suffices. The right forcing is purely imaginary. This proves the claim.

## The one-sided derivatives

Write \(\beta(z)=3z/(4-z^2)\), \(\mathcal E=\langle U,\partial_z B\,U\rangle\) at the perturbed branch. For each regular cut near \(t_0\) the divided-difference argument of §16 gives
\[
 \partial_t\lambda=
 -\frac{1}{\mathcal E}
 \left[
  \rho\lambda\int_{x>0} E^*(\partial_t g_R)E+
  L\beta(\lambda)\sum_{x_j>0}\Delta e_j
         \|E_w(x_j)\|^2_{L^2(\mathbb T^2)}
 \right],                                                   \tag{2}
\]
where \(x_j\) are translated jumps and \(\Delta e_j\) their right-minus-left heights. The formula holds at the two sides of \(t_0\) after adding the seam term \(\Delta e=3\) at zero only for the derivative from the left. To justify the limit, the map taking an \(H^1_x(L^2_{\rm tan})\) field to its traces on a translated lattice is uniformly bounded into \(\ell^2(L^2_{\rm tan})\). This follows by applying the one-dimensional trace inequality on disjoint intervals of fixed length. The trace sequence depends continuously on a common displacement by continuity of translations in \(H^1_x\). The boundedness and Cauchy–Schwarz permit replacing both fields in the sweep averages by the limiting field, uniformly in the length of the swept intervals. These arguments apply to each type of jump separately. At \(t_0\) the positive seam jump is in \(x>0\) only before the crossing.

Consequently the derivative difference at fixed \(\rho\) is
\[
 \partial^-_t\lambda(t_0,\rho)-\partial^+_t\lambda(t_0,\rho)
     =-\frac{3L\beta(\lambda)}{\mathcal E}\|E_w(0)\|^2
     =-\frac{3L}{\mathcal N}\rho^2
          \sum_{p,l=\pm1}|\Gamma_{p,l}|^2+O(\rho^4).        \tag{3}
\]
The even remainder follows from symmetry and analytic dependence of the one-sided expressions. In particular the derivatives differ for all sufficiently small nonzero \(\rho\). This does not invalidate the simultaneous limit in §17, which also sends \(\rho\) to zero.

The actual crossing has the expansion
\[
       t_*(\rho)=t_0-\frac{16}{9}\lambda_2\rho^2+O(\rho^4).  \tag{4}
\]
For the leading term with \(o(\rho^2)\) remainder only (1) and the joint secant limit are needed. For the stronger remainder, the local simple branch is analytic in \(\rho\) with uniform radius and bounds for real cuts close to \(t_0\), by the reduced Schur equation. The tangential Neumann series used in §16 converges uniformly also in a smaller complex disk. It gives the same bound for the \(H^1_x(L^2_{\rm tan})\) traces of \(E_w\), using the curl equation for the normal derivative. A nonzero continuous local normalization of the eigenfield can be chosen analytic in \(\rho\). Thus (2) is real analytic in \(\rho\) with uniform bounds on both sides, by replacing conjugated analytic functions by their reflected analytic extensions. The denominator stays bounded away from zero after shrinking the disk. Evenness gives \(\partial_t\lambda(t,\rho)=\partial_t\lambda(t,0)+O(\rho^2)\) uniformly on each side. At zero modulation the transfer matrices and simple root are analytic separately up to the seam on both sides, so \(\partial_t\lambda(t,0)=9/16+O(|t-t_0|)\). Now use the already proved \(t_*-t_0=O(\rho^2)\) in the mean value theorem between these two cuts.

## Independent numerical check

The [finite-difference check](PC1556-corner.py) solves the positive scalar problems, on both sides of the interface, for 18 and 28 periods per side and meshes from 32 to 512 steps per short layer. It averages the two one-sided potentials at interior jumps and uses zero outer Dirichlet data. The final two mesh sizes give the same extrapolated values at the two domain lengths to the digits shown.

|Coefficient|Numerical estimate|
|---|---:|
|\(\lambda_2\)|0.02069185213|
|\((t_*-t_0)/\rho^2\) in the limit|−0.03678551490|
|Derivative difference divided by \(\rho^2\) in the limit|−0.00000899456|

These estimates do not certify their last digits. The strict signs above use operator inequalities. The calculation checks second-order behavior at zero contrast. It does not solve a finite-contrast three-dimensional scattering problem.
