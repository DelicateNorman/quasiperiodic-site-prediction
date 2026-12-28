# Reading a missing lattice site

## Does quasiperiodic order give the same leading error as random sampling?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal proposers. Research question and supporting results for review.

Consider a perfectly ordered binary decoration. Hide just one site. To predict its occupation, one can use the exact geometry and every labelled site in a surrounding square, including the vacancies. The phase of the decoration is unknown.

We compare this local experiment with the same number of known, independently placed probes of phase space. In the second experiment the material is still described by **one** unknown phase. Only the probe locations are randomized.

**Question.** In the golden, circular model on page 2, does the ratio of the optimal error probabilities tend to one?

**Results here.** Both errors have inverse-area order. We identify the random benchmark by a Poisson line cell. For the ordered array we give a sufficient local limit criterion, prove the first two factorial moment limits behind that criterion, and bound the loss missed by discarding distant phase ambiguities.

We also give a finite computation. For example, the 104 extra bits obtained by enlarging radius 5 to radius 7 have exactly zero value for this decision. Other enlargements have substantial value. Neither the finite plateaus nor the second moments settle the leading constant.

The physical radius below counts lattice spacings. All disk radii, lengths and areas in the inference calculation refer instead to the internal phase coordinate.

\newpage

# Two finite experiments

Let $U$ be uniform on the flat area-one torus $\mathbb T^2$. Write $d$ for geodesic distance, $D$ for the disk about zero of radius $r=1/8$, and
$$
 \alpha=(\sqrt5-1)/2,\quad c_i=\alpha i \pmod{\mathbb Z^2},
 \qquad X_i={\bf1}\{d(U,c_i)<r\},\quad i\in\mathbb Z^2 .
$$
Boundary conventions have no effect. The target is $X_0$. For each integer $R\ge1$ observe the bits with their indices for
$$
 0<\|i\|_\infty\le R,\qquad M=4R(R+1).
$$
Let $p_R$ be the minimum probability of an incorrect bit, over all functions of these data. Every parameter except $U$ is known.

For $e_M$, replace the $M$ observation centers by independent uniform points of the torus, independent of $U$. Reveal the points **and** their disk-test bits. The target stays at the origin. Use the optimal rule for the realized design, then average its risk over that design.

## Proposed problem

Prove or disprove
$$
                     \lim_{R\to\infty}p_R/e_{4R(R+1)}=1 .
$$
Equivalently, does $Mp_R$ converge to the positive constant on page 13? A proof of a different limit or of a separated subsequence suffices for a negative answer. The limit is over all integer radii; no averaging over a radius, frequency or disk size is allowed.

\newpage

# A finite form of rigidity

Translating the physical array translates its uniform phase. The two independent irrational coordinate actions give an ergodic stationary field. Fourier expansion in the phase shows that its occupation spectrum is pure point: each phase character $k$ contributes at $\alpha k$ modulo reciprocal lattice vectors. No thermal noise, phase drift, displacement disorder or missing observations other than the center are present.

A phase average here also has a spatial meaning. For any fixed finite rule, the sets of true phases producing a particular word and target bit have boundary in a finite union of circles. Product equidistribution identifies their areas with spatial frequencies in large square samples.

Thus the question concerns reconstruction of the occupation in the **ideal** structure, for instance before seeing what happened at a defect. It cannot recover an independent random flip at the hidden site.

## Information in a word

Fix a design. Let $A(w,b)$ be the area of all phases producing observation word $w$ and target bit $b$. The optimal risk is
$$
             \sum_w \min\{A(w,0),A(w,1)\}.
$$
Indeed the posterior is uniform on the compatible phase set $P$ of the word. Define $L(U)$ as the lesser fraction of $P$ on the two sides of the target boundary. The same risk is $\mathbb E_U L(U)$. This is the conditional Bayes loss, not the error indicator at $U$.

Areas **must be pooled by word** before taking a minimum. In particular there is no promise that $P$ is connected. Null boundaries can be omitted from all the phase sets below.

\newpage

# A protected part of the boundary

**Proposition 1.** There is a constant $a>0$ such that $p_R\ge a/M$.

Write $\|x\|$ for distance to the nearest integer. For $k\ne0$ and $m$ a nearest integer to $k\alpha$, the algebraic integer $k\alpha-m$ has nonzero integral norm. Its conjugate has magnitude at most $C|k|$. Hence
$$
                        \|k\alpha\|\ge c/|k|.
$$
All centers, including the origin, in an index square of side $O(R)$ are therefore mutually separated by at least $c'/R$. The constants in our estimates may depend on fixed geometric choices.

Parametrize the target circle by $r n_\theta$, $n_\theta=(\cos\theta,\sin\theta)$. Delete angles within distance $\delta=b/R^2$ in phase space of any other test boundary. Only centers with a lift $z$ of length $s\le 2r+\delta$ can matter. This lift is unique for small $b$.

