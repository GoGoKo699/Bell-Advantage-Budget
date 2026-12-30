# A linear budget for repeated Bell games

## Setting and bound

Fix finite question and answer sets. On each round the question pair $`(x,y)`$ has a specified joint law q, independent of all earlier systems and records. Questions within a pair may be correlated. Write p for the smallest positive atom of q. The payoff $`g_{xy}(a,b)`$ lies in [0,1]. The classical value $`\omega`$ is the maximum expected payoff over deterministic local answer tables. Shared randomization leaves this value unchanged.

The parties begin with a finite-dimensional bipartite state, local workspace and optional shared randomness. They use arbitrary local instruments to give classical answers, with no communication from the distribution of the current questions through commitment of both answers. Between rounds they may use local operations and classical communication (LOCC). No fresh entanglement enters. The state includes locally retained systems. For a record available to both parties, entanglement can equivalently be averaged over its branches.

Let $`E_F`$ be entanglement of formation in bits, the infimum over pure ensembles of the mean entropy of one reduced state. Let $`E_0,E_T`$ be its initial and final values. If $`s_t`$ is the expected payoff in round t, then

```math
\sum_{t=1}^T (s_t-\omega)_+
\le \frac{2\ln 2}{p}(E_0-E_T).
```

In particular a fixed stock of entanglement cannot support an unbounded sum of expected excess scores, even when the excess per round tends to zero. The positive part acts on **expectations**. Thresholding observed payoffs would count classical fluctuations and violate this conclusion.

## Step 1. Price a small advantage in information

Consider any nonsignalling answer law $`P_{xy}`$ with marginals $`r_x,s_y`$. In this section s with a question subscript denotes Bob’s answer law. Define the product law $`Q_{xy}=r_x\otimes s_y`$. Write P and Q for the laws including the same question distribution q. The relative entropy below uses natural logs, so

```math
D(P\Vert Q)=\sum_{x,y}q_{xy} I_{P_{xy}}(A:B)
```

is measured in nats. A direct total variation bound would only give a square root. The classical score constraint removes that loss.

Independently sample one variable $`A_x`$ from each $`r_x`$ and one $`B_y`$ from each $`s_y`$. This is a random pair of complete classical answer tables. Their expected game score conditional on the tables is

```math
W=\sum_{x,y}q_{xy}g_{xy}(A_x,B_y),\qquad
0\le W\le \omega.
```

Put $`\delta=\omega-\mathbb E W\ge0`$. Then $`\mathrm{Var}(W)\le\mathbb E(\omega-W)^2\le\delta`$. Remove the single-answer parts of each payoff by setting

```math
h_{xy}(a,b)=g_{xy}(a,b)-\mathbb E_{s_y}g_{xy}(a,B_y)
-\mathbb E_{r_x}g_{xy}(A_x,b)+\mathbb E_{Q_{xy}}g_{xy}.
```

Its absolute value is at most two. Under the random tables, its conditional expectation given either of its arguments vanishes. Distinct interactions are orthogonal even if one argument is shared, by conditioning on that argument. Each is also orthogonal to any single-variable function. Expanding W into its constant, single-variable and interaction terms therefore yields

```math
p\,\mathbb E_Q h^2
\le\sum_{x,y} q_{xy}^2 \mathbb E_{Q_{xy}} h_{xy}^2
\le \mathrm{Var}(W)\le\delta .
```

The original law P has exactly the marginals used in the centering. Hence $`\mathbb E_P g-\omega=\mathbb E_P h-\delta`$.

For $`\lambda=p/2`$, nonnegativity of relative entropy to the law proportional to $`e^{\lambda h}Q`$ gives

```math
\lambda \mathbb E_P h
\le D(P\Vert Q)+\ln \mathbb E_Q e^{\lambda h}
\le D(P\Vert Q)+\lambda^2\mathbb E_Q h^2 .
```

The second inequality uses mean zero and $`e^u\le1+u+u^2`$ for $`|u|\le1`$, as follows by the exponential series. Every positive P outcome has positive Q probability. Combining the bounds gives

