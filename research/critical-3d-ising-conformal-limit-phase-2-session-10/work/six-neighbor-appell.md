# Actual six-neighbor transport: a paid quintic channel and collective nonlinear response retention

Date: 2026-10-29 (UTC). Constructive continuation from
`ising-model-cache/main@15b515e7baef229dc48c925aa722bb5cb84227ca`.
The full current unit `ENTRY.md` was read before this batch. Other units
were read only. This note contains new exploratory derivations and exact
algebra checks; it is not an independent review or a claim of literature
novelty.

**Fifth-batch continuation.**
[nonlinear-scale-transfer.md](nonlinear-scale-transfer.md) gives
exact bridge amplitude/response recursions and a locally critical
tensorization example preserving this note's positive `Q/B` ratio
while its Binder and short-prefix response vanish. It keeps the
spin-field mixing in SN57--SN58 explicit. The new original-model
microscopic Binder base and common-law finite scale-gate compiler
are in [physical-defect-anchors.md](physical-defect-anchors.md) and
[replica-scale-gate.md](replica-scale-gate.md); all-scale propagation
remains open.

## 1. Result and scope

The three-terminal calculation in [cubic-terminal-sign.md](cubic-terminal-sign.md)
does not itself supply a conditional map for a cubic-lattice site. Here
all six actual neighbors are retained. Their heat-bath function has
degrees one, three, and five. Rewriting it in the **actual-law Appell
basis** gives positive linear coefficients, negative cubic coefficients,
and a positive quintic coefficient. The signs hold throughout
`0<tanh(beta)<=1/4`, which includes the original critical coupling by the
rigorous inherited bound [FL, FL10]. No fitted critical temperature is
used.

For a five-occurrence list `T`, let `V_T` be its fifth Appell polynomial,
and let \(W_X=X^3-3\langle X^2\rangle X\) denote the third Appell polynomial of a
nonnegative source. A new usable bound is

\[
\boxed{
\langle V_TW_X\rangle
\le42\sum_{\substack{Q\subset T\\|Q|=3}}
 G_{T\setminus Q}\prod_{r\in Q}\langle\sigma_rX\rangle
\le420\left(\max_{r\in T}\langle\sigma_rX\rangle\right)^3.
}
\tag{SN1}
\]

Here `G_{T\setminus Q}` is the two-point function on the remaining two
occurrences. This is an upper bound, **not** a claimed sign. Together with
the previously proved cubic paid sign, it controls every adverse odd
channel in the actual six-neighbor map by the original regression budget.

There is also a collective conclusion on the original fixed compact
smooth source family, without replacing it by finitely many anchors.
Let `b_1` be the common linear Appell coefficient in the translation- and
cubic-symmetric critical free state, and put `lambda=6 b_1`. We prove

\[
0<\lambda<1.
\tag{SN2}
\]

For `X_R=sum_i w_i sigma_i`, write `X_R^(i)=X_R-w_i sigma_i` and
`m_i=tanh(beta_c sum_{s~i}sigma_s)`. The explicit collective observable is

\[
\mathcal Q_R:=-\sum_iw_i
\left\langle
\left(m_i-b_1\sum_{s\sim i}\sigma_s\right)W_{X_R^{(i)}}
\right\rangle.
\tag{SN3}
\]

For the actual variance-normalized nonzero nonnegative
`f in C_c^infinity(R^3)`, `w_i=b_R f(i/R)`, we obtain

\[
\boxed{
\frac{\mathcal Q_R}{-\kappa_4(X_R)}\longrightarrow1-\lambda>0.
}
\tag{SN4}
\]

The sum of the favorable cubic and quintic channel parts has the same
limit; their adverse parts are relatively negligible. Thus a concrete
combination of the actual local nonlinear channels retains a fixed
fraction of the complete collective fourth defect. The denominator can
still tend to zero. This does not prove a positive Binder amplitude, a
scale-independent nonlinear response, or the original conformal-limit
claim.

## 2. Notation and inherited correlation inputs

First work on a finite graph with zero external field and nonnegative
pair couplings, using spin values `+/-1`. Write

\[
P_A=\prod_{r\in A}\sigma_r,\qquad
M_A=\langle P_A\rangle,\qquad
G_{rs}=M_{rs},\qquad
D(a,b,c,d)=-u_4(a,b,c,d).
\tag{SN5}
\]

All lists and subsets are lists and subsets of **occurrence positions**.
Physical sites may coincide. In particular a source occurrence may be
one of the local terminal spins. For a nonnegative finite or summable
source `X=sum_j w_j sigma_j`, set

\[
c_r(X)=\langle\sigma_rX\rangle,\qquad v(X)=\langle X^2\rangle,
\qquad W_X=X^3-3v(X)X.
\tag{SN6}
\]

`D` and `u_k` are extended multilinearly to source slots. The ordinary
zero-field GKS and Lebowitz inequalities give, for each pairing,

\[
0\le D(a,b,c,d)\le2G_{ab}G_{cd}.
\tag{SN7}
\]

Consequently