A necessary condition for deletion by this center follows by squaring the distance:
$$
     |\cos(\theta-\arg z)-s/(2r)|\le C\delta/s .
$$
For $s\le r$ the angular length is at most $C\delta/s$, since $b$ can be chosen so the interval stays away from both extrema. In a radial bin $[j/R,(j+1)/R)$ there are at most $C(j+1)$ centers by disjoint disks of radius $c''/R$. The first bin uses $s\ge c'/R$. Summing gives $O(\delta R^2)$.

\newpage

# Tangency and a pairing bound

For $r<s\le 2r+\delta$, any one angular length is bounded by $C\sqrt{\delta}$, using the square-root behavior of inverse cosine. There are $O(R)$ centers with $|s-2r|\le 1/R$, by the same packing bound on an annulus. The cost of this entire band is $O(\sqrt b)$.

Farther inside, use the bins
$$
       j/R\le 2r-s < (j+1)/R,\qquad j\ge1 .
$$
Each has $O(R)$ centers. Since $\delta$ is small compared with $j/R$, the inverse cosine estimate improves to $C\delta\sqrt{R/j}$. Summing up to $O(R)$ bins costs $O(\delta R^2)$.

The total deleted angular length is at most $C(b+\sqrt b)$. Fix $b$ so the surviving angles have measure at least $\pi$ and $\delta<r/2$.

## Integrate opposite decisions

For each surviving angle pair the two phases
$$
                   (r-t)n_\theta,\quad (r+t)n_\theta,
                     \qquad 0<t<\delta .
$$
The radial segment meets no observation boundary. Both phases give the same word but opposite target bits. Even with a randomized rule the two probabilities of error sum to one. Weighting with the smaller polar Jacobian thus gives
$$
                 p_R\ge\pi\int_0^\delta(r-t)\,dt
                           \ge \pi r\delta/2 .
$$
This proves the lower bound without having to identify the rest of either decision region. A bound using the worst angular length for every center would lose a power of $R$.

\newpage

# Locating the phase by thin sectors

Let $B$ be a square of $L\times L$ consecutive indices. Let $P_B(U)$ be the full compatible set for its actual word and $\Delta_B$ its diameter. We prove
$$
              \Pr(\Delta_B>Ct)\le C'/(L^2t)
                      \qquad (0<t<t_0).
$$

Take eight evenly spaced directions and fixed small sectors of half-width $\pi/16$ around them, based at $U$. In each sector seek a center $c_i$, $i\in B$, at distance in $(r-2t,r-t)$, with $t_0<r/8$. These are positive tests.

If every sector succeeds, any compatible $V$ shares a positive label with $U$, so its shortest displacement $v$ from $U$ has length at most $2r$. Choose a successful center in the sector nearest the direction opposite $v$. In local coordinates this center has the form $a n$ with
$$
             r-2t<a<r-t,\qquad n\cdot v\le-|v|/2.
$$
The difference $v-a n$ has length at most $3r<1/2$, so it realizes the torus distance. Compatibility requires $|v-a n|\le r$. Projection onto $-n$ gives $a+|v|/2\le r$, hence $|v|\le4t$.

This proves $\Delta_B\le8t$ on success. It controls remote components as well as the cell containing $U$. Next we estimate a sector failure probability for uniform $U$. Independence of centers is not available.

\newpage

# Fourier estimate for a thin arc

Use a nonzero smooth nonnegative function $\eta$ supported inside $(1,2)$ and a similar angular cutoff $\psi$ inside the sector. Put
$$
 f_t(x)=\eta((r-|x|)/t)\,\psi(\arg x)
$$
in the central chart, extended periodically. Its mass is comparable to $t$. For each integer $N\ge1$,
$$
  |\widehat f_t(k)|\le C_N t(1+|k|)^{-1/2}(1+t|k|)^{-N}.
$$
We also use the estimate with smooth radial profiles of bounded support at radius $2r$, on either side of the circle.

**Proof.** At nonzero frequency write $q=|k|$, and measure angle $\phi$ from $k$. The polar phase is $-2\pi q a\cos\phi$, with radius $a$ bounded away from zero. Split smoothly near $0,\pi$, and away from both, with $|\cos\phi|\ge1/2$ on the first pieces and $|\sin\phi|$ bounded below on the rest.

Away from the two stationary points, $N+1$ angular integrations by parts give $O_N(tq^{-N-1})$. Near them the second derivative bound for oscillatory integrals gives $O(t q^{-1/2})$ after integration in $a$.

When $tq>1$, first integrate by parts $N$ times in $a$ on these latter pieces. Derivatives on the radial amplitude cost at most $C_N t^{-N}$, over length $O(t)$. The new angular factors $(\cos\phi)^{-N}$ and their first derivatives are uniformly bounded there. The angular second derivative estimate now supplies the same $q^{-1/2}$ with the additional gain $(tq)^{-N}$. This proves the estimate.

