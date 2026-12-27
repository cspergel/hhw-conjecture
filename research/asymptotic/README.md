# Adaptive group testing research drafts

**Unreviewed working notes and computational checks.** This directory is separate from the released paper. These drafts use AI assistance. They do not establish optimality for every n < 3d or settle the asymptotic cutoff.

Start with [One pending fork](ONE_PENDING_FORK.md). It permits arbitrarily many pending singleton helpers alongside one unfinished fork. Overlapping unfinished forks remain open in general.

[Overlap family](OVERLAP_FAMILY.md) studies six selected sources of an induced K(2,3) under isolation conditions. Helpers may overlap in arbitrary order when each ends with a singleton. The global argument still assumes a subquadratic exceptional count. [Completed forks](RETIRE_FORKS.md) allows surviving pairs under an additional limit of three pending helpers.

## Reading the argument

1. [Split gap](SPLIT_GAP.md), [Dense blocks](DENSE_BLOCKS.md) and [Closing pairs](CLOSING_PAIRS.md) describe the probability and graph estimates.
2. [Six sources](SIX_SOURCES.md), [Live padding](LIVE_PADDING.md) and [Helper charges](HELPER_CHARGES.md) explain the local payments and how simultaneous misses are shared.
3. [Side residuals](SIDE_RESIDUALS.md), [Multiple extras](MULTI_FOUR.md) and [Shared zero](SHARED_ZERO.md) give the reductions, price bands and sharper constants used by the latest calculation.

Earlier drafts record intermediate approaches, including abandoned stronger claims and diagnostic examples. Historical search counts can differ from the current implementation. References to local notes outside this directory may be unavailable. For the released result see the [project README](../../README.md).

## Reproduce

From this directory with Python 3.10 or newer, run

```sh
python -B -m unittest test_overlap_family test_two_overlaps test_shared_zero test_retire_forks test_one_fork
python -B -m unittest discover
```

The first command runs the current overlap checks. Full discovery includes older experiments and can take several minutes. Passing tests check local computations and examples. They do not certify the general proof.