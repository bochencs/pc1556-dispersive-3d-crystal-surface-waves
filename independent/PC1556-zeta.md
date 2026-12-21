# A regularization of the lowest positive Maxwell bands in three dimensions

This is an independent supplement to [PC1556](../PC1556/PC1556.tex). The question of a three-dimensional regularization appears in Feistl and Schulz-Baldes, [arXiv:2612.01223v1](https://arxiv.org/abs/2612.01223v1), §6, p. 47. I use their convention that the exponential boundary map of a projection with self-adjoint lift A is represented by \(\exp(-2\pi i A)\), p. 43. A decreasing switch then gives positive winding at upward crossings. The equally valid opposite convention reverses both signs.

## A bounded constant perturbation

At the positive probe let \(W(\xi)\) be the unweighted Maxwell symbol in electric, magnetic order. Let B denote the probe weight, so \(B\ge bI>0\), allowing arbitrary positive six-component coupling. Fix a real unit vector a and \(0<\eta<b/2\). Write \(X(z)v=z\times v\) for the complex bilinear cross product. Set
\[
 \zeta=\xi+i\eta a,\qquad
 W_\eta=\begin{pmatrix}0&-X(\bar\zeta)\\ X(\zeta)&0\end{pmatrix},
 \quad
 R_\eta=W_\eta-W=
 i\eta\begin{pmatrix}0&X(a)\\X(a)&0\end{pmatrix}.
\]
The correction is constant, bounded of norm \(\eta\), and self-adjoint. It preserves the free chiral symmetry. The conjugation in the upper block matters. The triple-product identity gives
\[
 W_\eta^2=(|\xi|^2+\eta^2)P_\eta,\qquad
 P_\eta=I-Q_\eta,\qquad
 Q_\eta=\frac{\operatorname{diag}(\zeta\zeta^*,\bar\zeta\zeta^\top)}
                          {|\xi|^2+\eta^2}.
\]
All six components are retained. The kernel has constant rank two per Fourier vector even at zero. The nonzero eigenvalues are \(\pm\sqrt{|\xi|^2+\eta^2}\), each twice. Put \(C_\eta=W_\eta/(|\xi|^2+\eta^2)\). It is bounded, continuous in all wave vectors, and vanishes at infinity. The symbols \(P_\eta,Q_\eta\) are uniformly continuous. \(W_\eta\) has the original curl domain.

For the **unchanged** physical pencil set \(A=B+R_\eta\), so \(W_\eta-A=W-B\). Treat \(R_\eta\) as an algebraic device. No physical constitutive perturbation is required. Write \(S=A^{1/2}\), \(P=P_\eta\), \(Q=Q_\eta\), \(C=C_\eta\). On the cylinder or cell let
\[
 H=S^{-1}W_\eta S^{-1},\quad
 D=Q(QAQ|_Q)^{-1}Q,\quad
 E=SDS,\quad
 T=(I-E)SCS(I-E),\quad F=I-T.
\]
The inverse notation means extension by zero from the longitudinal space. Then \(E^2=E\), \(Q S(I-E)=0\) and \((I-E)S Q=0\). At real transparent frequencies E is the orthogonal projection onto \(\ker H=S\operatorname{Ran}Q\). Direct multiplication gives \(HT=I-E\) and \(TH=I-E\) on the proper domain. For example \(W_\eta S^{-1}E=0\), \(W_\eta C=P\), and \(S(I-E)\) takes values in P. Also \(TE=ET=0\). Thus T is the reduced inverse of H, with \(\|T\|\le\|A\|/\eta\) at real frequencies.

## The fixed-domain factorization

The previous identities remain algebraically true with analytic square roots near the real interval. E is then an idempotent. One obtains the exact analytic factorization
\[
 W-B = S F \big(S^{-1}W_\eta-ES\big).                         \tag{1}
\]
Indeed \((I-T)(H-E)=H-I\). The right factor in (1) maps the fixed curl graph domain bijectively to \(L^2\), with inverse \(S^{-1}(T-E)\). This inverse is analytic into the graph norm because \(W_\eta S^{-1}(T-E)=S(I-E)\). This avoids differentiating a variable domain. For \(U\in\ker(W-B)\) the right factor sends U to \(v=SU\), since \(H v=v\) and \(Ev=0\). Differentiating (1) at a real transparent root with W fixed gives
\[
           \langle v,\dot F v\rangle=-\langle U,\dot B U\rangle.
\]
At fixed wave vector the frequency orientation is therefore unchanged. The formula does not require \(Q U=0\).

The free multipliers are continuous in all Bloch phases in the cell representation after the gauge identification and relabeling at reciprocal boundaries. The factor C is compact on a cell. Approximate the other factors by polynomials and finite-range Laurent operators as in PC1556 §4. Each resulting term of T contains a compact cell factor. This proves norm continuity under the stated strong and strong-adjoint material changes. The two periodic symbols are obtained modulo a norm-continuous compact remainder. This also proves the gap and cycle conclusions for varying tangential Bloch loops through zero, provided the two bulk pencils stay invertible on the loop.

## The positive bundle and its extension

At a complete bulk gap the finite-rank projection \(\Pi_\eta={\bf1}_{(-\infty,0)}(F)\) is exactly \({\bf1}_{(0,1)}(H)\). The isolated zero modes contribute nothing. The range varies continuously on the full three-torus and is unchanged up to isomorphism as \(\eta>0\) varies within the allowed bounds. The same holds when a varies continuously on the unit sphere. On a compact set of phases avoiding the reciprocal origin, the free Fourier vectors have norm bounded below. The formulas for \(C_\eta,Q_\eta\) and T therefore extend continuously to \(\eta=0\) there. Their negative projection at zero regulator is the actual positive bundle of \(B^{-1/2}WB^{-1/2}\) below one. This identifies the class on the punctured three-torus by retracting the latter away from a small ball around the origin.

Any two extensions agreeing on the punctured torus agree up to bundle isomorphism. Trivialize each on the ball and compare on its boundary. The transition map lies in \(GL_l(\mathbb C)\), which retracts to \(U(l)\), and \(\pi_2(U(l))=0\). The isomorphism thus extends across the ball. This statement does not assert norm convergence of the unregularized positive spectral projections at zero.

## The physical interface unitary

Use the two-sided compression extension of §4 over the tangential torus. The ideal is \(C(\mathbb T^2,\mathcal K)\) and the quotient is two copies of \(C(\mathbb T^3,\mathcal K)\), using the respective Hilbert spaces of cylinder and cell fields. Products agree modulo the ideal. The essential norm is the maximum norm of the symbols, by the compression estimate and translated local plane-wave packets. Hence this algebra is closed and its symbol kernel is exactly the stated ideal.

A decreasing switch g from one to zero near 0 within the essential gap of F has \(g(1)=0\). Then \(g(F)\) is a self-adjoint lift of the pair of \(\Pi_\eta\)'s. For positive real y define \(g_1(y)=g(1-1/y)\), and set \(g_1(y)=1\) for \(y\le0\). This is a continuous decreasing switch near one. The spectral theorem, separately at zero and on its orthogonal complement, gives the exact identity
\[
         \exp(-2\pi i g(F))=\exp(-2\pi i g_1(H)).
\]
At zero both sides are one, though the switches differ there. The switch can be shrunk as needed. For a fixed interface and tangential Bloch family, H varies norm-resolvent continuously down to \(\eta=0\) by
\[
     (H-z)^{-1}=S(W_\eta-zA)^{-1}S,\qquad z\notin\mathbb R .
\]
In local gauges this uses bounded variation of W and A, with a fixed free graph domain. The physical bulk probe remains invertible throughout by \(W_\eta-A=W-B\). A common bulk gap about one follows by compactness or a Neumann bound uniform over all phases and regulators. It is an essential gap on the cylinder by the two-ended reduction above for positive regulators and by the original fixed-phase reduction at zero. The function \(\exp(-2\pi i g_1)-1\) belongs to \(C_0(\mathbb R)\) supported in that gap. Consequently the unitaries vary in the identity plus the compact ideal down to the physical endpoint. The resulting boundary class is exactly the class of the interface unitary of the frozen physical operator with this decreasing switch. This proof uses no chiral symmetry of B.

## Relation to the fixed-phase reduction and symmetry sectors

Take \(a=f_x\) in the normal direction. Then \(R_\eta=-i\eta J W_x\). Any fixed reducing projection of PC1556 §1 commutes with \(W_x\) by taking the commutator of W with a scalar normal cutoff and using slice-wise action. It already commutes with J. Thus it commutes with \(W_\eta\) and its spectral projections. At fixed tangential phase, including zero, \(Q_\eta\) extends continuously to zero regulator. On the zero tangential line it is exactly the constant longitudinal normal projection of §2. Other nonzero tangential orders have a positive lower bound at that fixed phase.

One can interpolate to the §2 mass at fixed tangential phase via \(W_\eta+\mu J P_\eta\), adding \(R_\eta+\mu J P_\eta\) to B as well. Take \((\eta,\mu)=r(\cos s,\sin s)\), \(0\le s\le\pi/2\), \(2r<b\). The square on \(P_\eta\) is \(|\xi|^2+\eta^2+\mu^2\), and Q remains the kernel. All bounds and identifications persist. For comparison to the Schur reduction put
\[
 S_{\rm red}=P(A-A D A)P+Q,\qquad
 G=(I-E)S P S_{\rm red}^{-1/2}.
\]
Then \(G^*G=P\) and \(T=G S_{\rm red}^{1/2} C S_{\rm red}^{1/2}G^*\). The negative bundles agree. This argument concerns fixed sectors. Varying sectors require continuous identifications and a common action compatible with the regulator.

## Numerical checks

The [matrix script](PC1556-zeta.py) tests four Fourier vectors with arbitrary positive six-component and inter-mode coupling. It covers 126 combinations of momenta, weights and mass paths. It checks the square, the kernel, the reduced inverse, the graph factorization, the Schur identification, the rank on gaps, and the derivative pairing at roots with a complex step. Exact zero and near-zero vectors are included. These are finite-dimensional checks. The continuity and compact-ideal conclusions require the preceding arguments.