\newpage

# A variance bound at shrinking scales

Set $D_L(h)=L^{-1}\sum_{j=0}^{L-1}\exp(2\pi i jh\alpha)$. For $0<|h|\le K$, the distances $\|h\alpha\|$ in increasing order are at least $cj/K$ at rank $j$, by separation including zero. The geometric sum bound gives
$$
 \sum_{0<|h|\le K}|D_L(h)|^2
 \le \sum_{j=1}^{2K}\min\{1,(CK/(Lj))^2\}
 \le C'\begin{cases}
 (K/L)^2& K\le L,\\
 K/L & K>L .
 \end{cases}
$$
In two coordinates the square sum of $D_L(k_1)D_L(k_2)$ in $0<\|k\|_\infty\le K$ is therefore $O(K^2/L^2)$, **including** both axes: square one plus the displayed sum and subtract one.

For $Z=L^{-2}\sum_{i\in B} f_t(c_i-U)$, Parseval and page 7 bound the variance by
$$
 \operatorname{Var} Z \le C\sum_{K=1,2,4,\ldots}
       \frac{t^2}{K(1+tK)^4}\frac{K^2}{L^2}
                   \le C'\frac{t}{L^2}.
$$
The translations of the index block only change Fourier phases. As $\mathbb E Z\asymp t$, Chebyshev bounds the empty-sector probability by $C/(L^2t)$. A union bound proves page 6. Taking a fixed small $t$ and using the bounded torus diameter extends the diameter tail, with a changed constant, to every $t>0$.

\newpage

# Entropy gives the matching order

Let $H_L$ be the Shannon entropy in nats of the $L\times L$ word. We claim
$$
                     H_L=4\log L+O(1).
$$
For the upper bound, $L^2$ circles cut the torus into at most $O(L^4)$ faces: each additional circle meets each earlier one at most twice and creates at most a constant plus its number of crossings in new faces. Words can only be fewer.

For the lower bound,
$$
 H_L=\mathbb E[-\log |P_B(U)|],\qquad
 |P_B(U)|\le C \Delta_B^2.
$$
Indeed any one point of the word set serves as center of a covering ball. Page 8 gives $\mathbb E\log^+(L^2\Delta_B)\le C$ by integrating the exponential tail on the log scale. This proves the claim.

**Proposition 2.** $p_R\le C/M$. Reveal first a square of side $\lfloor R/2\rfloor$ inside a square of side $R$, then the rest in any order. Each added bit has conditional entropy at least that given its entire punctured radius-$R$ square, since the latter contains every earlier index.

By stationarity and the binary entropy bound
$$
       -x\log x-(1-x)\log(1-x)\ge 2\log(2)\min(x,1-x),
$$
each such conditional entropy is at least $2\log(2)\,p_R$. There are order $R^2$ additions and their sum is $H_R-H_{\lfloor R/2\rfloor}=O(1)$ for $R\ge2$. This proves Proposition 2, increasing the constant for $R=1$.

\newpage

# A random line benchmark

Use the scale $m=Mr$. For a center $c$ close to the test threshold about the true phase $U$, write
$$
     c=U+(r+h/m)n_\theta,\qquad z=m(V-U)
$$
in shortest lifts. Positive $h$ means a negative bit at $U$. On bounded $z,h$ ranges the disk at $c$ gives a positive bit at $V$ precisely when
$$
 n_\theta\cdot z >
 h+\frac{|z|^2-h^2}{2m(r+h/m)}.
$$
This follows by expanding the squared distance. Thus the limiting constraint for retaining the observed bit is to stay on the side containing zero of
$$
                          n_\theta\cdot z=h .
$$

## Which line intensity?

For independent uniform centers the expected number in an infinitesimal mark element is
$$
          \frac{M(r+h/m)}{m}\,d\theta\,dh
                        \longrightarrow d\theta\,dh .
$$
On bounded bands of $h$, multinomial counts therefore converge to independent Poisson counts on disjoint continuity sets. Equivalently, the total count has a binomial-to-Poisson limit and conditional marks converge to independent uniform marks there.

Use a Poisson process with intensity $d\theta\,dh$ on $[0,2\pi)\times\mathbb R$. Define $C$ by intersecting all its closed origin-side half-planes. This is the cell containing a fixed location (the zero cell). Changing to outward normals and **positive** distances folds two mark sets together, giving $2\,d\theta\,dt$ for $t>0$ and a distance arrival rate $4\pi$.

\newpage

# Why the local cell is enough

Conditional on any $U$, let $D_M$ be $m$ times the largest distance to $U$ in the compatible set for the independent centers, using a supremum. Uniformly in $M$,
$$
                    \Pr(D_M>K\mid U)\le A e^{-aK}.
