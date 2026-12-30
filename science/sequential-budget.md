# How much CHSH excess can a recycled dephased pair supply?

Use the equal-population state supported on the matching labels 00 and 11, with diagonal entries $`1/2`$ and off-diagonal entries $`v/2`$, where $`0\le v\le1`$. Give both laboratories fresh independent uniform questions each round and let $`S_t`$ be the unconditional CHSH correlator in the convention with classical ceiling 2. Write

```math
f(v)=2\sqrt{1+v^2}-2.
```

**One pair.** The largest sum of the positive parts of $`S_t-2`$ over any number of rounds is exactly $`f(v)`$. Arbitrary bias, classical records and coherent local memory are allowed. Even sharing the entire classical history between rounds gives no increase. A single optimal test attains the bound. At visibility one half this is $`\sqrt5-2`$.

**Many pairs.** The bound $`nf(v)`$ holds for any invertible binary linear re-encoding of n pairs followed by sequential use of the resulting logical pairs, with arbitrary recycling within each stage. We give the precise restriction below. The unrestricted collective sequential problem for more than n rounds remains open here.

## A two-dimensional charge after any history

Refine all local environments and histories for the converse. Local workspace can start pure, and Kraus branches can be retained or refined. Conditional on the full earlier history each lab's map from its initial qubit is a single linear map to its current memory. Its image has dimension at most two. Identify these images with qubit spaces, padding if needed, and call the two maps A and B. The normalized residual state is the original pair locally filtered by A and B. This description does not give the labs access to one another's private histories.

Let p denote the corresponding filter probability, with externally sampled coins conditioned on separately. For a nonzero branch define

```math
w=\frac{|\det A|\,|\det B|}{p}.
```

Initially w is one. Always $`0\le w\le1`$. Indeed the source is a mixture of the two signed Bell states. For either pure Bell state the unnormalized output coefficient matrix is $`A\, \mathrm{diag}(1,\pm1) B^T/\sqrt2`$. Its squared Frobenius norm is at least twice the absolute determinant.

The normalized branch has concurrence $`v w`$. To see this, define pure concurrence as twice the absolute determinant of the coefficient matrix and extend by the convex roof. The source concurrence is v since every ensemble is supported on the two matching labels and summing the absolute cross terms lower-bounds the absolute sum. An equal mixture of the two pure states with swapped nonnegative amplitudes and product $`v/2`$ attains v. Invertible filters biject the subnormalized pure decompositions and scale their total determinant cost by the product of the two absolute determinants. Singular filters give a separable output.

