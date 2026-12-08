# Two traceless stresses on the common magnetic diagonal

Assume the contact-free unitary conformal radial magnetic hypotheses, with covariance
\(A|x|^{-2\Delta}\), \(1/2<\Delta<3/2\), on the branch passing the
[four- and six-magnet charge tests](odd-charge-defect.md). Use the unit-normalized
traceless quadratic \(W_r\) with the smooth average of split radii in
[the vacuum calculation](vacuum-stress-diagonal.md). Write \(z=x-y\),
\(Y=(x+y)/2\) and \(\mathbf p=(p_1,\ldots,p_n)\). For each fixed magnetic
degree the original two-quadratic experiment has a limit on every compact
smooth joint test \(H(Y,z,\mathbf p)\) satisfying
\[
             \partial_z^\alpha H(Y,0,\mathbf p)=0,\qquad |\alpha|\le3.    \tag{1}
\]
All magnetic positions can coincide with one another and with the common stress
center. No counterterm is needed on these tests. More precisely omitting a
smooth tube of radius \(\epsilon\) around \(z=0\) changes the limiting
reading by \(O_{n,H}(\epsilon)\), locally uniformly on bounded smooth
test families. On arbitrary joint tests this determines an extension of
transverse scaling degree at most six, up to contact distributions of normal
order at most three. The coefficients on the magnetic diagonal of those
contact terms are not determined by this bound.

## A shell estimate with magnetic points on both sides