$$
Indeed use the eight sectors of page 6 with $t=K/(4m)$ while $t<t_0$. A sector has area at least $c r t$, and the probability of missing it is at most $\exp(-c M r t)$. For larger $K$ use a fixed $t_0/2$ and the bound $D_M\le m/\sqrt 2$, adjusting constants.

For the limiting line cell, constraints with outward normals in the same eight sectors and distances at most $K/2$ confine $C$ to the radius-$K$ ball if each sector is hit. The circumradius about zero therefore has an exponential tail too. The nearest line distance is strictly positive almost surely, so $C$ has positive finite area.

## A local convergence argument

Inside $|z|\le K$ a disk with $|h|>K$ cannot change its bit by the Lipschitz property of distance. For fixed $K$ and large $M$ the remaining constraints admit the local lifts on page 10. Couple the finite counts and their marks on this band to converge almost surely, for instance by inverse cumulative probabilities and common uniform variables.

Except on the finitely many limiting lines the compatible-set indicators then converge pointwise almost everywhere in the ball. Area convergence follows, and the clipped limiting set has positive area. The exponential bounds let us remove the clipping for bounded loss functionals.

\newpage

# The target boundary layer

Let $F_C(s)=|C\cap\{z_1\le s\}|/|C|$ and $g(x)=\min(x,1-x)$. Write $U=(r+s/m)n_\phi$ in a fixed small tube about the target circle. For fixed $s,\phi$ the target disk becomes, in the local coordinates,
$$
                          n_\phi\cdot z<-s
$$
in the limit, off the limiting line. The area argument on page 11 applies also with this extra cut. By isotropy of the limit,
$$
   \mathbb E[L(U)\mid U=(r+s/m)n_\phi]
                     \longrightarrow \mathbb E g(F_C(-s)).
$$
Here the expectation on the left is over probe positions, for the fixed indicated phase.

If the posterior loss is positive, the phase set reaches across the target threshold, so $D_M\ge |s|$. Thus the expectation is bounded by $A'e^{-a'|s|}$. Outside the fixed tube the contribution even after multiplication by $M$ is exponentially small by the same argument.

The factor from integration against $M$ times area measure is
$$
             M(r+s/m)\,ds\,d\phi/m
                          =(1+s/(mr))\,ds\,d\phi .
$$
It stays bounded on the tube. Dominated convergence on the growing interval (extending the integrand by zero), then changing $-s$ to $s$, gives the formula on the next page. There is no extra factor of two: the integral already counts true phases on both sides.

\newpage

# The leading constant

**Proposition 3.** For the experiment with revealed independent probe centers,
$$
 M e_M\longrightarrow
 C_* = 2\pi\int_{\mathbb R}\mathbb E\,g(F_C(s))\,ds .
$$
The constant is finite by the circumradius bound and positive because the zero cell contains a ball around the origin almost surely.

If $b_C$ is a median of the first coordinate of a point uniform in $C$, another formula is
$$
 C_*=2\pi\,\mathbb E\left[
               \frac{1}{|C|}\int_C |z_1-b_C|\,dz\right].
$$
Indeed integrate $F_C$ to the left of the median and $1-F_C$ to its right, and apply the layer integral formula for the two parts of the absolute deviation.

## An intensity check

For fixed $z$, the mean number of lines separating zero from $z$ is
$$
              \int_0^{2\pi}|n_\theta\cdot z|\,d\theta=4|z|.
$$
Thus $\Pr(z\in C)=e^{-4|z|}$ and $\mathbb E|C|=\pi/8$. This independent area calculation helps detect errors in the line simulation. It does not give the median loss: the normalization by cell area is inside the expectation.

Since $0<C_*<\infty$, the proposed problem is equivalent to $Mp_R\to C_*$. The rest of the analysis explains one sufficient local statistics statement for this convergence and how much of it can be proved directly.

\newpage

# Discarding distant ambiguity

Return to the deterministic design. Let $L_i(U)$ be the posterior loss for predicting $X_i$ from the punctured square of radius $R$ about $i$, and $h_i=m(d(c_i,U)-r)$.

**Proposition 4.** Uniformly for large $R$ and $b\ge2$,
$$
       M\,\mathbb E[L_0(U)\,{\bf1}_{|h_0|>b}]
                             \le C(1+\log b)/b .
$$
The diameter tail alone would lose a factor $M$. We use the same large-diameter event for many targets.

Take the target indices $T_R=\{i:\|i\|_\infty\le R/4\}$, and a disjoint anchor block $B$ with first indices from $\lceil R/2\rceil$ to $\lceil R/2\rceil+\lfloor R/8\rfloor-1$ and second indices from zero to $\lfloor R/8\rfloor-1$. Each target observes all of $B$ and every other target. Let $W$ be the anchor word and let $Y$ be the target vector.

Set $E=\{m\Delta_B>b\}$, an event determined by $W$. If $|h_i|>b$ and $L_i>0$, two phases in the anchor set, one of them the true phase, are separated by more than $b/m$: use a compatible phase on the opposite side of the threshold. Hence $E$ occurs.