\[
\begin{aligned}
D(r,s,X,X)&\le2c_r(X)c_s(X),\\
D(r,s,t,X)&\le\frac23
 \big(G_{rs}c_t(X)+G_{rt}c_s(X)+G_{st}c_r(X)\big),\\
D(r,X,X,X)&\le2c_r(X)v(X).
\end{aligned}
\tag{SN8}
\]

The factor `2/3` follows by averaging the three separate bounds in SN7.
The inherited higher Ursell sign is

\[
u_6\ge0,\qquad u_8\le0.
\tag{SN9}
\]

Its exact hypotheses are those just stated: a finite zero-field Ising
model with ferromagnetic **pair** interactions. Camia--Jiang--Newman
[CJN, equations (4)--(6)] state the alternating sign for all occurrence
lists; their Theorem 1 explicitly allows repeated marks. They credit
the sign theorem to Shlosman. This note uses the sign, not a new
monotonicity or a nonzero-field extension.

The complete fourth-defect one-leg comparison is inherited from
Phase 1 [ST, Theorem 1, Section 7]:

\[
D(y;A)\ge G_{yi}D(i;A),\qquad |A|=3.
\tag{SN10}
\]

The source theorem permits repeated marks and passes to the prescribed
critical free state. Its role below is only in the strict linear-mass
gap. The old unsuccessful direct switching attempt is not used.

All finite-mark inequalities pass through free-box exhaustion. A fixed
summable source is a bounded random variable, so its contractions and
polynomials follow by truncation and dominated convergence. These
passages occur before the macroscopic scale is sent to infinity.

## 3. The full six-neighbor heat bath and its Appell coordinates

Let `N(i)` be the six distinct nearest neighbors of a site in the original
cubic lattice. For equal coupling `beta>0`, put

\[
t=\tanh\beta,\quad u=t^2,\quad
d_4=1+6u+u^2,\quad d_6=(1+u)(1+14u+u^2).
\tag{SN11}
\]

The exact conditional expectation is

\[
\begin{aligned}
m_i&=\tanh\!\left(\beta\sum_{s\in N(i)}\sigma_s\right)\\
&=a_1\sum_{|S|=1}P_S+a_3\sum_{|S|=3}P_S
 +a_5\sum_{|T|=5}P_T,
\end{aligned}
\tag{SN12}
\]

with sums over subsets of `N(i)` and

\[
\begin{aligned}
a_1&=\frac{\tanh6\beta+4\tanh4\beta+5\tanh2\beta}{32}
 =\frac{t(1+16u+46u^2+16u^3+u^4)}{d_6d_4},\\
a_3&=\frac{\tanh6\beta-3\tanh2\beta}{32}
 =-\frac{2t^3}{d_6},\\
a_5&=\frac{\tanh6\beta-4\tanh4\beta+5\tanh2\beta}{32}
 =\frac{16t^5}{d_6d_4}.
\end{aligned}
\tag{SN13}
\]

Oddness and permutation symmetry leave only these three Walsh
coefficients. Evaluating the function on sums `2,4,6` gives the first
formulas. Substituting the multiple-angle identities gives the rational
forms. The exact checker also verifies SN12 symbolically in `t` on all
64 neighbor configurations.

For three occurrences define the already used polynomial

\[
W_S=P_S-\sum_{p\subset S,\ |p|=2}G_p\sigma_{S\setminus p}.
\tag{SN14}
\]

For four occurrences write
`Wick_4(A)=sum_pairings product_p G_p`. For five occurrences use

\[
V_T=P_T-\sum_{p\subset T,\ |p|=2}G_pP_{T\setminus p}
 +\sum_{s\in T}\big(2\operatorname{Wick}_4(T\setminus s)
                         -M_{T\setminus s}\big)\sigma_s.
\tag{SN15}
\]

This is the fifth **Appell**, not just Gaussian Wick, polynomial: it is
the coefficient obtained by differentiating
`exp(sum z_r sigma_r)/<exp(sum z_r sigma_r)>` once in each occurrence
variable. The exact inverse relation is

\[
P_T=V_T+\sum_{p\subset T,\ |p|=2}G_pW_{T\setminus p}
              +\sum_{s\in T}M_{T\setminus s}\sigma_s.
\tag{SN16}
\]

Each product of two disjoint pair contractions occurs twice when the
middle term is expanded, which accounts for the coefficient two in
SN15. A Gaussian Wick fifth polynomial would miss the fourth-cumulant
linear corrections and would not give SN16.

Substitution in SN12 yields the actual-law identity

\[
m_i=\sum_{s\in N(i)}b_{1,is}\sigma_s
 +\sum_{\substack{S\subset N(i)\\|S|=3}}b_{3,iS}W_S
 +a_5\sum_{\substack{T\subset N(i)\\|T|=5}}V_T,
\tag{SN17}
\]

where

