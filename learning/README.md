# What resource remains after a round?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 5 and 6.

Resolve local instruments into branches on a pure input. The entropy drop on the other side counts information learned from the first outcome. The bridge to a Bell score requires comparing this loss with a classical table of answers for all inputs.

The first 8 steps establish the objects needed to ask **what resource remains after a round?** The remaining 22 develop the argument for **how can one charge an advantage to measured information?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Specify the question law and all legal answer sets.

**M02** · Compute the smallest supported question probability.

**M03** · List the deterministic local answer tables for CHSH.

**M04** · Prove randomization cannot improve the classical value.

**M05** · Evaluate the classical score for biased CHSH questions.

**M06** · Separate an expected advantage from a thresholded single payoff.

**M07** · Identify the marginal independence required by nonsignalling.

**M08** · Form the product of the two marginal answer laws.

## How can one charge an advantage to measured information?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Sample a full table of answers independently across questions.

**M10** · Express its mean as the product-law game value.

**M11** · Bound its variance using the classical ceiling.

**M12** · Remove both single-answer terms from each payoff.

**M13** · Verify that conditioning on either answer kills the interaction mean.

**M14** · Check orthogonality for interactions sharing one variable.

**M15** · Decompose the table variance into first and second order terms.

**M16** · Use the smallest question probability to compare the two weights.

**M17** · Derive the relative entropy bound using an exponential tilt.

**M18** · Control the tilted moment with the centered payoff variance.

**M19** · Choose the tilt that absorbs half the classical slack.

**M20** · Dilate Alice’s answer map with a local environment.

**M21** · Compute the pure-state entropy drop after her measurement.

**M22** · Apply the Holevo bound for each of Bob’s settings.

**M23** · Verify the conversion from nats to bits.

**M24** · Show that Bob’s local instrument cannot restore spent entanglement on average.

**M25** · Use an optimal pure ensemble for a mixed input.

**M26** · Test the failure of directly charging a shared classical bit.

**M27** · Track private questions and output records in the retained state.

**M28** · Telescope the one-round bound across intervening communication.

**M29** · Build a sparse schedule of entangled CHSH rounds.

**M30** · Determine which steps break if the next questions are predictable.

**Application.** Quantify concurrence lost when a biased instrument obtains a binary outcome. Sum the resulting potential differences over histories. [Check the argument](../science/sequential-budget.md).

[Return to the result](../README.md)

## Sequential use of dephased Bell pairs

Read N. Brunner et al., [*Bell nonlocality*](https://arxiv.org/pdf/1303.2849), v3, §§II.C.1 and III.A.1–3. Quantify concurrence lost when a biased instrument obtains a binary outcome. Sum the resulting potential differences over histories. Then follow the [joint argument](../science/sequential-budget.md).