By stationarity the expectation on the left without $M$ is the same for each $i\in T_R$. It remains to bound the sum of the losses on $E$. We have $M/|T_R|=O(1)$.

\newpage

# Localizing the entropy budget

Write $q=\Pr(E)\le C/b$. For $q>0$, condition throughout on $E$. This does not change a target's posterior given its observation word, since that word includes $W$. The entropy bound on page 9 and the chain rule in any order of the targets give
$$
 2\log(2)\,\mathbb E[{\bf1}_E\sum_{i\in T_R} L_i]
  \le q\, H(Y\mid W,E)
  =\mathbb E\left[{\bf1}_E\log\frac{A_W}{A_{W,Y}}\right].
$$
Indeed each full observation word contains $W$ and all earlier target labels. Here $A$ denotes the area of a realized word, and the entropy is under the law restricted to the event.

Split the log ratio by inserting $R^4$ into both areas. Since $R^4 A_W\le C(R^2\Delta_B)^2$, the first part is bounded above in expectation by
$$
 Cq+2\mathbb E[{\bf1}_E\log^+(R^2\Delta_B)]
                     \le C'(1+\log b)/b.
$$
For the last step integrate $\min(q,C e^{-t})$ over $t\ge0$ using page 8. For the other part Jensen gives
$$
 \mathbb E[{\bf1}_E\log(1/(R^4A_{W,Y}))]
                     \le q\log(C/q),
$$
since at most $CR^4$ joint words occur, by circle counting. This too is $O((1+\log b)/b)$. If $q=0$ there is nothing to bound. This proves Proposition 4.

The same proof bounds the entire loss on the large anchor event, even for targets close to a threshold.

\newpage

# A sufficient local limit

For $\|i\|_\infty\le2R$ let $x_i=i/R$, and let $\theta_i$ be the angle of the shortest lift of $c_i-U$ (ignore null ties). Consider the process
$$
       \Xi_R=\sum_i\delta_{(x_i,\theta_i,h_i)}
$$
on $[-2,2]^2\times S^1\times\mathbb R$ under ordinary area-uniform $U$. The label $x_i$ keeps track of the physical patch; $\theta_i$ is an internal direction.

**Proposition 5.** If $\Xi_R$ converges on every bounded offset band to a Poisson point process of intensity
$$
                       \mu=\tfrac14 dx\,d\theta\,dh,
$$
then the answer to the proposed problem is yes.

This is a sufficient condition only. In particular it avoids asking for a point process limit under phases sampled on a specified circle. We prove the first and second factorial moment limits for this process on pages 19–21.

**Count control.** For each fixed $b$, the number $N_b$ of points with $|h_i|\le b$ has uniformly bounded second moment as $R\to\infty$. To see this without invoking the later moment limits, majorize the band indicator by a fixed smooth radial bump at scale $1/m$, centered at radius $r$. Pages 7–8 apply with all angles and side $4R+1$. The unnormalized smoothed count has mean $O_b(R^2/m)$ and variance $O_b(R^2/m)$. These are bounded.

The second moment bound lets us pass expectations of sums bounded by a constant times $N_b$ under the assumed distributional convergence.

\newpage

# From points to an error functional

Fix $b$, then $K>b$. Sum $L_i$ over targets in $T_R$ with $|h_i|\le b$, but replace each posterior set by its intersection with the radius-$K/m$ ball about $U$, renormalizing before taking the lesser fraction. This truncation is an analysis device using the true phase, not a prediction rule.

The expected change of the sum is at most
$$
             \mathbb E[N_b{\bf1}_{m\Delta_B>K}]
                         \le C_b K^{-1/2}
$$
by the common anchor block, Cauchy–Schwarz and the diameter tail.

In local coordinates the truncated sum uses only marks in $|h|\le K$. At a target mark $(x,\theta,h)$ with $\|x\|_\infty\le1/4$ and $|h|\le b$, retain the **other** points with $\|x'-x\|_\infty\le1$. Their origin-side line constraints clip the radius-$K$ ball. Cut this clipped set by the target line $n_\theta\cdot z=h$ and take the smaller area fraction. Sum those fractions over target marks.

This is the limiting functional: in converging finite configurations with no points on selection boundaries, no pair on the index-distance threshold and no zero offsets, matched marks give convergence of the selected lists. Page 10 then gives almost-everywhere convergence of the disk indicators to half-plane indicators. A neighborhood of zero survives the other constraints, so the limiting denominator is positive.

The exceptional configurations have Poisson probability zero. The assumed convergence and page 16 thus imply convergence in expectation to the displayed construction on the Poisson process.

\newpage

# Removing the selected mark