\[
\begin{aligned}
b_{1,is}&=a_1
 +a_3\sum_{p\subset N(i)\setminus s,\ |p|=2}G_p
 +a_5\sum_{Q\subset N(i)\setminus s,\ |Q|=4}M_Q,\\
b_{3,iS}&=a_3
 +a_5\sum_{p\subset N(i)\setminus S,\ |p|=2}G_p.
\end{aligned}
\tag{SN18}
\]

All moments in these coefficients are those of the original model.
There is no independent terminal law or freely chosen covariance matrix.

### 3.1. Coefficient signs on a rigorous critical interval

For `0<t<=1/4`, GKS and `0<=G,M_4<=1` give

\[
b_{1,is}\ge a_1+10a_3
 =\frac{t(1-4u-74u^2-4u^3+u^4)}{d_6d_4}>0.
\tag{SN19}
\]

Indeed for `0<=u<=1/16` the numerator in parentheses is at least
`1-4/16-74/16^2-4/16^3=471/1024>0`.

For any two distinct sites `r,s` of the original lattice, conditioning
at `r` gives `G_rs<=tanh(6 beta)`. Also
`a_5/|a_3|=8u/d_4`. Therefore

\[
b_{3,iS}\le-|a_3|
\left(1-\frac{24u\tanh6\beta}{d_4}\right)<0,
\qquad |b_{3,iS}|\le|a_3|.
\tag{SN20}
\]

Both `u/d_4` and `tanh(6 beta)` increase on the interval: the first
derivative has numerator `1-u^2`. At `t=1/4`, exact arithmetic gives

\[
\tanh6\beta=\frac{7448}{8177},\qquad
\frac{24u\tanh6\beta}{d_4}
 =\frac{2860032}{2886481}<1.
\tag{SN21}
\]

In particular, with `kappa_*=26449/2886481`,
`|b_{3,iS}|>=kappa_* |a_3|`. The critical inclusion is inherited from
session 1 [FL, FL9--FL10], which proves a rational Watson-integral upper
bound and then `4 tanh(beta_c)<1199/1200<1`. Its certificate was not
rerun here. A lower bound `t>=1/5` is unnecessary for this note.

## 4. A mixed six-point estimate that pays the fifth channel

### 4.1. A twelve-term covariance pairing bound

For a four-occurrence list `A` and two further occurrences `b,c`, define

\[
S(A;b,c)=\sum_{\substack{r,s\in A\\r\ne s}}
 G_{rb}G_{sc}G_{A\setminus\{r,s\}}.
\tag{SN22}
\]

Then

\[
0\le\operatorname{Cov}(P_A,\sigma_b\sigma_c)
\le S(A;b,c).
\tag{SN23}
\]

Here is the derivation and the multiplicity. Take two independent
replicas and set `q=(sigma-sigma')/2`, `z=(sigma+sigma')/2`. Then

\[
\operatorname{Cov}(P_A,\sigma_b\sigma_c)
=2\sum_{\substack{U\subset A\\|U|\text{ odd}}}
\left\langle q_Uz_{A\setminus U}(q_bz_c+z_bq_c)\right\rangle.
\tag{SN24}
\]

Apply the mixed Percus--Lebowitz inequality
`<q_C z_D><=<q_C><z_D>` [L, equation (2.5a)]. Its hypotheses are
ferromagnetic pair interactions and nonnegative fields; zero field is
the case used here. One proof conditions on the disagreement set: the
conditional `q` and `z` systems are independent Ising systems with
couplings `2J` on complementary induced graphs; GKS makes the two
insertions increase and decrease respectively as that set grows, and
its law satisfies the FKG lattice condition. This is an inherited
correlation inequality, not a new sign assertion.

At zero field `q` and `z` have the same distribution, by flipping the
second replica. Their covariance is `G/2` and their fourth cumulant is
`u_4/8<=0`, because they are averages of two independent copies. Thus
their two- and four-point moments are bounded above by pairings with
covariance `G/2`. Only orders two and four are needed in SN24, since
`|U|` is one or three. Every summand in these pairing upper bounds is
nonnegative.

Every resulting pairing has `b,c` paired to two different occurrences
of `A`, and the remaining two occurrences paired together. A fixed such
pairing occurs four times: choose which external mark is in the `q`
group, then choose whether the remaining internal pair is in `q` or in
`z`. The prefactor in SN24 and the three covariances give
`2*(1/2)^3=1/4`, so its final coefficient is one. These are exactly the
twelve terms of SN22. The lower bound in SN23 is GKS.

To avoid a hidden restriction in applying the set-form mixed inequality,
repeated physical marks can first be replaced by distinct leaves, each
coupled ferromagnetically to its original site with strength `J`, and
then `J` can tend to infinity. Summing a leaf produces the constant
`2 cosh J`, so the original spin marginal is unchanged, while the leaf
converges to its parent spin. Thus every occurrence inequality above
passes to coincidences, including `b` or `c` in `A`. This auxiliary
construction is used only for the general correlation lemma, not to
change the actual lattice heat bath.

Contracting `b,c` against a nonnegative source gives

\[
\operatorname{Cov}(P_A,X^2)\le S(A;X,X),\qquad
S(A;X,X)=\sum_{r\ne s\in A}c_r(X)c_s(X)
                                      G_{A\setminus\{r,s\}}.
\tag{SN25}
\]

