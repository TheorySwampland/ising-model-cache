# Bridge-localized return responses and an actual cyclic response obstruction

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@e476d31912218c7b6f626411a95fdb46ad755a39`.
The complete `ENTRY.md` and the relevant CR, RC, CP, TT, FT and SR
interfaces were read. This is new exploration. No inherited checker
or unchanged spin sum was rerun, and no independent review of the
inherited GKS, fourth-Ursell or CJN inputs is claimed.

## 1. Outcome and scope

SR identifies the updated first-response sum as the unpaid amplitude
in sequential return certificates. Here that amplitude can be
lowered by responses in the **one actual initial law** when every
updated pair is a graph bridge after the selected returns have been
reduced. The exact fourth defect is a polynomial with nonnegative
coefficients in the bridge transmissions. Consequently,

\[
 \boxed{\quad
 I_C\ge I_{\rm red}
 \ge T_{\rm bridge}:=
       \sum_{e\in F}\frac{\tau_e}{1+\tau_e t_e}\,
                         \ell_e^{D}(X_D).
 \quad}
 \tag{BL1}
\]

Here `tau_e=tanh L_e`, `t_e=tanh J_e`, and all responses in the last
sum belong to the original free complement D, with every original
bond retained. There is no determinant or global partition-ratio
payment in BL1. The original component is still sampled only once.
The graph-bridge assumption, rather than independence of all source
spins, supplies the exact locality needed for this statement.

The components left after deleting the designated bridges may have
arbitrary internal loops and different attachment ports. Their
two- and four-spin moment tensors must be retained. A four-number
summary at a single port does not by itself describe a general
multiport block. Section 4 gives the required message interface.

An original homogeneous 2,178-spin cubic ladder has a connected
actual complement and 1,088 admissible overlapping three-bond
returns. Throughout the current coupling enclosure, its certificate
BL1 is greater than `1088/10` and exceeds `7/5` of an upper bound
for **every** one-initial-law determinant certificate on those same
pairs, including arbitrary simultaneous weakening. The comparison
uses a verified physical coupling budget and rational inequalities,
not a partition sum over the ladder. The component has positive
original-current support, but no useful probability is established.

The bridge restriction cannot be discarded. On an original
homogeneous four-spin square, for a nonnegative source on opposite
corners and two bonds incident to the same corner, this note proves

\[
 \boxed{\quad
   \partial_{J_f}\ell_e(X)
   =\partial_{J_e}\partial_{J_f}\mathscr D(X)
       <-\frac1{2700}
 \quad\text{for }2043/10000\le\tanh\beta\le1/4.
 \quad}
 \tag{BL2}
\]

This is a negative derivative of the **actual six-leg pair response**,
not merely the signed four-spin channel exhibited in CR. Thus a
generic step cannot replace its updated response by the initial one.
The example has homogeneous original bonds and lies throughout the
certified critical enclosure. It does not contradict CJN's
nonnegativity of each first response.

## 2. Exact factorization across a graph bridge

Let finite zero-field pair-ferromagnetic graphs A and B be joined
by the single bridge `e={u,v}`, with `u in A`, `v in B`, coupling J,
and `t=tanh J`. Before joining, their laws are independent. For any
observables f and h of their respective spins,

\[
 E_t[f h]=E_Af\,E_Bh
          +t E_A(f\sigma_u)E_B(h\sigma_v).
 \tag{BL3}
\]

Indeed, the normalized joint law is exactly
`(1+t sigma_u sigma_v) mu_A mu_B`: the normalizing expectation is
one by zero field. In particular, both component marginals remain
their original free zero-field laws, and `G_uv=t`, independently
of all couplings elsewhere in the two components.

Write `D_4(x_1,x_2,x_3,x_4)=-kappa_4` and `G_xy=E sigma_x sigma_y`.
Count marks with multiplicity. The bridge cases are:

\[
\begin{array}{ll}
 4+0:&D_4\text{ is the unchanged component defect};\\[2mm]
 1+3:&D_4(a,b,c,d)=t\,G_A(a,u)D_{4,B}(v,b,c,d);\\[2mm]
 2+2:&D_4(a,b,c,d)
       =2t^2G_A(a,u)G_A(b,u)G_B(c,v)G_B(d,v).
\end{array}
 \tag{BL4}
\]

The exchanged `3+1` case is identical. These formulas follow by
substituting BL3 into the three pairings minus the four-spin moment.
For `2+2`, the within-component pairing cancels the four-spin moment,
and the two cross pairings agree. Repeated marks and coincidences
with u or v cause no change in the derivation.

Let F be a set of designated pairs such that every e in F is a
bridge of the **final support graph**. Delete F to obtain fixed
zero-field blocks. Edges in F can already be present in D, or can
start at coupling zero between different components. Apply BL4
successively. Two-point functions factor across bridges in the
same way. Each marked fourth defect becomes a monomial in the
bridge transmissions, with a nonnegative coefficient assembled
from within-block two-point functions and fourth defects. The
coefficient sign uses the ordinary zero-field fourth-Ursell sign;
no derivative sign for the internally loopy blocks is needed.

It follows that for fixed nonnegative source weights,

\[
 \mathscr D(\mathbf t;X)
  =\sum_{\mathbf m}a_{\mathbf m}
                      \prod_{e\in F}t_e^{m_e},
 \qquad a_{\mathbf m}\ge0,
 \qquad m_e\in\{0,1,2\}.
 \tag{BL5}
\]

Coefficients may depend on all fixed internal block couplings and
the source weights. The statement is not a positive-polynomial
claim for the internally loopy couplings themselves.

For an actual spin tree, BL4 has the particularly simple form

\[
 \boxed{\quad
 D_4(x_1,x_2,x_3,x_4)
       =2\prod_e t_e^{\min\{n_e,4-n_e\}},
 \quad}
 \tag{BL6}
\]

where `n_e` is the number of the four mark occurrences on either
chosen side of the cut edge e. Edges with no marks on one side have
exponent zero. An edge separating two occurrences from two has
exponent two, including when marks coincide. A `1+3` cut has
exponent one. The definition is independent of the chosen side.
The unique minimal subtree, including its possible central path,
is therefore fully retained; no informal choice of a pairing is
being substituted for the mark multiplicities.

## 3. Initial-law responses now provide a simultaneous certificate

Increase the designated bridge couplings by `L_e>=0` and put

\[
 \tau_e=\tanh L_e,\qquad
 t'_e=\frac{t_e+\tau_e}{1+t_e\tau_e},\qquad
 \delta t_e=\frac{\tau_e(1-t_e^2)}{1+t_e\tau_e}.
 \tag{BL7}
\]

Expanding the positive polynomial BL5 about any nonnegative initial
transmission vector gives

\[
 \mathscr D(\mathbf t')-\mathscr D(\mathbf t)
       \ge\sum_e\delta t_e\,
                       \partial_{t_e}\mathscr D(\mathbf t).
 \tag{BL8}
\]

Since `ell_e=(1-t_e^2) partial_(t_e) D`, this is BL1 for every
CP/TT/FT return reduction whose selected pairs satisfy the stated
bridge condition. Its starting graph is precisely the actual D.
One cannot make a nonbridge into a bridge by deleting arbitrary
bonds of D and keep the same gain baseline.

The same observation gives a response-transport statement. For
distinct designated bridges e and f,

\[
 \partial_{J_f}\ell_e
    =(1-t_f^2)(1-t_e^2)
       \partial_{t_f}\partial_{t_e}\mathscr D\ge0.
 \tag{BL9}
\]

If each selected pair is updated once, its own initial transmission
has not changed before its update. Therefore its response in SR's
actual updated law is at least its original response, and its alpha
coefficient is unchanged by the other bridge updates. For every
ordering,

\[
 T_{\rm bridge}\le S_L\le I_{\rm red}\le I_C.
 \tag{BL10}
\]

No analogous monotonicity in the *same* coupling is asserted:
CR4 retains the term `-2g_e ell_e`. Nor does BL9 apply to a pair
that lies on a cycle of the final reduced graph.

### Actual complement components and a weighted forest problem

Suppose candidate valid returns join distinct connected components
`A_i` of the actual free complement. For a terminal u of component A,
let

\[
 c_{A,u}=E_A(X_A\sigma_u),\qquad
 d_{A,u}=-\kappa_{4,A}(X_A,X_A,X_A,\sigma_u)\ge0.
 \tag{BL11}
\]

A candidate pair from `(A,u)` to `(B,v)` has initial correlation
zero and exact initial response

\[
 \ell_{uv}^{D}(X_D)
     =4(d_{A,u}c_{B,v}+c_{A,u}d_{B,v}).
 \tag{BL12}
\]

All other independent components cancel from this response. If the
chosen edges form a forest after contracting the actual components,
then

\[
 I_C\ge4\sum_{e=(A,u;B,v)}\tau_e
                  (d_{A,u}c_{B,v}+c_{A,u}d_{B,v}).
 \tag{BL13}
\]

Each term uses only initial two- and four-source moments of its
actual components. Different returns may attach at different ports
of the same component; BL13 does not collapse those ports to one.
For a family of already budget-compatible candidate returns, every
subset remains physically admissible. Maximizing BL13 over forests
is then the ordinary maximum-weight forest problem, with the
displayed nonnegative edge weights. Sorting edges and admitting an
edge when it joins different current components gives a maximizing
forest. This follows from the usual exchange proof: if a proposed
maximum forest omits an admissible highest-weight edge, exchange it
with an edge on the resulting cycle, whose weight is no larger.

This optimization does not solve overlapping physical-edge budget
constraints before the candidate family is made compatible. It
also does not create original-current probability for a favorable
complement decomposition.

## 4. Exact source-moment transport and different ports

For a zero-field component with nonnegative source X and a chosen
pin, use the four-number packet

\[
 (V,D,c,d)=
 (EX^2,-\kappa_4(X),E(X\sigma_{\rm pin}),
          -\kappa_4(X,X,X,\sigma_{\rm pin})).
 \tag{BL14}
\]

Join A and B by a bridge of transmission t and keep the pin of A
as the joined component's output pin, with that output pin equal
to its bridge endpoint u. Set `a=c_A`, `b=c_B`. Direct expansion of
BL3 gives

\[
\begin{split}
 V'&=V_A+V_B+2tab,\\
 D'&=D_A+D_B+4t(d_A b+a d_B)+12t^2a^2b^2,\\
 c'&=a+tb,\\
 d'&=d_A+t d_B+6tab(a+tb).
\end{split}
 \tag{BL15}
\]

All terms in the fourth-defect and mixed-defect recursions are
nonnegative. This proves the one-port transport rule stated in the
outcome. It supplies an exact linear number of arithmetic updates
on a tree of one-port components, once their packets are known.

For a bridge e whose two deleted-edge components have packets
`(V_A,D_A,a,d_A)` and `(V_B,D_B,b,d_B)`, differentiation gives

\[
 \partial_{t_e}\mathscr D
        =4(d_A b+a d_B)+24t_e a^2b^2.
 \tag{BL16}
\]

This is an exact source-amplified response, not the response of
only the two terminal weights. It also proves BL12 at t=0.

### Multiport blocks require the block's mixed moments

For arbitrary ports, a rooted block B has an output pin p and
child pins `u_j`, which need not coincide. A child subtree packet
determines `p_j=3V_j c_j-d_j` and `R_j=3V_j^2-D_j`. Conditional on
the block spin at its attachment port, its source exponential has
the degree-four expansion

\[
 M_j(z,\sigma_{u_j})=
 1+z t_j c_j\sigma_{u_j}
  +\frac{z^2}{2}V_j
  +\frac{z^3}{6}t_jp_j\sigma_{u_j}
  +\frac{z^4}{24}R_j+O(z^5).
 \tag{BL17}
\]

The actual block law is unchanged by its zero-field bridge
attachments. Hence the two generating functions

\[
 E_B\left[e^{zX_B}\prod_jM_j(z,\sigma_{u_j})\right],\qquad
 E_B\left[\sigma_p e^{zX_B}\prod_jM_j(z,\sigma_{u_j})\right]
 \tag{BL18}
\]

give the joined packet: the coefficients of orders two and four in
the first give V and R, and those of orders one and three in the
second give c and p. Convert back to D and d using BL14.

Thus arbitrary attachment ports are handled by the block's actual
mixed moments of its source and port spins, of total spin degree
at most four after source expansion. For the output-pin channel,
only odd orders one and three are needed, so inserting the output
pin still leaves degree at most four. At most four child factors
can contribute nonconstant terms. With q child ports this needs
`O((q+1)^4)` block-moment contractions, independent of the sizes of
the already summarized child subtrees. For bounded port count the
number of contractions is linear in the number of blocks; there is
no claimed uniform cost for first obtaining a large block's moments.

The four numbers of a block at p alone are generally insufficient:
BL18 also needs such quantities as `E_B(X_B sigma_(u_j))` and
`E_B(X_B^2 sigma_(u_i) sigma_(u_j))`. These cannot be replaced by
moments at p. The new finite check has an internally cyclic
four-spin block, two different ports, and two attached leaves; its
exact source moments agree with BL18. Both staged orders satisfy
BL10, and the initial additive certificate is strictly positive.

## 5. A connected original complement with a uniform extensive gain

For n=1088, take the original homogeneous free cubic subgraph

\[
 H_n=\{0,\ldots,n\}\times\{0,1\}\times\{0\},\quad
 D_n=\{(i,0,0):0\le i\le n\},\quad C_n=H_n\setminus D_n.
 \tag{BL19}
\]

H has 2,178 spins and 3,265 nearest-neighbor bonds, all at beta.
Both the actual free complement D and the removed component C are
connected paths. Use source `Y=sum_(x in D) sigma_x`. For each
`0<=i<n`, select the three-bond return through the corresponding
top horizontal bond. Give that bond its full coupling beta, and
each of the two vertical bonds coupling beta/2 in the private
copy of this path. Every interior vertical bond is used twice,
so its total copied coupling is beta; the two endpoint vertical
bonds use only beta/2. FT's physical edge budget is therefore paid.
Private copies and subsequent identification handle the shared
top-row sites and vertical bonds.

Put `t=tanh beta`. Each path induces transmission
`t tanh(beta/2)^2`. Since `tanh(beta/2)>=t/2`, it can be weakened
to the common transmission

\[
 \tau=t^3/4,\qquad
 t'=\frac{t+t^3/4}{1+t^4/4},\qquad
 \delta=t'-t=\frac{(t^3/4)(1-t^2)}{1+t^4/4}.
 \tag{BL20}
\]

After integration, every selected pair is an existing path edge,
and remains a graph bridge of the reduced support. Every original
bond of D is present. Let `D_N(t)` be the equal-source fourth
defect of the N=n+1 spin path, where the derivative below varies
all its edge transmissions together. BL1 gives

\[
 I_C\ge T_n(t):=\delta D_N'(t).
 \tag{BL21}
\]

### Uniform bounds on the actual initial responses

For a k-spin path rooted at an endpoint, denote its mixed packet
by `c_k,d_k`. Adding a new endpoint spin in BL15 gives

\[
 c_{k+1}=1+t c_k,\qquad
 d_{k+1}=2+t d_k+6t c_k+6t^2c_k^2,
 \quad c_1=1,\quad d_1=2.
 \tag{BL22}
\]

Their increasing limits at every t<1 are

\[
 c_\infty=\frac1{1-t},\qquad
 d_\infty=\frac{2(1+t+t^2)}{(1-t)^3}.
 \tag{BL23}
\]

In particular `c_k=(1-t^k)c_infinity`. If
`E_k=d_infinity-d_k`, then

\[
 E_{k+1}\le tE_k+
       6t^{k+1}c_\infty(1+2t c_\infty),\qquad
 0\le E_k/d_\infty\le(3k+1)t^k.
 \tag{BL24}
\]

For the last inequality, solve the first recurrence and use
`E_1/(t d_infinity)<=4` and
`6c_infinity(1+2t c_infinity)/d_infinity<=3`.

BL16 now bounds every initial edge derivative from above by

\[
 B(t):=8d_\infty c_\infty+24t c_\infty^4
       =\frac{8(2+5t+2t^2)}{(1-t)^4}.
 \tag{BL25}
\]

If both sides of an edge have at least k spins, its derivative is
at least `[1-(3k+2)r^k]B(t)` for every `0<t<=r`. Indeed, the first
term loses at most `(3k+2)r^k`, and `c_k^4` loses at most `4r^k`.
There are `n-2k+2` such edges. With `k=8` and `r=1/4`,

\[
 D_N'(t)\ge
   1074\left(1-\frac{13}{32768}\right)B(t).
 \tag{BL26}
\]

Write `a=2043/10000`, `b=1/4`. The elementary bounds
`delta>=(a^3/4)(1-b^2)/(1+b^4/4)` and `B(t)>=B(a)` give the
new exact uniform certificate

\[
 T_{1088}(t)\ge
 \frac{13971293907358277767694823}
      {105186804789111578240000}
       >132.8236>\frac{1088}{10}.
 \tag{BL27}
\]

### Comparison with every one-initial-law determinant weakening

Allow arbitrary `0<=lambda_e<=atanh(t^3/4)` on these same path
edges. For a nonempty selection, TT18 gives

\[
 \Gamma_{\rm det}\le
 \frac{\sum_e\lambda_e\ell_e^D}{3t\sum_e\lambda_e}
       \le U(t):=\frac{(1-t^2)B(t)}{3t}.
 \tag{BL28}
\]

The zero selection has certificate zero. The common upper bound
uses BL25; no constancy of the individual edge responses near the
path ends is assumed. Combining BL20, BL26 and BL28,

\[
 \frac{T_{1088}(t)}{U(t)}
 \ge\frac{3t^4}{4+t^4}\,
          1074\left(1-\frac{13}{32768}\right)
 \ge\frac{919277457984018982305}{655645425917539139584}
       >\frac75.
 \tag{BL29}
\]

The second inequality uses monotonicity of `t^4/(4+t^4)`.
Thus a connected actual complement admits an initial-law additive
response certificate larger than the entire one-initial-law
determinant family on these pairs. The polynomial bridge mechanism,
not a reassignment of the initial law, makes this possible.

Give the original source additional positive weight at one top-row
site. The restricted source remains Y. A repeated source mark at
that site, zero cut currents, and even positive currents along the
top-row spanning path give a positive-weight original current
configuration with complete component C. This proves support only.
Its probability under the original normalized component law is not
bounded below usefully, and the long thin source is not the original
isotropic diffuse profile. BL27--BL29 establish neither an original
critical Binder floor nor a scale-uniform response expectation.

## 6. A cycle makes the actual first response decrease

Take the original homogeneous four-spin square with opposite
corners u and v. Let e and f be its two edges incident to u.
Allow these couplings to vary for differentiation, while the other
two stay fixed. If a and b are the products of transmissions along
the two length-two u-to-v paths, exact integration gives

\[
 g=G_{uv}=\frac{a+b}{1+ab},\qquad
 \partial_a g=\frac{1-b^2}{(1+ab)^2},\qquad
 \partial_a\partial_b g=-\frac{2(a+b)}{(1+ab)^3}.
 \tag{BL30}
\]

The source `X=sigma_u+epsilon sigma_v`, with `epsilon=1/100`, has
the exact defect

\[
 \mathscr D(X)
   =2(1+\epsilon^4)+8\epsilon(1+\epsilon^2)g
                      +12\epsilon^2g^2.
 \tag{BL31}
\]

At the homogeneous point, `a=b=z=t^2`. Differentiating BL31 gives

\[
 \partial_a\partial_b\mathscr D
  =\frac{8\epsilon}{(1+z^2)^4}
    \left\{3\epsilon(1-10z^2+z^4)
             -4(1+\epsilon^2)z(1+z^2)\right\}.
 \tag{BL32}
\]

The two physical derivatives contribute the additional positive
factor `(1-t^2)^2 t^2`. On the whole interval `[a_0,b_0]` with
`a_0=2043/10000`, `b_0=1/4`, the braces are at most
`3 epsilon(1+b_0^8)-4a_0^2<0`. Therefore

\[
 -\partial_{J_f}\ell_e(X)
 \ge
 \frac{(1-b_0^2)^2a_0^2\,8\epsilon
       [4a_0^2-3\epsilon(1+b_0^8)]}{(1+b_0^4)^4}
 =\frac{526807976468517189}{1331320312805175781250}
       >\frac1{2700}.
 \tag{BL33}
\]

This proves BL2. The actual endpoint values of the mixed physical
response are approximately `-0.000419537` and `-0.000961239`;
they are diagnostics, while BL33 is the full-interval proof.
The new checker also obtains the mixed derivative directly from
the 16-state moments for this new asymmetric source at both
endpoints, agreeing exactly with BL32.

Both e and f have nonnegative individual responses by CJN. The
fact that they share u makes CR's auxiliary product channel a
two-spin channel with nonnegative sign; it does **not** force the
mixed derivative to be nonnegative, because CR23 also contains
the two response-damping terms. Thus neither an apparent local
star geometry nor the first-response sign permits the generic
initial-law replacement ruled out by this example.

## 7. New records, original-current interface, and remaining gap

The new [checker](localized-return-certificate.py) and
[report](localized-return-certificate.json) passed using exact
rational acceptance. They verify:

- BL6 on all 2,401 ordered quadruples, including repetitions, of a
  seven-spin embedded tree with heterogeneous positive couplings;
- arbitrary-port moment transport on a cyclic central block with
  two different attachment pins, including both staged update orders;
- the 2,178-spin original ladder geometry and every fractional
  physical-edge budget, plus the full-interval bounds BL27 and BL29;
- the actual mixed-response counterexample and its interval payment
  BL33, with a fresh direct finite-moment check for the stated source.

The large ladder is never enumerated. A separate six-spin path
sum verifies the newly used endpoint-packet and derivative
recursions; no prior checker is used as an acceptance input.

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/localized-return-certificate.py
```