In the limiting sum integrate a single target mark against $\mu$, leaving an independent Poisson process for all the other marks. On a finite band this identity follows directly by conditioning on the count: the factor $n$ for the choice of one of $n$ marks turns the Poisson weight into the mean count times the weight for $n-1$.

For any selected $x$ in $T=[-1/4,1/4]^2$, its unit max-norm neighborhood has area four and stays within the sampled index domain. Consequently the other retained marks, after dropping their index coordinates, have exactly the line intensity $d\theta'\,dh'$ of page 10, restricted to the band.

Put $C_K=C\cap\{|z|\le K\}$. More distant lines cannot cut this ball. By isotropy the limiting expected sum is
$$
       \frac{|T|}{4}\,2\pi\int_{-b}^b
                        \mathbb E g(F_{C_K}(h))\,dh.
$$
Here $F$ again refers to projection onto the first coordinate. As $K\to\infty$, bounded convergence applies for fixed $b$; the truncation error on page 17 also vanishes.

Finally the original untruncated sum with $|h_i|\le b$ has expectation
$$
       |T_R|\,\mathbb E[L_0{\bf1}_{|h_0|\le b}]
$$
by stationarity. Since $M/|T_R|\to4/|T|$, the two factors cancel. Letting $b\to\infty$ now gives $Mp_R\to C_*$ by Proposition 4 and page 13.

This proves the criterion. In particular the tail estimate needed to extract the risk is unconditional; the missing input is the local law.

\newpage

# The first two factorial moments

**Proposition 6.** On continuous test functions with compact offset support, the intensity and ordered distinct-pair measures of $\Xi_R$ converge to $\mu$ and $\mu\otimes\mu$, respectively.

For one mark, use polar coordinates about $c_i$. The density in $\theta,h$ is $(r+h/m)/m=(1+o(1))/M$ on bounded bands. Summing over $i$ and using a Riemann sum proves the first claim.

For a pair $i\ne j$ take the lift $d$ of $c_j-c_i$ closest to zero and put $s=|d|$. With bounded offsets, say $|h|,|h'|\le b$, a contribution is possible only for $s\le2r+2b/m$, where the lifts are unique for large $R$. Write
$$
       a=r+h/m,\quad a'=r+h'/m,\qquad
                d=a'n_{\theta'}-a n_\theta .
$$

## Transverse intersections

