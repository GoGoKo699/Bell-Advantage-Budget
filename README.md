# How much Bell advantage can one source supply?

Two laboratories can keep their quantum devices, play another round and even discuss past results before the next questions arrive. Can they stretch a small entangled state into unlimited cumulative advantage by making each violation tiny?

**No.** For every fixed finite two-player Bell game, the total expected gain over the best classical score is at most a game-dependent constant times the entanglement of formation consumed. Both players receive fresh questions each round. The bound also credits the entanglement left in their laboratories.

The key is to compare the players with a random table of classical answers. Near the classical optimum, the part of this table’s score that depends jointly on both answers has little variance. That lets the bound remain linear even for vanishingly small violations.

## Explore the result

[Model, proof and references](science/result.md) · [Learning route](learning/README.md) · [Verification script](verification/check.py)

Run `python3 verification/check.py` with Python 3.10 or later to enumerate a biased CHSH game and test weak violations.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