### 4.2. The needed mixed sixth cumulant

The zero-field moment--cumulant formula, with all occurrences retained,
gives the exact identity

\[
\begin{aligned}
u_6(A,X,X)={}&\operatorname{Cov}(P_A,X^2)-S(A;X,X)\\
&+\sum_{p\subset A,\ |p|=2}G_pD(A\setminus p,X,X)\\
&+2\sum_{r\in A}c_r(X)D(A\setminus r,X).
\end{aligned}
\tag{SN26}
\]

For clarity, before contracting the last two occurrences, the final
line is the sum over the eight choices of a cross pair between `A` and
`{b,c}`. Together with the six internal pairs and the pair `{b,c}` in
the covariance, these account for all fifteen `G M_4` terms of `u_6`.
The twelve cross pairings in `S` correct the multiplicity of the
`G G G` terms. The supplied checker verifies this polynomial identity
before coalescing the two source slots.

SN25 makes the first line nonpositive. By SN8 the second line is at
most `S`, while the third is at most `(4/3)S`. Therefore

\[
\boxed{
0\le u_6(A,X,X)\le\frac73 S(A;X,X)
\le28\left(\max_{r\in A}c_r(X)\right)^2.
}
\tag{SN27}
\]

The lower sign is the inherited SN9. In particular this is a paid
two-source-slot estimate, not an absolute local moment bound with a
nonvanishing constant after normalization.

## 5. Fifth-by-third Appell correlation and its paid upper bound

Appell cross expectations have an efficient exact partition rule. The
generating function is

\[
\left\langle
 \frac{e^{\sum_{r\in T}h_r\sigma_r}}
      {\langle e^{\sum_{r\in T}h_r\sigma_r}\rangle}
 \frac{e^{sX}}{\langle e^{sX}\rangle}
\right\rangle
=\exp\!\left(K(h,s)-K(h,0)-K(0,s)\right),
\tag{SN28}
\]

where `K` is the joint log moment generating function. Differentiating
once in each of five `h` variables and three times in `s` leaves exactly
the cumulant partitions whose every block meets both groups. Odd blocks
vanish at zero field. Their sizes and counts are

| Block sizes | Number before source contraction |
|---|---:|
| 8 | 1 |
| 6+2 | 15 |
| 4+4 | 30 |
| 4+2+2 | 60 |

Four cross pairs are impossible because the two sides have sizes five
and three. With `c_r=c_r(X)`, this gives

\[
\begin{aligned}
\langle V_TW_X\rangle={}&u_8(T,X,X,X)
 +3\sum_{r\in T}c_r u_6(T\setminus r,X,X)\\
&+3\sum_{\substack{Q\subset T\\|Q|=3}}
 D(Q,X)D(T\setminus Q,X,X)\\
&-6\sum_{\substack{Q\subset T\\|Q|=3}}
 D(Q,X)\prod_{r\in T\setminus Q}c_r.
\end{aligned}
\tag{SN29}
\]

The coefficient three selects the unique source occurrence in a
`3-local+1-source` block; the coefficient six also pairs the remaining
two source occurrences to the remaining two local marks. Occurrence
multiplicity is kept even when physical marks coincide.

The final two lines combine into

\[
3\sum_{|Q|=3}D(Q,X)
\left[D(T\setminus Q,X,X)
             -2\prod_{r\in T\setminus Q}c_r\right]\le0
\tag{SN30}
\]

by SN8 and `D(Q,X)>=0`. The eight-cumulant term is nonpositive by SN9.
Only the `6+2` channel remains for an upper bound. SN27 yields

\[
\langle V_TW_X\rangle
\le7\sum_{r\in T}c_r S(T\setminus r;X,X)
=42\sum_{\substack{Q\subset T\\|Q|=3}}
 G_{T\setminus Q}\prod_{r\in Q}c_r.
\tag{SN31}
\]

The last factor six comes from choosing one of the three elements of
`Q` as `r` and ordering the other two. Since there are ten triples and
`0<=G<=1`, this proves SN1 with constant 420. Dropping the two final
lines separately would give 540; their exact regrouping is useful.

This derivation proves no universal positive or negative sign of the
fifth-by-third cross expectation. It also does not need such a sign:
in SN17 its coefficient is positive, so only its **upper** bound is
adverse when transporting the fourth defect.

## 6. Linear attenuation and a strict mass gap

Appell generating functions also give

\[
\langle\sigma_sW_S\rangle=-D(s,S),\qquad
\langle\sigma_sV_T\rangle=u_6(s,T).
\tag{SN32}
\]

Correlate SN17 with a neighbor `s`, which is measurable outside `i`.
All terms apart from the explicitly signed coefficients have the signs
in SN7 and SN9. Consequently

\[
G_{is}=\sum_r b_{1,ir}G_{rs}
 +\sum_S|b_{3,iS}|D(s,S)
 +a_5\sum_Tu_6(s,T)\ge b_{1,is}.
\tag{SN33}
\]