When $\varepsilon\le s\le 2r-\varepsilon$, the two possible phases for fixed distances give two branches. The absolute Jacobian of the two distances with respect to $U$ is $|\sin(\theta'-\theta)|$, by the unit gradients. Thus for a pair test function $G$, the contribution is
$$
 \frac1{m^2}\int_{[-b,b]^2}
 \sum_{\rm branches}
 \frac{G(x_i,\theta,h;x_j,\theta',h')}{|\sin(\theta'-\theta)|}
 \,dh\,dh' .
$$
For fixed $\varepsilon$ the integrand sum can be evaluated at $a=a'=r$ in the geometry, keeping $h,h'$ in $G$, with a uniform $o(1)$ error. We next average $d$ and control the excluded bands.

\newpage

# Averaging the separation vector

The measures $R^{-2}\sum_i\delta_{(x_i,c_i)}$ tend to $dx\,du$ on the index domain times the torus. To check this, restrict $x_i$ to any rectangle and use Fourier characters in $u$: each nonconstant character has at least one coordinate sum bounded independently of $R$ by the geometric sum formula. Approximation then suffices.

Taking the product gives independent integration variables $x,x',u,u'$ for the double sum normalized by $R^4$. The diagonal has vanishing normalized mass here and is outside the transverse band. The difference $d=u'-u$ is uniform, independent of $x,x'$. The two cutoff circles have zero limiting measure.

At equal radii the map
$$
                 (\theta,\theta')\mapsto
                          d=r(n_{\theta'}-n_\theta)
$$
has absolute Jacobian $r^2|\sin(\theta'-\theta)|$. On the transverse band each vector has two preimages, precisely those counted in the branch sum. Changing variables cancels the denominator and leaves
$$
        \lim_{R\to\infty} R^4 r^2/m^2=1/16 .
$$
We obtain exactly the product intensity integrated against $G$, restricted to $\varepsilon\le r|n_{\theta'}-n_\theta|\le 2r-\varepsilon$. As $\varepsilon$ decreases to zero the omitted limiting angle pairs become null.

## Near coincidence

For $s<\varepsilon$ we still have $s\ge c/R$ and $|a-a'|=O_b(R^{-2})$. The triangle identity
$$
  4a^2a'^2\sin^2(\theta'-\theta)
       =((a+a')^2-s^2)(s^2-(a-a')^2)
$$
bounds the contribution per pair by $C_b/(m^2s)$ for small $\varepsilon$. By the packing sum on page 4, summing over $j$ then $i$ costs $O_b(\varepsilon+1/R)$.

\newpage

# Almost tangent pairs

For $1/R\le2r-s<\varepsilon$, the same triangle formula gives $C_b/(m^2\sqrt{2r-s})$ per pair. Packing in bins of width $1/R$ as on page 5 gives a total $O_b(\sqrt\varepsilon)$.

Nearer tangency each pair costs at most $C_b m^{-3/2}$: in polar coordinates around one center the radial interval has length $O_b(1/m)$ and the other annulus restricts its cosine to an interval of length $O_b(1/m)$, hence angle length $O_b(1/\sqrt m)$. We need more than packing in the last bin.

**Thin bin estimate.** For fixed $0<\eta<1$ there are at most $C\eta R+o_\eta(R)$ differences $k$ with $\|k\|_\infty\le4R$ and $||c_k|-2r|\le\eta/R$, using shortest lifts. Majorize by a smooth radial bump of width $t=\eta/R$ with fixed rescaled profile. Its zero mode contributes $O(\eta R)$. For $L=8R+1$, sorting as on page 8 gives
$$
 \sum_{|h|\le K}|D_L(h)|\le 1+C(K/L)\log(2K).
$$
Hence page 7 bounds the remaining sum absolutely by
$$
 C L^2 t \sum_{K=1,2,4,\ldots}
 \frac{(1+C(K/L)\log(2K))^2-1}{\sqrt K(1+tK)^4}
 =O_\eta(\sqrt R\log^2(2R)),
$$
splitting at $K=R$. This proves the estimate. The very last strip $|2r-s|\le\eta/R$ therefore costs $O_b(\eta)+o_{b,\eta}(1)$ after summing over $i$. Between $\eta/R$ and $1/R$ inside, packing gives $O_b((\eta R)^{-1/2})$; farther outside there is no contribution for large $R$. Send $R$ to infinity first, then $\eta,\varepsilon$ to zero. This proves Proposition 6.

\newpage

# Exact finite geometry

For the deterministic experiment the entire arrangement can be integrated using the elementary operations, square root, polar angle and $\pi$. The program **patch.py** uses enclosing balls for these quantities and checks strict decisions. Here are details justifying the algorithm.

**No degeneracies.** Choose any lifts of distinct centers. The displacement components are in $\mathbb Z[\alpha]$. There cannot be a point in $\mathbb Q(\sqrt5)^2$ at distance $1/8$ from both lifted centers. Otherwise conjugate both squared-distance equations. In both real embeddings the centers would be at most $1/4$ apart; a nonzero component of their displacement would have nonzero integer norm of magnitude at most $1/16$.

This excludes tangencies (the midpoint), intersections on a horizontal diameter endpoint, and triple intersections (the circumcenter from two independent linear equations; three distinct collinear points cannot be equidistant). All possible contacts lift to ordinary circles, since $2r<1/2$.

## Sweep a boundary

Embed the target in the least significant bit of a full word. On each circle start at its rightmost point. For another center with nearest displacement $p$ and $0<|p|<2r$, its bit there is positive iff $2rp_1>|p|^2$. The two crossing vectors from the current center are
$$
       p/2\ \pm\ (-p_2,p_1)\sqrt{r^2/|p|^2-1/4}.
$$
Order them by angle and flip the associated other bit at each event. Every intervening open arc has constant words immediately to its left and right, differing at the current bit. Approximate sorting and lift suggestions are accepted only after strict interval checks.

\newpage

# Areas and equal-risk certificates

For every nonzero full word anchor at the center of its least positive bit (lowest set bit). All components of the word lie in that disk. Thus each boundary arc can be lifted consistently in the anchor chart. Its supporting center has a unique displacement $p$ from the anchor of length less than $2r$.

For the counterclockwise arc from angle $a$ to $b$, let $(u,v)=n_b-n_a$. Its contribution to the Green area integral in this chart is
$$
            \frac{r^2(b-a)+r(p_1v-p_2u)}{2}.
$$
Add for the left word, subtract for the right, using each word's own anchor. The result follows by integrating $(x\,dy-y\,dx)/2$ and applies also to multiply connected regions. Recover the all-zero area by subtraction from one. Verify the target area and the sum of areas weighted by population against $\pi r^2$ and $(M+1)\pi r^2$ as consistency checks.

## Detecting a plateau without subtracting close values

For each observed word compare its target-one and target-zero areas. Mask out all observation bits beyond a smaller radius. If every group of words with the same masked word has one common optimal decision, the coarse and fine risks are exactly equal. Indeed that coarse decision already attains the fine optimum. All intermediate radii then have the same risk by monotonicity.

The check requires strict area signs for nontrivial votes. If a possible all-zero observation has no positive-target area, choosing zero is valid even if that observation itself has zero area. This exception does not infer exact coverage from a tiny interval around zero. An unresolved comparison otherwise stops the certificate.

\newpage

# Finite observations

The following are rounded enclosures in the sense that each printed normalized value has absolute error less than $0.000001$. The middle column is the number of observed sites, excluding the target.

\begin{center}
\begin{tabular}{rrr@{\hspace{2.6em}}rrr}
$R$ & $M$ & $Mp_R$ & $R$ & $M$ & $Mp_R$ \\ \hline
1 & 8 & 0.392699 & 11 & 528 & 0.584810 \\
2 & 24 & 1.178097 & 12 & 624 & 0.691139 \\
3 & 48 & 0.799374 & 13 & 728 & 0.626765 \\
4 & 80 & 1.183515 & 14 & 840 & 0.723191 \\
5 & 120 & 0.989457 & 15 & 960 & 0.826504 \\
6 & 168 & 1.385240 & 16 & 1088 & 0.847169 \\
7 & 224 & 1.846987 & 17 & 1224 & 0.953065 \\
8 & 288 & 1.203204 & 18 & 1368 & 1.018341 \\
9 & 360 & 1.504005 & 19 & 1520 & 1.131490 \\
10 & 440 & 0.953855 & 20 & 1680 & 1.250594
\end{tabular}
\end{center}

The certificate of page 23 verifies constant **unscaled** risk on each of the following inclusive integer intervals:
$$
       [0,2],\ [5,7],\ [8,9],\ [11,12],\ [13,15],\ [18,20].
$$
Here $p_0=\pi/64$ is the risk of predicting an empty site without data. The radius-7 certificate groups by radius 5 into 2,641 keys. The radius-20 calculation uses 280,364 intersecting disk pairs and 560,728 nonzero full words.

The large variation in $Mp_R$ spans only twenty radii. An interval of fixed length has vanishing relative length as $R$ grows, so the existence of such plateaus alone gives no asymptotic counterexample.

\newpage

# Two numerical cross-checks

**Square sweep.** The separate geometry in **sweep.py** works in a unit square, with all disk copies that can enter it. Split the horizontal axis at disk extrema, circle intersections and crossings with the top or bottom edge. Inside a strip the vertical boundary order is fixed. Integrate each circular graph using
$$
    \int\sqrt{r^2-x^2}\,dx
       =\tfrac12(x\sqrt{r^2-x^2}+r^2\arcsin(x/r)).
$$
Accumulate the bands between successive graphs by full word. At radii one through seven the absolute differences from the arc calculation were below $5\cdot10^{-17}$ in the unscaled risk. This floating point check does not itself certify signs.

**Line simulation.** The script **cell.py** generates lines in increasing positive distance with independent exponential spacings of rate $4\pi$ and independent uniform normals. Clip a square successively. Once the next line lies beyond every current vertex radius and the polygon is strictly interior, later lines cannot affect it. If still touching the square, double the box and replay the same sequence.

Bisect to a vertical median and use polygon first moments on either side. As a check, integrate the smaller area fraction by two-node Gaussian quadrature between successive vertex projections and the median; the piecewise integrand there is quadratic at most.

With seeds 2812 and 9203, respectively, the estimates of $C_*$ were $0.94335$ (20,000 cells, empirical standard error $0.00387$) and $0.95271$ (40,000 cells, $0.00278$). Mean areas were $0.38778$ and $0.39244$, versus $\pi/8$. These are illustrations, not bounds. In particular the simulation concerns the limiting random design, not $M e_M$ at the radii in the table.

\newpage

# Scope and prior work

[Björklund and Hartnick](https://arxiv.org/abs/2210.02151v1), Question 1.12, discuss number rigidity in the cut-and-project setting. [Lachièze-Rey](https://arxiv.org/abs/2409.18519v3), Section 3.3, Corollary 7, answers that rigidity question for wide-sense stationary quasicrystals; see also his [work on interpolation from cones](https://arxiv.org/abs/2512.10686v2), Section 3. The infinite exterior question is not proposed again. Even elementary near returns of this particular lattice give vanishing error using a single suitable site: two nearly coincident disks have vanishing symmetric difference.

[Koivusalo and Walton](https://doi.org/10.1017/etds.2020.10) study complexity for polytopal windows, including the issue of identifying patches with regions. [Haynes and coauthors](https://doi.org/10.1017/S0305004116000128) study frequencies of patches in cut-and-project sets. Our decision loss compares the areas of two extensions of each punctured word, with a curved window.

[Colzani, Gariboldi and Gigante](https://arxiv.org/abs/1807.06889v1) analyze variance for integer points in translated thin annuli. Here the points form a finite product of irrational rotations, and the physical index labels affect which points a selected target sees.

## What remains

We found no formulation or resolution of the precise leading-error comparison on page 2. Matching two factorial moments does not control probabilities of simultaneous empty sectors or the distribution of posterior area ratios. In particular Proposition 6 does not prove the hypothesis of Proposition 5. Conversely a failure of that Poisson hypothesis would require a further argument to disprove the error comparison itself.

The proposed problem is the scalar limit. A solution need not establish a full process limit.