The [Verstraete–Wolf bound](https://arxiv.org/abs/quant-ph/0112012) on the two-qubit CHSH value therefore bounds the projective excess by $`f(v w)\le w f(v)`$ by convexity. This is where the source's visibility limits the value of every filtered branch.

## Charge the current score and the remaining state together

For a binary setting on a qubit write its observable as $`bI+s\,u\cdot\sigma`$ with u a unit vector and $`0\le s\le1-|b|`$. Its answer law is a mixture of the indicated sharp observable with weight s and constant answers with the remaining weight. Expand the four settings independently for the purpose of bounding the score. If any setting gives a constant answer, one side's two observables are compatible and the CHSH score is at most two. Hence the excess on this history is bounded by

```math
w f(v)\,a b',\qquad
a=s_{A0}s_{A1},\qquad b'=s_{B0}s_{B1}.
```

This decomposition is used only for the score. It would be invalid to replace the physical postmeasurement maps by the same mixture.

For one setting with effects $`E_+,E_-`$ the sum of the absolute determinants of its refined Kraus maps on the current support is at most

```math
R=\sqrt{\det E_+}+\sqrt{\det E_-}
=\frac{\sqrt{(1+b)^2-s^2}+\sqrt{(1-b)^2-s^2}}{2}
\le \sqrt{1-s^2}.
```

The first inequality follows from superadditivity of the square root of the determinant on positive two-by-two matrices. Conjugate a summand to the identity and use the arithmetic–geometric mean on the other eigenvalues, then take limits. The last bound uses concavity in $`1\pm b`$. See [Cheng et al.](https://arxiv.org/abs/2109.03472) for the bias, strength and reversibility framework.

For Alice the mean of R over the two settings is at most $`\sqrt{1-a}`$ by concavity and the mean-square inequality, and similarly for Bob. In the mean next charge the branch probabilities cancel the denominator of w. Determinants multiply on the two-dimensional supports. Independence of the questions thus gives

```math
\mathbb E[w_{\mathrm{next}}\mid \mathrm{history}]
\le w\sqrt{(1-a)(1-b')}
\le w(1-a b').
```

The last inequality uses the arithmetic mean and $`a+b'\ge2ab'`$. Extra local steps between rounds cannot increase the mean charge, by the same determinant inequality with total effect I. Combining the two estimates, averaging over histories and applying convexity of the positive part yields

```math
(S_t-2)_+\le f(v)\left(\mathbb E w_t-\mathbb E w_{t+1}\right).
```

Telescoping proves the one-pair result, including unlimited rounds by monotone convergence. The proof prices the possible second score for every biased first instrument at once, without requiring either laboratory to know the other transcript.

## Collective binary changes of basis

Write the independent random phase bits as Z, so that each input is a signed Bell pair conditioned on its bit and $`\Pr(Z_i=1)=(1-v)/2`$. Applying the same invertible binary change of computational labels in the two laboratories changes the phase bits to $`Y=MZ`$ over the binary field for an invertible M, by the inverse transpose action. Conditioned on Y the output remains a product of signed Bell pairs.

In this model one logical pair at a time is available. Allow arbitrary rounds, local memories and operations on the active pair, then discard its quantum memories before opening the next pair. Classical histories may persist. Take fixed stage lengths or switches determined before the next questions. Give a genie the past phase bits and allow them to be revealed between stages. Given those bits the past records contain no further information on the unopened pairs. The current phase bias has magnitude

```math
v_j=\left|\mathbb E[(-1)^{Y_j}\mid Y_1,\ldots,Y_{j-1}]\right|.
```

A negative bias can be reversed locally. The one-pair bound now charges at most $`\mathbb E f(v_j)`$ per stage. This holds also for a random stage duration by telescoping up to the switch, and conditioning can only increase the average positive part.

Let $`D(x)=1-h_2((1-x)/2)`$ with binary entropy in bits. Invertibility and the entropy chain rule give $`\sum_j\mathbb E D(v_j)=nD(v)`$. As a function of D, f is concave. In the open interval its derivative is

```math
\frac{2(\ln 2)x}{\sqrt{1+x^2}\,\mathrm{arctanh}(x)} ,
```

which decreases because $`\mathrm{arctanh}(x)/x`$ increases. Jensen's inequality gives the claimed bound, attained by the original basis and one test per pair.

For two pairs and three rounds this covers any common permutation of the four computational labels followed by the stated separate stages, since every such permutation is affine over the binary field. Translations contribute only a sign to the pure vector at fixed phase bits. At $`v=1/2`$, exposing the parity phase first gives the genie upper bound $`f(1/4)+(5/8)f(4/5)\approx0.41233`$, below $`2f(1/2)\approx0.47214`$. A first single phase bit gives the latter bound.

## Where the argument stops

[Collective CHSH Limit](https://github.com/GoGoKo699/Collective-CHSH-Limit) gives the single-score ceiling for all tensor powers. With no communication, any one round folds into a local measurement on the original registers because prior questions are independent of the current ones. This handles at most n rounds. The general formation budget gives linear growth for arbitrary duration. The sharper determinant charge here relies on local support dimension two. A collective instrument that retains quantum memory across logical pairs has neither this support bound nor the stated phase-bit chain. Even two pairs over three rounds with such instruments remain undecided by these results.

[Companion analysis in Collective-CHSH-Limit](https://github.com/GoGoKo699/Collective-CHSH-Limit/blob/main/science/sequential-budget.md). Compare the single-round collective bound with the budget for one repeatedly measured pair. Identify where a multi-pair potential would be needed.

[Reproduce the finite checks](../verification/check_sequential_budget.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