Thus this linear projection remains bounded by raw-spin correlation
attenuation. It does not evade the growing-block anchor ceiling of
[collective-transport.md](collective-transport.md). Its nonlinear
channels must be retained.

In a translation- and cubic-symmetric original state, the six
coefficients `b_{1,is}` are equal to a number `b_1`, independent of `i`.
This applies to the prescribed critical free state. We next show

\[
\boxed{
6b_1\le1-\sum_{\substack{S\subset N(i)\\|S|=3}}
 |b_{3,iS}|D(i,S)
\le1-40t^3|a_3|\kappa_*<1,
\qquad \kappa_*=\frac{26449}{2886481}.
}
\tag{SN34}
\]

The proof avoids an assumed asymptotic correlation ratio. For `L>0`
use the auxiliary summable source

\[
X_L=\sum_{y\ne i}e^{-\|y-i\|_1/L}\sigma_y.
\tag{SN35}
\]

It excludes `i`, so the heat-bath conditioning is legitimate. If
`C_L=sum_y e^{-||y-i||_1/L}G_iy`, translation invariance and the
neighbor shift bound on the exponential weights give

\[
c_s(X_L)\ge e^{-1/L}C_L-G_{is}
=e^{-1/L}c_i(X_L)+e^{-1/L}-G_{is}.
\tag{SN36}
\]

For all sufficiently large `L`, the last two terms have nonnegative
sum, since `G_is<=tanh(6 beta)<1`. Also `c_i(X_L)>0` because `t>0`.
Correlating SN17 with `X_L`, applying SN10 to the cubic term and SN9 to
the quintic term, gives

\[
1\ge6b_1e^{-1/L}+\sum_S|b_{3,iS}|D(i,S).
\tag{SN37}
\]

Let `L` tend to infinity. Finally, conditioning on `sigma_i=+` produces
only nonnegative fields, so GHS and the exact pinned identity give

\[
D(i,a,b,c)
=2G_{ia}G_{ib}G_{ic}
 -\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_i=+)
\ge2t^3
\tag{SN38}
\]

for distinct neighbors `a,b,c`. The bound `G_is>=t` follows by deleting
all edges except the one nearest-neighbor bond and applying GKS.
There are twenty triples, and SN20--SN21 give their coefficient lower
bound. This proves SN34. The stronger local field-removal constant from
the earlier note is not needed.

The auxiliary exponential source proves a coefficient statement only.
It does not replace the compact smooth source in the collective result.

## 7. The complete actual-site identity and its paid error

Let `w>=0` be a finite source in the original lattice and write

\[
X=X_w,\quad X^{(i)}=X-w_i\sigma_i,\quad
\mathsf D(w)=D(X,X,X,X),\quad
\mathcal R(w)=2\sum_iw_i c_i(X)^3.
\tag{SN39}
\]

For each source root `i`, define

\[
H_{3,iS}=\langle W_SW_{X^{(i)}}\rangle,\qquad
H_{5,iT}=\langle V_TW_{X^{(i)}}\rangle.
\tag{SN40}
\]

Because `X^(i)` is measurable outside `i`, SN17 gives the exact identity

\[
D(i,X^{(i)},X^{(i)},X^{(i)})
=b_1\sum_{s\sim i}D(s,X^{(i)},X^{(i)},X^{(i)})
 +\sum_S|b_{3,iS}|H_{3,iS}-a_5\sum_TH_{5,iT}.
\tag{SN41}
\]

Neighbors in the source are allowed; only the eliminated site itself
has been removed. Introduce the linear term and the favorable/adverse
odd budgets

\[
\begin{aligned}
\mathcal T(w)&=b_1\sum_iw_i\sum_{s\sim i}
                    D(s,X^{(i)},X^{(i)},X^{(i)}),\\
\mathcal N(w)&=\sum_iw_i\left[
  \sum_S|b_{3,iS}|(H_{3,iS})_+
       +a_5\sum_T(-H_{5,iT})_+\right],\\
\mathcal E(w)&=\sum_iw_i\left[
  \sum_S|b_{3,iS}|(-H_{3,iS})_+
       +a_5\sum_T(H_{5,iT})_+\right].
\end{aligned}
\tag{SN42}
\]

Here `x_+=max(x,0)`. Then the signed nonlinear budget in SN3 is
`Q=N-E`, and

\[
\sum_iw_iD(i,X^{(i)},X^{(i)},X^{(i)})
=\mathcal T(w)+\mathcal Q(w).
\tag{SN43}
\]

The inherited cubic paid bound [CS, CS3 and its source contraction] is
`H_{3,iS}>=-6 product_{s in S} c_s(X^(i))`. SN1 pays the other adverse
channel. GKS gives `c_i(X)>=G_is c_s(X)>=t c_s(X)`, hence
`c_s(X^(i))<=c_i(X)/t`. With twenty triples and six quintuplets,

\[
\boxed{
0\le\mathcal E(w)\le C_\beta\mathcal R(w),\qquad
C_\beta=t^{-3}\big(60|a_3|+1260a_5\big).
}
\tag{SN44}
\]