```math
\mathbb E_P g-\omega\le \frac{2}{p}D(P\Vert Q)-\frac{\delta}{2}.
```

A table variate with a high mean has little room for interactions. This is the step that permits arbitrarily weak advantages.

## Step 2. Price information in entanglement

First use a pure input. Fix x and model Alice’s answer instrument by retaining a local environment so the conditioned state after answer a is pure. The reduced states $`\rho_B^{a,x}`$ on Bob’s side average to his initial reduced state $`\rho_B`$. The drop of mean pure-state entanglement at this step is

```math
\chi_x=S(\rho_B)-\sum_a r_x(a) S(\rho_B^{a,x})
```

in bits. Since neither player can signal to the other, Alice’s operation may be ordered first. Bob’s y-instrument produces a classical answer from this ensemble. By the Holevo bound, for every supported pair,

```math
 I_{P_{xy}}(A:B)\le(\ln 2)\chi_x.
```

Here A and B in the mutual information are classical answers. Bob’s subsequent local operation cannot increase mean pure-state entanglement, by concavity of the entropy of Alice’s reduced state. Discarding the retained environments can only decrease entanglement of formation. To see the latter LOCC property directly, refine local channels into pure Kraus branches, use entropy concavity at each step and take the infimum over input decompositions. Forgetting a branch label uses convexity.

Averaging over questions bounds the relative entropy in Step 1 by $`\ln 2`$ times the entanglement lost. The final average of conditional entanglements upper-bounds the entanglement of the actual output with any private questions and records retained, by convexity and local flags.

For a mixed input apply the pure argument **separately** to every component of an optimal ensemble, with the actual instruments. Neither player needs to know the component. The game score is linear in this decomposition. Convexity bounds the actual output entanglement by its average over the components, and a limiting ensemble suffices if needed. This step prevents free classical correlations from being priced as entanglement. For example, copying a shared random bit into both answers creates mutual information at zero entanglement cost.

The one-round upper bound is nonnegative by LOCC monotonicity, so it also bounds the positive part of the expected advantage. Fresh questions allow reapplication to the entire state before every round. Inter-round LOCC only reduces the remaining budget. Telescoping proves the theorem.

## Consequences and boundaries

For uniform CHSH questions, p is 1/4. One Bell pair gives success $`(2+\sqrt2)/4`$ against the classical 3/4. A shared random schedule spending a fresh pair with probability r and playing classically otherwise yields gain $`r(\sqrt2-1)/4`$ at mean cost r ebits. Equivalently, keep an initially flagged mixture of the two strategies. More generally, for any fixed game admitting a finite-dimensional quantum improvement, mixing it with classical play shows the linear **order** of the resource law cannot be improved. The numerical coefficient here need not be sharp.

The result is about scores under the specified question law. Making questions predictable from past rounds can invalidate the classical benchmark. Growing question sets with p tending to zero are not covered by a uniform constant. No finite-data confidence statement follows just from an expectation bound.

## Related results

- [Bennett et al.](https://arxiv.org/abs/quant-ph/9604024) give the entanglement-of-formation framework. The information step uses the [Holevo bound](https://www.mathnet.ru/php/archive.phtml?jrnid=ppi&option_lang=eng&paperid=903&wshow=paper) in its usual entropy form.
- [Arnon-Friedman and Yuen](https://arxiv.org/abs/1712.09368) certify extensive entanglement with parallel threshold games. The argument here treats a causal sequence, permits conversations between rounds and credits residual entanglement.
- [Cheng et al.](https://arxiv.org/abs/2109.03472) and [Steffinlongo and Tavakoli](https://arxiv.org/abs/2202.05007) analyze recycling under sequential Bell measurements. [Sequential Bell Limits](https://github.com/GoGoKo699/Sequential-Bell-Limits) and [Sequential Bell Memory](https://github.com/GoGoKo699/Sequential-Bell-Memory) compare successive Bobs with a single Alice record. The fresh two-sided game here requires new answers from both players.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check.py)