Use a dyadic partition in \(|z|\asymp\ell\) inside a fixed physical box,
\(0<\ell\le1\). Tile the two stress coordinates by smooth windows of
diameter comparable to \(\ell\). There are \(O(\ell^{-3})\) contributing
ordered pairs of windows at this scale. Center dilation by \(\ell\) at the
midpoint \(o\) of such a pair of windows. The normalized centers \(X,X'\)
are in a fixed compact set and separated by a fixed positive distance. Work
first with a split \(a=r/\ell\) sufficiently small depending on \(n\).
The stress integrals have net dilation weight one each (dimension and
integration dimension both three).

For each configuration of normalized magnetic points choose an empty annulus
about the window origin, leaving \(k\) near points in a ball of radius \(R\)
and all other points beyond \(D R\). Here \(D\) is a sufficiently large
constant depending only on \(n\). This may be done with finitely many smooth
cutoffs and uniformly bounded derivatives in the normalized variables. For
example take \(n+1\) annuli with disjoint enlarged closures and with radii in a
fixed geometric progression, starting outside the stress windows. For each
annulus take smooth inner and outer cutoffs, equal to one on either side of
its enlarged annulus, with a gap of ratio \(D\) between their supports.
The sum over annuli of the products (one inner-plus-outer cutoff for each
point) is at least one. Divide by this sum and expand each product over the
near/far assignments. The possible radii \(R\) form a finite list.

At the normalized scale put a pole \(P\) in a small ball around the
midpoint of \(X,X'\), clear of all near points by a distance \(c_n>0\).
Such a pole exists by excluding \(n\) small balls. Invert by
\(g(q)=(q-P)/|q-P|^2\). Choose a time normal in a small cap about the
stress separation direction. The two stress images have opposite time signs
and fixed clearance from the central plane. Exclude the belts on which
\(|e\cdot(q-P)|<c'_n|q-P|\) for any near point. The area of each belt is
\(O(c'_n)\), so some normal and an open cone about it remain, with a uniform
strict inequality if the narrower constants are used. After inversion
every near point has time of magnitude at least \(c''_n/R\), while every
far point has norm at most \(2/(DR)\). Choose \(D\) using the former
constant; it is independent of \(R\). All near images stay in a bounded
ball because of the pole clearance.

On a neighborhood of the normalized near configuration choose one bounded
ball on each side of the middle slab, containing strictly all near images on
that side, including one stress center. Such balls exist by enclosing a
bounded subset of a strict half-space in a sufficiently large ball tangent
to a slightly deeper separating plane. Shrink the cone of normals so that the
fixed balls retain clearance from the planes bounding the slab. The pole, balls,
assignments and cone can all be fixed on this neighborhood. The inverse images
of the balls are bounded balls, since the original balls avoid the inversion
image of infinity. Passing to finitely many neighborhoods and a smooth
partition on the compact set of normalized stress centers and near points
gives uniform constants. All closures can be taken strictly inside the
relevant observing balls, including the quadratic support for small enough
\(a\).

Fix the physical far positions for the moment. For each finite patch the joint
mask in the normalized stress and near coordinates can be expanded into a
sum of products of smooth left and right masks. On compact product boxes this
follows by Fourier series with cutoffs. The sum of the products of any two
fixed finite derivative seminorms is bounded by one higher finite seminorm of
the joint mask. In the original normalized balls the
[strong one-stress bound with arbitrary magnetic collisions](two-stress-magnetic-collision.md#strong-convergence-in-a-single-observing-region)
bounds the norm prepared on either side, uniformly in \(a\). For the upper
part of the dimension range use the [odd-sector shell estimate](odd-charge-defect.md);
it bounds the same vector in the enclosing sphere before testing it against
exterior states. A smooth average over splits preserves both bounds. Mapping
these preparations to the inverted balls preserves their reflected norms by
conformal covariance of their constituent magnetic moments. This step does
not assume that the finite quadratic itself is a conformal primary. Nest the
balls into the enclosing half-spaces using radial or planar contraction.

Within the patch cone choose the normal so that the time differences of
all pairs of inverted far points exceed \(c\) times their Euclidean
separation in absolute value, by the same finite belt argument.
Coinciding far points can first be omitted on a null set. Each of these
magnets is now inserted between the two preparations with the
[buffered point bound](buffered-point-stress.md). Choose disjoint time
buffers of radii comparable, up to patch constants, to the minimum of one
and the nearest other inverted far-point distance. Products of their norms
and the norms of the two prepared states bound the whole reading. This
choice of normal enters only the estimate and differentiations of the
joint mask are all made earlier at fixed far coordinates.

In physical units put \(b=o+\ell P\), \(u_i=(p_i-b)/\ell\). For a far
magnet the dilation and inversion weights are
\(\ell^{-\Delta}|u_i|^{-2\Delta}\). The inverted distances equal
\(|u_i-u_j|/(|u_i||u_j|)\). Since \(|u_i|\gtrsim1\) and
\[
  \frac{|u_j|}{|u_i||u_i-u_j|}
                  \le |u_i|^{-1}+|u_i-u_j|^{-1},
\]
its weight times its buffer cost is bounded by \(C_n d_i^{-\Delta}\),
where \(d_i\) is the minimum of one, \(|p_i-b|\) and all distances
to other far magnets. The product of these bounds integrates uniformly in
\(b\) on a bounded physical box. To see this, expand the maxima using a
finite sum of directed graphs with each vertex choosing either a unit
factor, an edge to the fixed anchor or an edge to another vertex. Integrate
incoming leaves using local \(L^1\) of \(|q|^{-\Delta}\). The remaining
cycles have length at least two. The compact-box kernel belongs to
Hilbert–Schmidt class for \(2\Delta<3\), which bounds every such cycle
integral, including a doubled edge. Rooted components have no remaining
cycle and the anchor is fixed independently of the far variables.

Each normalized near magnet including its integration costs
\(\ell^{3-\Delta}\). Combining these factors, the number of windows and
the far bound yields the shell estimate
\[
  |\langle W_r W_r\Phi^{\otimes n},H_{\ell}\rangle|
  \le C_n\ell^{-3}\sum_{k=0}^n\ell^{k(3-\Delta)}M_{\ell}(H).          \tag{2}
\]
Here \(H_{\ell}\) includes the smooth dyadic shell cutoff.
\(M_\ell\) may be taken to be the supremum on a slightly enlarged shell of
scaled derivatives \(\ell^{|\gamma|}|\partial^\gamma H|\) up to a fixed
finite order depending on \(n\) and the box. Cutoff and partition derivatives
in the normalized near variables are bounded independently of the physical
far positions. If (1) holds, Taylor's formula gives
\(M_\ell(H)\le C_n\ell^4\|H\|_{C^{N_n+4}}\), including derivatives
in the midpoint or magnetic variables. Thus (2) is summable with tail
\(O_{n,H}(\epsilon)\).

## The innermost region and the distribution on general tests

For \(|z|\le C_n r\), integrate the external magnetic variables directly
in the Ising pairing majorant. Edges ending at an integrated magnet cost
a bounded constant unless both ends are internal to the two quadratics.
At scale \(r=1\) the absolute kernels of the two quadratics have bounded
support, finite internal-pair integrals and bounded \(L^2\) norms by the
[vacuum kernel estimate](vacuum-stress-diagonal.md). These bounds handle
every remaining *partial* internal pairing as well. For a single crossed
edge integrate out the free slots and use the bounded integral operator
with kernel \(|q-q'|^{-2\Delta}\) on a bounded box; for two crossed
edges use its tensor square. Internal pairs in the same quadratic use
the internal-pair integral directly. Rescaling gives at worst
\(C_n r^{-6}\) after the magnetic integrations: each absent internal
contraction gains a power \(r^{2\Delta}\) relative to a complete internal
pairing. With the tube volume and (1) the cost is \(O_{n,H}(r)\).
Together with (2) and the known limit off \(z=0\), this proves convergence
on (1) independent of the smooth probability used for the radial average.

For a fixed even compact smooth cutoff \(\chi(z)\) equal to one near zero
define, on any smooth joint test, the prescription
\[
 H\longmapsto H-\chi(z)\sum_{|\alpha|\le3}
       \frac{z^\alpha}{\alpha!}\partial_z^\alpha H(Y,0,\mathbf p).       \tag{3}
\]
This is again a compact test, now satisfying (1). The resulting extension
has transverse scaling degree at most six. Indeed test against
\(\lambda^{-3}H(Y,z/\lambda,\mathbf p)\) after (3). On shells
\(\ell\lesssim\lambda\) the Taylor remainder in the scaled seminorm in
(2) is bounded by \(C_H\lambda^{-7}\ell^4\). Beyond the support of the
rescaled test, the Taylor terms of degree \(j\le3\) contribute at most
\(C_H\lambda^{-3-j}\ell^{j-3}\) per shell. The resulting bound is
\(C_H\lambda^{-6}(1+|\log\lambda|)\). A difference of extensions
supported on \(z=0\) with this scaling degree can have only
\(\partial_z^\alpha\delta(z)\), \(|\alpha|\le3\), with distributional
coefficients in \((Y,\mathbf p)\). Changes of cutoff in (3) have precisely
this form, with no assertion that every possible difference is realized
by a change of cutoff.

At a fixed split approximate the quadratic kernels by smooth magnetic
smears as in the vacuum estimate. Magnetic pairing domination also bounds
the errors with external smears by the partial-pair bounds above (constants
may depend on the fixed split and box). Fixed smooth stages lift by the
original magnetic moment convergence. A slow common diagonal on compact
smooth test families, exhausting boxes and magnetic degree, gives the
stated readings on the original magnetic subsequence and retains the
previous single-stress limits. Prescription (3) subtracts jets of the
joint experiment. Fixing the physically normalized local contacts of the
traceless product on general magnetic tests requires additional input;
the [vacuum and trace prescriptions](vacuum-stress-diagonal.md) address
those two sectors separately.