Every channel in this bound comes from the actual six-neighbor
conditional map. No three-terminal separator hypothesis is inserted.
The constant is deliberately elementary and is not claimed optimal.

For completeness, the root-exclusion contact cost has an exact formula.
Since `D(i,i,X,X)=2c_i^2`, `D(i,i,i,X)=2c_i`, and `D(i,i,i,i)=2`,

\[
\begin{aligned}
0\le\mathsf D(w)
-\sum_iw_iD(i,X^{(i)},X^{(i)},X^{(i)})
&=\sum_i\big(6w_i^2c_i^2-6w_i^3c_i+2w_i^4\big)\\
&\le6\sum_iw_i^2c_i^2
\le6\|w\|_\infty Mv,
\end{aligned}
\tag{SN45}
\]

where `M=sup_i c_i(X)` and `v=v(X)`. Nonnegativity also follows directly
from the nonnegative fourth-defect kernel. The upper bound uses
`c_i>=w_i` and `sum_i w_i c_i=v`.

If the source exclusion in `T` is temporarily removed, define
`T_0=b_1 sum_i w_i sum_{s~i}D(s,X,X,X)`. Multilinearity, nonnegativity,
and SN8 similarly give

\[
0\le\mathcal T_0-\mathcal T
\le\frac{36b_1}{t}\sum_iw_i^2c_i^2
\le\frac{36b_1}{t}\|w\|_\infty Mv.
\tag{SN46}
\]

For example, the lost cube at fixed `i,s` is at most
`3w_iD(s,i,X,X)<=6w_i c_s c_i`; summing its six neighbors and using
`c_s<=c_i/t` gives the displayed constant.

## 8. Original diffuse profiles: the nonlinear channels retain a fixed fraction

Now use exactly the source family of session 3 [PE]: fixed nonzero
nonnegative `f in C_c^infinity(R^3)`,

\[
V_R=\sum_{i,j}f(i/R)f(j/R)G_{ij},\quad
b_R=V_R^{-1/2},\quad w_i=b_Rf(i/R),\quad v(X_R)=1.
\tag{SN47}
\]

Write `chi_R=sum_{||z||_infinity<=R}G_0z`, `W_R=sum_i w_i`,
`M_R=sup_j c_j(X_R)`, and
`eta_R=m_c(W_R ||w||_infinity)`. The inherited all-scale estimates are

\[
\begin{gathered}
V_R\asymp_fR^3\chi_R,\quad
M_R\le C_fb_R\chi_R,\quad W_R^2\asymp_fR^3/\chi_R,
\quad cR\le\chi_R\le CR^2,\\
\eta_R\longrightarrow0,\qquad
\mathsf D(w)\ge\frac3{8W_R^2\eta_R^2}
\ge c_f\frac{\chi_R}{R^3\eta_R^2},\qquad
\mathcal R(w)/\mathsf D(w)\le C_f\eta_R^2.
\end{gathered}
\tag{SN48}
\]

The relative regression statement is [PE, PE12--PE13]; it uses actual
critical magnetization continuity, not a magnetization exponent. The
uniform supremum over all sites in the convolution bound is recorded
in the current [NS, NS8], building on that unit's earlier source
estimates. These are inherited source inputs, not re-proved inequalities
about conditional or modified graphs.

The additional ingredient here is cancellation of the first source
derivative in the six-neighbor linear term. Let

\[
(\Delta_{\rm d}w)_j=\sum_{|e|_1=1}w_{j-e}-6w_j.
\tag{SN49}
\]

Translation and cubic symmetry made `b_1` common to all six directions.
Changing the summation variable in `T_0` therefore gives exactly

\[
\mathcal T_0
=\lambda\mathsf D(w)
 +b_1\sum_j(\Delta_{\rm d}w)_jD(j,X_R,X_R,X_R).
\tag{SN50}
\]

For a fixed compact `C^2` profile, symmetric second differences give
`||Delta_d w||_1<=C_f b_R R`; its support has `O_f(R^3)` sites and
each difference is `O_f(b_R/R^2)`. SN8 and SN48 imply

\[
|\mathcal T_0-\lambda\mathsf D(w)|
\le2b_1M_R\|\Delta_{\rm d}w\|_1
\le C_fb_R^2\chi_R R\le C_fR^{-2}.
\tag{SN51}
\]

This use of the **second** source difference is material. A first
difference estimate would not give the same conclusion from the
available all-scale bounds. Meanwhile
`||w||_infinity M_R<=C_f b_R^2 chi_R<=C_f R^{-3}`, so both SN45
and SN46 cost `O_f(R^{-3})`.

Combining the exact SN43 with these estimates yields

\[
\mathcal Q(w)=(1-\lambda)\mathsf D(w)+O_f(R^{-2}).
\tag{SN52}
\]

The error is relatively small without an assumed lower Binder
amplitude: by SN48,