For an admissible bridge selection made after the original C is
drawn, `0<=T_bridge(C)<=I_C` pointwise. The inherited RC upper
response budget therefore implies the concrete criterion

\[
 E_{\mathbb Q}T_{\rm bridge}\ge\theta K_H
   \quad\Longrightarrow\quad
   \frac{K_H}{v_H^2}\ge\frac{3\theta^2}{25}.
 \tag{BL34}
\]

This has a newly explicit initial-law target in the bridge class,
including its source amplification and physical selection costs.
Its premise remains unproved in the original critical model.
Typical complements can contain many cycles; no claim is made that
the useful pairs are graph bridges with adequate original-current
mass. Arbitrary internally loopy blocks are allowed in the forest
theorem, but their moments still have to be supplied in the actual
free laws. The cyclic obstruction shows why extension beyond this
class needs a paid response-evolution estimate rather than just
the CJN first-response sign.

Dependencies and attribution:

- [SR](sequential-return-certificates.md), SR3--SR13: the fixed
  original component, actual updated response sum, and its uniform
  source-row payment. BL1 supplies a new lower bound for its
  updated responses only in the stated bridge class.
- [CR](collective-response-flow.md), CR1--CR8 and CR23--CR28:
  exact binary response algebra and the earlier signed-channel
  obstruction. BL30--BL33 concern the actual mixed derivative.
- [CP](corridor-response-reduction.md), CP3--CP19, and
  [FT](four-terminal-response.md), FT3--FT8: physical reductions,
  source-free copied interiors, and coupling rather than
  transmission budgets.
- [TT](three-terminal-response.md), TT18--TT22: the determinant
  ceiling used in BL28. BL29 does not contradict that ceiling;
  BL1 is a different certificate proved by bridge factorization.
- [RC](collective-response-certificate.md), RC1--RC3: the unchanged
  original-current measure and the response-amplitude budget.
- [PG](precision-gluing-execution.md), PG26--PG28: the certified
  enclosure `2043/10000<tanh beta_c<1/4` used in the interval claims.

The complete conformal-limit proposition and the all-scale Binder
lower bound remain open.