\[
\frac{R^{-2}}{\mathsf D(w)}
\le C_f\frac{R\eta_R^2}{\chi_R}\le C_f\eta_R^2\longrightarrow0.
\tag{SN53}
\]

Finally SN44 and SN48 give `E/D<=C_f eta_R^2`, and `N=Q+E` gives

\[
\boxed{
\frac{\mathcal Q(w_R)}{\mathsf D(w_R)}\longrightarrow1-\lambda,
\qquad
\frac{\mathcal N(w_R)}{\mathsf D(w_R)}\longrightarrow1-\lambda,
\qquad
\frac{\mathcal E(w_R)}{\mathsf D(w_R)}\longrightarrow0.
}
\tag{SN54}
\]

The first two errors are bounded in absolute value by `C_f eta_R^2`
for all sufficiently large scales. SN34 supplies a strictly positive,
explicit lower bound for `1-lambda`. This argument does not assign an
individual sign to each cubic or quintic expectation; no
individual-channel dominance is asserted.

Every quantity `Q,N,E,D,R` is homogeneous of degree four in the source
weights. Hence the ratios in SN54 hold also for any positive scalar
multiple of this same fixed diffuse profile, including its pressure
amplitude normalization. The proof used variance one only to express
the inherited source estimates cleanly.

## 9. Finite-replica cuts and the remaining propagation target

### 9.1. The retained signed observable itself needs only three replicas

The complete signed combination has a lower replica degree than the
separate quintic channel. At root `i` put `Y=X^(i)` and define

\[
\begin{aligned}
A_{k,i}&=\langle m_iY^k\rangle
 =\sum_{r\in\{1,3,5\}}a_r
       \sum_{\substack{S\subset N(i)\\|S|=r}}\langle P_SY^k\rangle,\\
L_{k,i}&=\sum_{s\sim i}\langle\sigma_sY^k\rangle,
\qquad v_i=\langle Y^2\rangle,\qquad k\in\{1,3\}.
\end{aligned}
\tag{SN55}
\]

Directly from SN3,

\[
\boxed{
\mathcal Q(w)=\sum_iw_i
 \left[-A_{3,i}+3v_iA_{1,i}+b_1L_{3,i}-3b_1v_iL_{1,i}\right].
}
\tag{SN56}
\]

Each `A`, `L`, and `v_i` is a linear combination of ordinary one-replica
moments, with known heat-bath coefficients; moments through order eight
may occur. By SN18, `b_1` is a constant plus a linear combination of
ordinary `G` and `M_4`. Thus SN56 has products of **at most three**
ordinary moments. A common-marginal three-replica lift makes `Q`
affine. The fourth-degree products introduced when individual Appell
channels are expanded cancel in their complete signed combination.
Neither the ratio `Q/D` nor the positive-part quantities `N,E` are
thereby affine observables.

### 9.2. Paying individual channels uses up to four replicas

The further bounds have explicit finite moment forms:

1. SN26--SN27 give a three-replica mixed-sixth-cumulant row
   `u_6(A,X,X)<=(7/3) S(A;X,X)`. All its terms are products of at most
   three single-replica moments.
2. SN29 is an exact fifth-by-third Appell row. Its moment expansion has
   products of at most four single-replica moments. SN31 gives the
   corresponding one-sided cut with the explicit coefficient 42 and
   ten local triples. A four-replica lift suffices to make this row
   affine, with independent replicas and the same actual marginal.
3. The actual conditional identity SN41, with source slots disjoint
   from the eliminated root, is retained. Source occurrences at the
   neighbors and repeated source occurrences remain allowed.

There are no free normal-ordering coefficients: `G`, `M_4`, and the
Appell coefficients all refer to the same actual marginal. In a replica
LP, their products must be represented by that common-marginal lift;
they cannot be substituted as independent covariances. The algebraic
coefficients and the local heat-bath coefficients are explicit, so the
finite rows can be inserted without choosing an unproved scaling
exponent. This note does not implement or solve that enlarged LP.

The signed collective certificate supplied by SN54 is the entire
neighbor-field combination in SN3, whose eventual positive sign follows
from that theorem. The favorable channel sum in SN42 has the same
relative limit but contains nonlinear positive-part operations. Keeping
only the raw-spin linear component loses
the fixed fraction `1-lambda`; SN33 also keeps that projection within
the previous raw-terminal attenuation mechanism. Conversely, retaining
the nonlinear combination preserves the fourth defect **relatively**
at the original source scale.

What remains is an absolute or cross-scale lower bound on this retained
collective nonlinear observable, normalized by `v(X)^2`. SN54 alone
does not supply it: both sides may vanish together. A future block map
would need to carry these joint local/source channels, or a proved
substitute for them, through another scale; the present calculation
does not assert closure of the degree-five family under repeated block
elimination. The blocked sign question has been replaced by an actual
paid quintic inequality, but scale-independent nonlinear mass remains
open.

### 9.3. Publication-scope clarification: the nonlinear density can mix with spin

Session 8's parallel
[heatbath-observable-quotient.md](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md),
at `0576d407b26890734014f58d8faff8e5e15fffc7`, blob
`29267a57924ead8ff4a596bbcb4a517d26c939d6`, HO11/HO15 and
HO18--HO19, gives a useful interpretation of the retained density.
For the fixed translation-invariant actual-law coefficient `b_1`, set
`g_i=m_i-b_1 sum_(s~i) sigma_s` and `eta_i=sigma_i-m_i`. Then exactly

\[
 g_i=(1-\lambda)\sigma_i-\eta_i-b_1\Delta_{\rm disc}\sigma_i,
 \qquad \lambda=6b_1.
 \tag{SN57}
\]

Here `eta_i` has zero conditional mean given every spin outside `i`.
Consequently `E eta_i eta_j=0` when `i` and `j` are distinct and
nonadjacent, and `E eta_i^2<=1`. A sufficient direct bound is therefore
`Var(sum_i w_i eta_i)<=7 sum_i w_i^2`. Summation by parts in SN57 gives

\[
 \left\|\sum_iw_i g_i-(1-\lambda)X\right\|_2
 \le\sqrt7\,\|w\|_2+|b_1|\,\|\Delta_{\rm disc}w\|_1.
 \tag{SN58}
\]

For the variance-normalized fixed diffuse sources above, these two terms
are respectively `O(chi_R^(-1/2))` and `O((R chi_R)^(-1/2))`, and vanish.
Thus the summed nonlinear density has the same possible field limits as
`(1-lambda)X`; existence of a limit is not asserted. This is a specialization
of the parallel observable-quotient mechanism, not a new universality
claim. Its Walsh coefficient is not identified with the Appell coefficient
here.

In particular, microscopic Appell degree does not make this density a
separate cubic or quintic macroscopic field. Its spin-field component can
carry the relative response in SN54 even if the normalized fourth defect
vanishes. This reinforces the need for the absolute connected-response
or cross-scale amplitude input stated above. The `L^2` comparison alone
is not used to prove a relative fourth-cumulant estimate.

## 10. Exact checks and source provenance

The new standard-library checker
[six-neighbor-appell.py](six-neighbor-appell.py) uses integer and rational
arithmetic only. Its saved result is
[six-neighbor-appell.json](six-neighbor-appell.json). It checks:

- all 64 Walsh identities as polynomial identities in `t`;
- the rational endpoint bounds in SN19 and SN21;
- the fifth Appell inverse by an independent generating-function
  recurrence;
- the twelve mixed covariance pairing multiplicities;
- SN26 before identifying the two source slots;
- equality of the Appell moment expansion with the 106 even crossing
  cumulant partitions, and their contracted coefficients `1,3,3,6`.

It was run once for this new batch with

```bash
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --offline python \
  research/critical-3d-ising-conformal-limit-phase-2-session-10/work/six-neighbor-appell.py
```

All assertions passed. These checks certify new finite algebra and
occurrence bookkeeping. They do not test or independently verify the
inherited correlation theorems, the critical-temperature certificate,
or the session-3 asymptotic inputs. No random finite-graph search or
rerun of the earlier cubic checker was made in this batch.

### References

- **[L]** Joel L. Lebowitz, *GHS and other Inequalities*,
  Communications in Mathematical Physics **35** (1974), 87--92.
  [Primary PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf).
  Theorem, equation (2.5a), for the mixed duplicated-spin inequality;
  page 91, Remark (i), for the ordinary fourth-cumulant bounds.
- **[CJN]** Federico Camia, Jianping Jiang, Charles M. Newman,
  *Monotonicity of Ursell functions in the Ising model*,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2).
  Equations (4)--(6) state the finite zero-field pair-Ising setting
  and the alternating Ursell sign; Theorem 1 explicitly includes
  repeated marks. The sign is credited there to Shlosman.
- **[ST]** Phase 1 unit 3.3.3,
  [exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md),
  Theorem 1 and Section 7. This inherited theorem was read in the
  preceding batch and is not re-proved or re-audited here.
- **[FL]** Session 1,
  [interface-boundary-02.md at the current baseline](https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md),
  FL9--FL10; source blob `b2830de439cb46cd63cc6053975308c5c79a0162`.
  The rational bound proves `4 tanh(beta_c)<1199/1200`.
- **[CS]** This unit,
  [cubic-terminal-sign.md](cubic-terminal-sign.md), CS3 and its
  nonnegative-source contraction. Published in the preceding batch
  `04eefb254068a393efea18badf1f41e3590d267e`.
- **[PE]** Session 3,
  [pin-evolution.md at the current baseline](https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md),
  PE4--PE5 and PE12--PE13, for actual fixed-profile normalization and
  relative regression negligibility from critical magnetization
  continuity.
- **[NS]** Session 3,
  [native-separator.md at the current baseline](https://github.com/TheorySwampland/ising-model-cache/blob/15b515e7baef229dc48c925aa722bb5cb84227ca/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-separator.md),
  NS8, for the recorded all-site source-convolution bound and all-scale
  susceptibility comparisons. No native-current collision theorem is
  needed in the proof above.
