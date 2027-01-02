# Adaptive group testing research drafts

**Unreviewed working notes and computational checks.** This directory is separate from the released paper. These drafts use AI assistance. They do not establish optimality for every n < 3d or settle the asymptotic cutoff.

Start with [Restarting comparisons after mixed tests](RESTARTS.md). Run python -B -m unittest test_restarts test_mixed_spine test_branches test_packet_cuts. The draft covers some repeated restarts and identifies a five-label obstruction for a restricted class of comparisons.

[Mixed extensions followed by arbitrary ordinary contacts](MIXED_SPINE.md). Run python -B -m unittest test_mixed_spine test_overlap_return test_branches test_path_chains. A short sequence at a path endpoint can pay for later arbitrary ordinary contacts through the first mixed miss. Repeated restarts remain open.

[Overlapping triples and quartets at a path endpoint](OVERLAP_RETURN.md). Run python -B -m unittest test_overlap_return test_path_surgery test_branches test_path_chains. A finite table covers repeated extensions of the newest clause and a separate block covers immediate returns. Arbitrary contacts remain open.

[Removing interior branches and an endpoint obstruction](PATH_SURGERY.md). Run python -B -m unittest test_path_surgery test_branches test_path_chains. For a single path vertex with one to three fresh labels we classify one-test comparisons in a restricted family. The remaining endpoint obstruction persists on disjoint products in the stated range.

[Repeated path entries and branching queries](BRANCHES.md). Run python -B -m unittest test_branches test_path_chains. This covers ordinary probes and interior path contacts with a fresh label. A separate one-time charge covers repeated tip extensions on each activated arm.

[Chains of positive pairs](PATH_CHAINS.md). Run python -B -m unittest test_path_chains. Isolated chains now have a one-time entry bound for repeated endpoint tests with one fresh item. Branches and repeated re-entry remain open.

[Two packet prices and a cut through unrelated tests](PACKET_CUTS.md). Run python -B -m unittest test_packet_cuts test_recursive_cost test_fractional_pruning test_support_packing test_one_queue. An explicit reserve covers later collisions. Paying for repeated formation and mixed openings remains open.

[Recursive cost](RECURSIVE_COST.md). Run python -B -m unittest test_recursive_cost test_fractional_pruning test_support_packing test_one_queue. This separate comparison uses a test factor above two and absorbs repeated immediate singleton returns. General packet interactions and mixed openings remain open.

[Fractional pruning](FRACTIONAL_PRUNING.md). Run python -B -m unittest test_fractional_pruning test_support_packing test_one_queue. Weighted continuation costs allow some full-height exceptions. The global bound remains open.

[Using earlier positive clauses](SUPPORT_PACKING.md). Run python -B -m unittest test_support_packing test_one_queue. This gives sufficient local conditions for removing charges, a pruning rule and a barrier to repricing J1. The global bound is open.

[One queue for delayed contacts](ONE_QUEUE.md). Run python -B -m unittest test_one_queue. The high counter disappears and only narrow contacts on M and J1 can request units. Controlling their cumulative excess remains open.

[Delayed contacts after mixed openings](DELAYED_CONTACTS.md). Run python -B -m unittest test_delayed_contacts. This removes the timing condition for the new policy. Narrow charges and the global interval bound remain open.

[Mixed openings with an overlapping follow-up](PRIVATE_SERVICE.md). Run python -B -m unittest test_private_service. The three-test rule requires a specific continuation. The asymptotic cutoff remains open.

[Keeping five labels together](FIVE_LABELS.md). Run python -B -m unittest test_five_labels. Unreviewed research. The asymptotic cutoff remains open.

[An entropy correction for interval overload](INTERVAL_ENTROPY.md). Run python -B -m unittest test_interval_entropy. Unreviewed research. The asymptotic cutoff remains open.

[An interval condition for savings](INTERVAL_QUEUES.md). Run python -B -m unittest test_interval_queues. Unreviewed research. The asymptotic cutoff remains open.

[Mixed pairs without a capacity limit](UNBOUNDED_PAIRS.md). Run python -B -m unittest test_unbounded_pairs. Unreviewed research. The asymptotic cutoff remains open.

[Rational weights for mixed pairs](RATIONAL_PAIRS.md). Run python -B -m unittest test_rational_pairs. Unreviewed research. The asymptotic cutoff remains open.

[A finite weight for the exact count](FINITE_KERNEL.md). Run python -B -m unittest test_finite_kernel. Unreviewed research. The asymptotic cutoff remains open.

[Deferring positive triples](TRIPLE_SLOTS.md). Run python -B -m unittest test_triple_slots. Unreviewed research. The asymptotic cutoff remains open.

[A Gaussian weight on free slots](GAUSSIAN_SLOTS.md). Run python -B -m unittest test_gaussian_slots. Unreviewed research. The asymptotic cutoff remains open.

[Distinct labels in small probes of an arbitrary tree](SHORT_SUPPORT.md). Run python -B -m unittest test_short_support. Unreviewed research. The asymptotic cutoff remains open.

[Counting overlapping positive tests after interleaved misses](OVERLAP_BUDGET.md). Run python -B -m unittest test_miss_budget_overlap. Unreviewed research. The asymptotic cutoff remains open.

[Projecting a product with a budget of negative answers](MISS_BUDGET.md). Run python -B -m unittest test_miss_budget. Unreviewed research. The asymptotic cutoff remains open.

[Three hits with two ordered witnesses](THREE_HITS.md). Run python -B -m unittest test_three_hits test_three_levels. Unreviewed research. The asymptotic cutoff remains open.

[Three reserve levels for mixed returns](THREE_LEVELS.md). Run python -B -m unittest test_three_levels. Unreviewed research. The asymptotic cutoff remains open.

[A worst-case lower bound from adaptive pair resolutions](PAIR_TILT.md). Run python -B -m unittest test_pair_tilt. Unreviewed research. The asymptotic cutoff remains open.

[Expected cost on a known weight layer](LAYER_AVERAGE.md) and [Counting repeated appearances](REPEAT_COUNT.md). Run python -B -m unittest test_layer_average test_repeat_count. These are unreviewed average-case drafts. The worst-case asymptotic conjecture remains open.

[Branching on disjoint triples](BRANCH_TRIPLES.md) and [Disjoint pools forced by a long positive history](POOL_PACKING.md). Run python -B -m unittest test_branch_packing. The asymptotic conjecture remains open.

[Mixed fresh and previously tested items](INTERLEAVED_GAIN.md), [Overlapping rows](OVERLAP_GAIN.md) and [Tilting the restricted opening](TILTED_OPENING.md). Run python -B -m unittest test_interleaved_gain. The asymptotic conjecture remains open.

[Constant error in the triple-miss bound](MATCHING_GAIN.md) and [Entropy surplus for disjoint positive blocks](BLOCK_GAIN.md). Run python -B -m unittest test_block_gain. The asymptotic conjecture remains open.

[Forcing triple misses](TRIPLE_MISSES.md). Run python -B -m unittest test_triple_misses. The asymptotic conjecture remains open.

[Forcing bounded pooled misses](CAPPED_MISSES.md). Run python -B -m unittest test_capped_misses. The asymptotic conjecture remains open.

[A record obstruction with interleaved tests](INTERLEAVED_RECORD.md). Run python -B -m unittest test_interleaved_record. The asymptotic conjecture remains open.

[Counting unresolved pooled hits](POOLED_LEDGER.md). Run python -B -m unittest test_pooled_ledger. The asymptotic conjecture remains open.

[Negative tests that force several defectives](NETWORK_PRICES.md). Run python -B -m unittest test_network_prices. The asymptotic conjecture remains open.

[Posterior stability and repeated pairs](POSTERIOR_PAIRS.md). Run python -B -m unittest test_posterior_pairs. The asymptotic conjecture remains open.

[Width five after a forced prefix](EARLY_PRICES.md). Run python -B -m unittest test_early_prices. The asymptotic conjecture remains open.

[Cumulative prices for misses](MISS_PRICES.md). Run python -B -m unittest test_miss_prices. The asymptotic conjecture remains open.

[Paying for repeated hits](RECHARGE.md). Run python -B -m unittest test_recharge. The asymptotic conjecture remains open.

[Projecting a pair to spend one reserve label](PROJECTED_RESERVE.md) and [Hidden orientations](HIDDEN_INSPECTION.md). Run python -B -m unittest test_projected_reserve test_hidden_inspection. The asymptotic conjecture remains open.

[Inspection in overlapping tests](RESERVE_INSPECTION.md) and [Counting exceptional indices](OPENING_ADVICE.md). Run python -B -m unittest test_reserve_inspection test_opening_advice test_fresh_pools. The large-batch factor in Fresh pools has been corrected. The asymptotic conjecture remains open.

[Fresh pools of any bounded width](FRESH_POOLS.md) and [Pairs with different histories](TRIMMED_PAIRS.md). Run python -B -m unittest test_fresh_pools test_trimmed_pairs test_reserved_replay. The reserve stop now covers exterior widths through nine. The asymptotic conjecture remains open.

[Charging balanced pair tests](PAIR_SEPARATION.md). Run python -B -m unittest test_pair_separation. The asymptotic conjecture remains open.

[Keeping extra defectives for a late continuation](RESERVED_REPLAY.md). Run python -B -m unittest test_reserved_replay test_layer_replay. The asymptotic conjecture remains open.

[Counting late misses by replaying the tree](LAYER_REPLAY.md). Run python -B -m unittest test_layer_replay. The asymptotic conjecture remains open.

[Ordinary timing at every wide miss](ORDINARY_TIMING.md). Run python -B -m unittest test_ordinary_timing for the finite certificate. The asymptotic conjecture remains open.

[Counting at a wide miss](WIDE_COST.md). Run python -B -m unittest test_wide_cost. The asymptotic conjecture remains open.

[Timing of wide negative tests](WIDE_TIMING.md). Run python -B -m unittest test_wide_timing. The asymptotic conjecture remains open.

[Paying for pooled misses](PAID_MISSES.md) and [Shared replacements](SHARED_SWAPS.md). Run python -B -m unittest test_paid_misses test_shared_swaps. The asymptotic conjecture remains open.

[The last negative test and simultaneous exchanges](LAST_SWAP.md). Run python -B -m unittest test_last_swap. The asymptotic conjecture remains open.

[Two defective endpoints](DOUBLE_RETURNS.md) and [Releasing pending triples](PENDING_OPENINGS.md). Run python -B -m unittest test_double_returns test_pending_openings. The asymptotic conjecture remains open.

[Returns that reduce to two items](NARROW_RETURNS.md). Run python -B -m unittest test_narrow_returns. The asymptotic conjecture remains open.

[Ordered returns](STAR_RETURNS.md) and [Interleaved triples](INTERLEAVED_TRIPLES.md). Run python -B -m unittest test_star_returns test_interleaved_triples. The asymptotic conjecture remains open.

[Defective witnesses for mixed returns](RETURN_WITNESS.md). Run python -B -m unittest test_return_witness. The asymptotic conjecture remains open.

[Local cuts and actual mixed returns](LOCAL_CUTS.md). Run python -B -m unittest test_local_cuts test_pendant test_forest_clocks. The asymptotic conjecture remains open.

[Unrestricted link trees](FOREST_CLOCKS.md), [Fixed-weight counting](LAYER_TRANSFER.md) and [Dense linked blocks](DENSE_LINK_LAYERS.md). Run python -B -m unittest test_forest_clocks. The asymptotic conjecture remains open.

[Deferring link charges](LINK_CLOCKS.md) and [Prescribed crossings](FIVE_CHOICES.md). Run python -B -m unittest test_link_clocks. The asymptotic conjecture remains open.

[Crossings between disjoint triples](CROSS_CLOCKS.md). Run python -B -m unittest test_cross_clocks. The asymptotic conjecture remains open.

[Counting both partners](SLOT_MASS.md) and [Contact examples](CONTACT_EXAMPLES.md). Run python -B -m unittest test_slot_mass. The asymptotic conjecture remains open.

[Distinct mixed hits](CONTACT_MATCH.md), [Short tests](SHORT_CLOCKS.md) and [Contact prices](CONTACT_PRICES.md). Run python -B -m unittest test_contact_match. The asymptotic conjecture remains open.

[Isolated triples](ISOLATED_STARS.md), [First contact](FIRST_CONTACT.md) and [Virtual rows](VIRTUAL_ROWS.md). Run python -B -m unittest test_stars_reserve. The asymptotic conjecture remains open.

[Linear disjoint triples](LINEAR_TRIPLES.md), [Mixed histories](MIXED_FOREST.md) and [Fifth query](FIFTH.md). Run python -B -m unittest test_path_cost test_fifth. The asymptotic conjecture remains open.

[A forest through the fourth hit](NEXT_FOREST.md) and [Reversing the two links](REVERSE_LINK.md). Run python -B -m unittest test_next_forest. The asymptotic conjecture remains open.

[Early rise and the forced four](EARLY_FOUR.md) and [Equal costs under prior constraints](SHADOW_EQUALITY.md). Run python -B -m unittest test_shadow_equality. The asymptotic conjecture remains open.

[Moving a crossing back one column](SHIFT_LINK.md). Run python -B -m unittest test_shift_link. The asymptotic conjecture remains open.

[Restricted upper shadows and overlapping pools](RESTRICTED_SHADOW.md) and [Ordered codes at a capacity edge](DYADIC_EDGE.md). Run python -B -m unittest test_restricted_shadow. The asymptotic conjecture remains open.

[Inverse capacities at a rise](CAPACITY_EDGE.md) and the [1981 source check](HHW_SOURCE_NOTE.md). Run python -B -m unittest test_capacity_edge. The asymptotic conjecture remains open.

[Projections and fresh triples](NEXT_ROWS.md) and [Sharp product threshold](SHARP_PRODUCTS.md). Run python -B -m unittest test_sharp_products. The asymptotic conjecture remains open.

[Two positive triples](TWO_TRIPLES.md), [Second query](SECOND_QUERY.md) and [Product gaps](PRODUCT_GAP.md). Run python -B -m unittest test_two_triples. The asymptotic conjecture remains open.

[Which shape is needed after a crossing pair?](CROSS_MIN.md), [Numerical model with legal triple prefixes](TRIPLE_PREFIX_MODEL.md) and [Independent four-way choices](FOUR_PRODUCTS.md). Exact excess four remains open. Run python -B -m unittest test_cross_min.

[A minimum over constrained instances](WEIGHTED_MIN.md) and [Pool growth](POOL_GROWTH.md). The latter explains why unrestricted excess within one test follows by ignoring a pool, limiting the earlier rate argument. It gives bounded-size alternatives and a two-good extension for exact lists. Run python -B -m unittest test_weighted.

[Removing the extra test at excess three](LINK_SPLICE.md), [Restarting from exact excess three](RESTART.md) and [Rate bounds](RATE_BOUNDS.md). Under cutoff failure both exact excess three and excess four within one test are forced. Run python -B -m unittest test_restart test_descent.

[Exact excess three or excess four within one test](DESCENT.md). A five-case descent handles the earlier five-pool opening and extends the linked forest argument. Run python -B -m unittest test_descent.

[Forcing excess three within one test](AFFINE.md), [Moving tight lists](LIST_TRANSFER.md) and [A depth profile for independent choices](DEPTH_PROFILE.md). A conditional obstruction without the long equality run, constructive transfer rules and a tail-count inequality. Run python -B -m unittest test_affine.

[A forced comparison at records](RECORDS.md) and [Bounding the total excess](EXCESS_BOUND.md). One comparison follows from cutoff failure. The other resists scalar bounds. Run python -B -m unittest test_records.

[Two base defectives and excess at least three](TWO_BASE.md). A classification above excess two and an excess bound at every fixed base weight. Run python -B -m unittest test_two_base.

[Legal OR splits at the end of the induction](OR_FRONTIER.md). An exact classification for one base defective, a projection rule and a limit on prefix searches. Run python -B -m unittest test_or_frontier.

[Two cost comparisons force arbitrary excess](TWO_COMPARISONS.md). An alternative induction under an initial saving and two comparisons, with an obstruction to leaf counting. Run python -B -m unittest test_two_comparisons.

[An induction for arbitrary excess](EXCESS_INDUCTION.md). A conditional theorem for every target, requiring a growing window of ordinary heights. Run python -B -m unittest test_excess_induction.

[Forcing four units of excess near an isolated mark](FOUR_EXCESS.md). A conditional growth result for three pool configurations and exact small comparisons. Run python -B -m unittest test_four_excess.

[What a two-item miss forces at an isolated mark](CROSS_OR_MISS.md). A common next query forces one of three tight pool configurations at one of two cells. Run python -B -m unittest test_cross_or_miss.

[Vertical runs force forests of positive tests](VERTICAL_FORESTS.md). A structural restriction and a scalar table with isolated marks. Run python -B -m unittest test_vertical_forests. The carry proof below has been corrected.

[Carrying three-way choices across the saving grid](TERNARY_RUNS.md). A constraint on every deepest path of one optimal exterior tree. Run python -B -m unittest test_ternary_runs.

[From the cutoff to the density of forced large openings](SAVING_GRID.md). An equivalent grid question, a ternary condition and a scalar barrier. Run lean SavingGrid.lean and python -B -m unittest test_saving_grid.

[Linking two positive triples on the charging path](LINKED_PATH.md). Simultaneous path costs, fixed-total counts and recovery of earlier returns. Run python -B -m unittest test_linked_path test_mixed_window.

[Disjoint positive returns forced by any saving](DISJOINT_RETURNS.md). Two path conditions on arbitrary adaptive trees. Run python -B -m unittest test_disjoint_returns.

[Overlapping cross tests via paths and cycles](CROSS_FORESTS.md). Sharp coefficient comparisons for pseudoforests and an excess-cycle extension. Run python -B -m unittest test_cross_forests.

[Counting double defectives defeats some mixed openings](CROSS_COUNT.md). A matching extremum and explicit linear losses. Run python -B -m unittest test_cross_count.

[Mixed queries with the full exterior minimax height](MIXED_RANK.md). A single-path adversary and a sharp cancellation example. Run python -B -m unittest test_mixed_rank.

[Exact-count margins for mixed OR queries](SWAP_MARGIN.md). Fixed-total exchange and a change-of-law bound. Run python -B -m unittest test_swap_margin.

[Singleton returns to a pad after two or three hits](PAD_RETURN.md). Delayed entropy savings and adaptive cuts. Run lean PadReturn.lean and python -B -m unittest test_pad_return.

[A fourth test can pay for three distinct contacts](FOURTH_PAIR.md). Interleaved contacts, adaptive fourth pairs and interruption costs. Run lean FourthPair.lean and python -B -m unittest test_fourth_pair.

[Adaptive blocks that consume pending triples](PENDING_KRAFT.md). A weighted path criterion for changing groups and a Lean schedule certificate. Section 6 gives reproduction commands. The local Lean 4.37.1 pin leaves the release toolchain unchanged.

[Conditional entropy for staggered tests](FIBRE_KRAFT.md). Adaptive blocks, a finite minimax criterion and a standalone Lean certificate. Run lean FibreKraft.lean and python -B -m unittest test_fibre_kraft.

[Blocking a batch of shortened clauses](BATCH_MISS.md). Exact weight comparisons for simultaneous pair and star creation, with a sharp local threshold. Run python -B -m unittest test_batch_miss.

[One hub releasing several leaves](RELEASE_FAN.md). A three-branch history bound and two layer restrictions. Run python -B -m unittest test_release_fan.

[Blocking further tests at a center with a leaf](CENTER_LOCK.md). Exact layer rule and construction history bounds. Run python -B -m unittest test_center_lock.

[When a partner has neighbors of low degree](SPARSE_NEIGHBORS.md). One or two leaves per specified root suffice for the six residual costs. More general witness conditions are also given. Run python -B -m unittest test_sparse_neighbors.

[Bounded degree suffices for the three-contact obstruction](BOUNDED_TREES.md). Projection order and a forest construction with degree at most 15. Run python -B -m unittest test_bounded_trees.

[Three distinct contacts can retain the entire opening loss](THREE_CONTACT_LIMIT.md). A sharp local obstruction with exterior star projections and all three members tested. Run python -B -m unittest test_three_contact_limit.

[Testing two original positions](TWO_ORIGINALS.md). Reprice the ordinary groups to cover the two originals and bound six residual query types. Run python -B -m unittest test_two_originals.

[Two triggers with one partner](DOUBLE_TRIGGER.md). The companion and partner pair is covered with unrestricted delays and simultaneous pending groups. Run python -B -m unittest test_double_trigger.

[Returning after arbitrarily many assigned tests](THROUGH_ASSIGNED.md). The positive-side return can be delayed through assigned-only histories. Run python -B -m unittest test_through_assigned.

[Exact cost of the three-path comparison](PARTNER_EXACT.md). A quadratic crossing gives the sharp local loss. Run python -B -m unittest test_partner_exact test_partner_limit.

[Bracketing the loss on the own-partner pair](PARTNER_LIMIT.md). The three-path calculation needs more than .0121 bits and .0124 suffices. Run python -B -m unittest test_partner_limit.

[Follow-ups after a three-item hit](THREE_NEXT.md). Several positive-child tests remove the three-item charge. Run python -B -m unittest test_three_next.

[A companion tested with its own partner](PARTNER_NEXT.md). After a hit any immediate follow-up touching the triple or partner suffices. Run python -B -m unittest test_partner_next.

[Pairs released by a positive partner](RELEASED_PAIRS.md). Project newly isolated exterior pairs. Four arms even permit retirement without a query. Run python -B -m unittest test_released_pairs.

[A conflict between three price requirements](PRICE_CONFLICT.md). A finite obstruction to adding the last singleton by changing universal prices alone. Run python -B -m unittest test_price_conflict.

[A waiting item paired with a fresh item](FRESH_RETURN.md). No charged query needs a fresh member. Several padding cases also close under private clause conditions. Run python -B -m unittest test_fresh_return.

[Singleton tests and a choice of projection](SINGLETON_PROJECTION.md). Any companion singleton is paid, and the return at the original position is covered under shared clause or private neighbor conditions. Run python -B -m unittest test_singleton_projection.

[Returns without further partner constraints](BARE_RETURNS.md). Several singleton and companion returns can be paid when the partner has no other clause. Run python -B -m unittest test_bare_returns.

[Charging only a companion miss](COMPANION_MISS.md). The last three-item cost can be confined to a negative test with a sole defective, or removed when an immediate return is available. Run python -B -m unittest test_companion_miss.

[A sharp two-test limit](TWO_TEST_LIMIT.md). Closing the last three-item pattern with immediate full assignment has a negative optimum in the local game, even with unrestricted exterior redraws. Includes an enumerated 15-item example. Run python -B -m unittest test_two_test_limit.

[Reconsidering two untested partners](TWO_PARTNERS.md). Only a companion with two unlinked assigned labels can still cost on tests of size three or more. Run python -B -m unittest test_two_partners.

[Distinct partners](DISTINCT_PARTNERS.md). Waiting triples arise only from two-item openings and have separate partners. This also restores the O(n^(2/3)) terminal error. Run python -B -m unittest test_distinct_partners test_three_labels.

[Only tests on at most three labels can lose](THREE_LABELS.md). A new opening policy covers both bare and padded joint returns, including contacts with other waiting triples. Run python -B -m unittest test_three_labels test_pendant test_hidden_triples.

[One remaining position](LAST_SINGLETON.md). A different comparison confines its terminal loss to a hit whose two companions were later inspected and both good, with the probed member still outstanding. Section 7 pays the first singleton follow-up in full under a modified rule. Section 6 shows why the frequency threshold alone cannot suffice for arbitrary terminal trees. Run python -B -m unittest test_last_singleton test_marked_return test_hidden_triples.

[Marked returns](MARKED_RETURN.md) and [Returning to a triple](RETURN_PROBES.md). Interrupted probes admit explicit payments, including a sharp settlement tradeoff after silent splits. Run python -B -m unittest test_return_probes test_marked_return.

[Exact one-step scores](EXACT_SCORES.md). A common formula gives the optimum for ten small complete assignment problems with arbitrary assigned padding laws. The four-label exception in Revisit costs at most .006385 bits and one free helper suffices. Run python -B -m unittest test_exact_scores test_revisit.

[Removing an item shared by several positive pools](STAR_LIFT.md). This exact decision-tree lemma stands alone. The draft also gives a five-item counterexample to a weaker hypothesis. Run python -B -m unittest test_star_lift test_pendant.

[Reconsidering padding](REVISIT.md). In the revised hidden-group comparison charged tests have at most four labels, with just one shape left at four. The [adaptive sequence calculation](ADAPTIVE_TRIPLES.md) handles three unrelated padding pools with interruptions when the waiting records are protected. These are local bounds. Run python -B -m unittest test_revisit test_adaptive_triples.

[Four groups suffice](PUBLIC_MEAN.md). Read [Hidden triples](HIDDEN_TRIPLES.md) and [Group width](GROUP_WIDTH.md) for the inventory and a sharp limit under a stronger mean condition. Public mean shows sharpness for public whole-group assignments and pays the example over a specific four-test history. With block reports all remaining charged queries touch at most three unfinished groups. This does not bound their number. Run python -B -m unittest test_public_mean test_eight_groups test_group_width test_hidden_triples.

[Closing the path comparison](ANCHOR.md) and the [one-private-endpoint lemma](PENDANT.md). Pending paths now work with arbitrary assigned data through repeated adaptive contacts. Use the revised prices throughout. Other pending components still present open cases. Run python -B -m unittest test_pendant test_anchor.

[Earning credit when a pool is tested](POOL_RESERVE.md). Seven free queried labels can cover seven later two-edge endpoint charges. The draft gives sharp local reserve formulas, including the six-label helper thresholds. Arbitrary pre-existing pools and the global count remain open. Run python -B -m unittest test_pool_reserve test_five_pool.

[A five-item pool and its four-item successor](FIVE_POOL.md). This pays the endpoint contact when the assigned partner has four private companions in a positive five-set. The new pending four-set works with paths, assigned labels and other four-sets. Other contacts remain open. Use the revised two-edge price and .123 early allowance throughout. Run python -B -m unittest test_five_pool test_partner_paths test_last_path.

[Assigned partners on paths and cycles](PARTNER_PATHS.md). The remaining two-edge endpoint query pays whenever its assigned partner belongs to a simple path or cycle of any length. Three local tests also allow overlapping exterior clauses. General assigned partners remain open. Run python -B -m unittest test_partner_paths test_last_path.

[One remaining path length](LAST_PATH.md). For paths with assigned padding the revised table leaves only a two-edge path endpoint with one constrained partner. The draft gives a sharp obstruction for six local options and a larger-block response in a special case. Early assignment of a four-edge path costs up to .130. Run python -B -m unittest test_last_path test_reopen.

[Reopening assigned positions](REOPEN.md). A conditional entropy argument and one feedback bit per block reduce path tests with assigned padding to a single endpoint on lengths 2, 4 or 6 with one constrained partner. The count error increases to O(n^(2/3)). Run python -B -m unittest test_reopen test_mixed_paths test_path_crossings.

[Mixed observations on pending paths](MIXED_PATHS.md). Mixing assignment without a test and a private hit covers arbitrary extras when at least two path positions or an internal position occur. A single endpoint with assigned padding still has an intermediate probability gap. Run python -B -m unittest test_mixed_paths test_path_crossings.

[Crossings of pending paths](PATH_CROSSINGS.md). A revised table covers all path-only contacts with free positions for the supported lengths 2 through 27. Crossing a path of length at least three with other pending types requires allowances only on certain two-item tests. Mixed observations on assigned data remain open. Run python -B -m unittest test_path_crossings test_cross_arms test_pending.

[Crossing several pending components](CROSS_ARMS.md). A revised Pending table covers arbitrary tests on fresh and once-opened triples with free items. For two additional component types the remaining local charges are confined to small pools. Run python -B -m unittest test_cross_arms test_pending.

[Reserving half a test](SIDE_CREDIT.md) and [Resetting the paired sequence](SIDE_RESET.md). Two alternative laws address the local obstruction below. The first covers shared partners and bounds the remaining loss for mixed tests. The second preserves the earlier mean on a restricted sequence. Run python -B -m unittest test_side_credit test_side_reset.

[One optional item versus two](DELAYED.md). Delayed introduction gives a sharp threshold for the paired local experiment. Includes a Rust lower bound and two exact policy replays.

[Replacing outside items](RENEWAL.md). Two explicit decision diagrams show a limit of local recovery when three outside items are allowed in succession. Run `python -B -m unittest test_renewal test_side_match`.

[Six local steps and a seven-step extension](LOCAL_SIX.md). Exact decision-tree bounds recover the paired deficit under a local continuation hypothesis, allowing one outside free item in the extension. Run `python -B -m unittest test_local_six test_side_match`.

[Paired side tests](SIDE_MATCH.md). An explicit local deficit locates two successor shapes needing credit. Includes joint checks with correlated roots. Run `python -B -m unittest test_side_match test_attached_joint`.

[Partners with other constraints](ATTACHED.md). Signed values cover all unmarked openings. Remaining losses require a later contact, with width at most three. Run `python -B -m unittest test_attached`.

[Only pairs and assigned triples](THREE_LEFT.md). A second mark on the residual path covers all width-four contacts. Fresh losses require pairs. Run `python -B -m unittest test_three_left`.

[Following bare partners](BARE_FOLLOW.md). Transfer bare first-contact loss to a list of later tests of width at most four. Run `python -B -m unittest test_bare_follow`.

[Seven assigned shapes](COMPONENT_CREDIT.md). A mask certificate gives credits on isolated assigned components and a subset observation handles unbounded contacts. Run `python -B -m unittest test_component_credit`.

[Counting clean triples](CLEAN_COUNT.md). A weight-preserving restriction pays separately for each isolated ordinary assigned triple, including when a test touches many. Run `python -B -m unittest test_clean_count test_tail_projection`.

[Assigned tail and old pairs](TAIL_PROJECTION.md). The auxiliary comparison now continues through identification and can credit isolated pairs among previously assigned positions. Run `python -B -m unittest test_tail_projection test_shadow`.

[Reduction to literal pairs](SHADOW.md). A second probability law confines possible terminal losses to a fresh triple member tested with one assigned position. Run `python -B -m unittest test_shadow test_compensation`.

[A sharp first-contact loss](COMPENSATION.md). A public correction controls the hidden count drift. The local loss matches a four-leaf obstruction and gives a conditional numerical density bound using the prefix lemmas. Run `python -B -m unittest test_compensation`.

[Two free positions suffice](TWO_FREE.md). A second path price and a public choice between retention and immediate assignment remove the last two-free exception. Run `python -B -m unittest test_two_free` and `python -B verify_two_free.py`.

[Mixed contacts on links](CROSS_LINKS.md). This reduces the two-group exceptions and gives a padding rule for tests with two free items, leaving one path case. Run both large replays and `python -B -m unittest test_cross_links`.

[No short-end charge on links starting at eight](BOUNDARY_POLICY.md). A replayable price table permits repeated shortening below the former boundary. Run the three large checks described there as well as the unit tests.

[Linked long arms](LONG_JOIN.md) and the earlier [finite join scan](JOIN_SCAN.md). The extended inventory permits repeated path extensions inside a range, with a charge at the lower boundary. See the drafts for the separate large verification commands.

[Three ordinary components suffice](NARROW.md) and [remaining two-component queries](TWO_CONTACTS.md). A revised inventory covers all three-group contacts and confines two-group exceptions to single positions. Run `python -B -m unittest test_narrow test_two_contacts`.

[A later contact with another triple](CROSS_GATE.md) and [an obstruction with independent padding](PADDED_LIMIT.md). A shifted conditional target pays certain delayed collisions. A four-leaf inequality limits immediate assignment. Run `python -B -m unittest test_cross_gate`.

[Joint switch draw](JOINT_SWITCH.md). A three-test comparison pays a residual pair in a specified adaptive pattern, allowing intervening observations on assigned items. Run `python -B -m unittest test_joint_switch test_pair_exit`.

[Conditional pair exit](PAIR_EXIT.md). A sharp local loss for immediate assignment, with a free exit in a favorable posterior range. Run `python -B -m unittest test_pair_exit test_switch_exit`.

[Assigning a triple at a pivot switch](SWITCH_EXIT.md). This covers confined tests after repeated hits on one member and gives sufficient conditions with assigned padding. Run `python -B -m unittest test_switch_exit test_switched_gate`.

[What a linear saving would still require](REMAINING_CONTACTS.md). This combines the paid local moves into a necessary frequency estimate, distinguishes the alternative rules, and identifies what remains open.

[Changing the pivot](SWITCHED_GATE.md) and [repeated pivot contacts](PIVOT_GATE.md). Conditional debts permit arbitrary old padding, with separate remainders for unresolved triples and pairs. Run `python -B -m unittest test_switched_gate test_pivot_gate`.

[Simultaneous contacts](COLLISIONS.md). A product inequality pays every test meeting four pending groups, with arbitrary padding. The earlier prefix and delayed-component estimates are used together. Run `python -B -m unittest test_collisions test_pending`.

[Paying the exposed arms](FULL_PORTS.md). A price on triples with three pair contacts removes the arm term in both recent terminal comparisons. The mixed contacts of pending components are still unresolved. Run `python -B -m unittest test_full_ports test_deep_cut test_pending`.

[Deferring components through arbitrary delays](PENDING.md). A finite certificate covers local queries on one pending component with any number of free bits. It includes an exact chain cap and a separate loss for premature discharge. Run `python -B -m unittest test_pending`.

[Combining first contacts and chains](SHARED_BUDGET.md). This comparison keeps path entropy and avoids later split charges. A separate legal-tree construction shows why reuse alone need not pay. Run `python -B -m unittest test_shared_budget test_deep_cut`.

[Which cuts can leave an unpaid short arm?](DEEP_CUT.md) A second response eliminates cuts along two-edge links to other triples and reduces the maximum remaining per-query arm charge to .078. Run `python -B -m unittest test_deep_cut test_exposed_arms`.

[Later reuse](LATER_REUSE.md). This alternative comparison gives credit for up to two later observations of a returning pool, with arbitrary delays and a remainder for insufficient reuse. Run `python -B -m unittest test_later_reuse test_old_pool test_second_return`.

[One observation beyond a return](SECOND_RETURN.md). This adds probability-independent follow-up rules and uses the corrected first-miss count in Old pool. Run `python -B -m unittest test_second_return test_old_pool`.

[Reconnecting a chain to an old pool](OLD_POOL.md). This extends Long chain to selected old pools using conditional draws. Section 5 includes automatic rules for multiple eligible old positions. Run `python -B -m unittest test_old_pool test_long_chain test_joint_draw`.

[Arbitrarily long chains](LONG_CHAIN.md). This extends the joint draw to overlapping pairs with fresh items, including a recurrence for local exits and a growing cutoff for long paths. Run `python -B -m unittest test_long_chain test_joint_draw`.

[Joint draws](JOINT_DRAW.md). This alternative terminal law pays the narrow example from Split width, with joint draws for a fresh triple and free items. Sections 5 and 6 address the exact count and adaptive transfer. Run `python -B -m unittest test_joint_draw test_split_width`.

[Paying first separations](SPLIT_WIDTH.md). The comparison covers arbitrary numbers of proposed splits with enough additional tested positions, including previously examined ones. Section 6 gives a narrow example with a local shortfall. Run `python -B -m unittest test_split_width test_delayed_pair`.

[Delayed pair contractions](DELAYED_PAIR.md). An exact packet identity allows arbitrary delay until a negative test and isolates earlier separating tests. Section 5 gives separate split-pool estimates under the previous law. Run `python -B -m unittest test_delayed_pair test_hit_continuation test_padding_odds`.

[Following the positive branch](HIT_CONTINUATION.md). A two- and three-query comparison pays local continuations of narrow contacts and several tests using unused free items. Run `python -B -m unittest test_hit_continuation test_padding_odds test_packets`.

[Padding odds](PADDING_ODDS.md). A new terminal comparison restricts the isolated-triple loss to first tests with one fresh position and conditional padding miss probability between .72 and .87. Section 5 bounds the best possible local payment at .80. Run `python -B -m unittest test_padding_odds test_packets test_exposed_arms`.

[Exposed arms](EXPOSED_ARMS.md). A modified policy pays every short arm except surviving exposures from one shared-item versus free test type. It also gives a linear isolated-triple obstruction to the reserve argument. Run `python -B -m unittest test_exposed_arms test_terminal_only test_short_ends`.

[An adaptive prefix with only terminal losses](TERMINAL_ONLY.md). The unit triple price removes all running charges. Two counts remain at the stopping time, isolated triples and short outside arms at fully occupied centers. Section 5 includes an opening reserve and a two-sided slope estimate. Run `python -B -m unittest test_terminal_only test_short_ends test_balanced_ends test_zero_cycles`.

[Short outside arms](SHORT_ENDS.md), which sharpens the terminal term in [Balanced ends](BALANCED_ENDS.md) to .052 per one-edge outside arm at a center with three distinct paths. Run `python -B -m unittest test_short_ends test_balanced_ends test_zero_cycles`.

[One running charge and a terminal count](BALANCED_ENDS.md). This conditional reduction leaves private white triple versus free contacts and a terminal count of fully occupied triples with an outside arm. The alternative [Port stars](PORT_STARS.md) has three kinds of running charges, all involving a free item, and no such terminal correction. The policies can select different paths. Run `python -B -m unittest test_balanced_ends test_port_stars test_zero_cycles test_joint_preparation test_light_pairs test_open_paths test_subcubic_links test_matched_triples test_pair_reduction`.

[Removing cycle charges](ZERO_CYCLES.md). This conditional reduction pays all simultaneous shared queries and leaves four types of two-item tests. It changes the terminal comparison and stopping mean. Run `python -B -m unittest test_zero_cycles test_joint_preparation test_light_pairs test_open_paths test_subcubic_links test_matched_triples test_pair_reduction`.

[Disjoint low-price pairs](LIGHT_PAIRS.md). This conditional reduction pays all private singletons and private triple versus four-set pairs. Its remaining losses occur at shared items and near low-price clauses. Run `python -B -m unittest test_light_pairs test_open_paths test_subcubic_links test_matched_triples test_pair_reduction`.

[Open pair paths](OPEN_PATHS.md). This conditional reduction removes the component cap, handles outside ends with nonshared padding and allows returns. It still has unpaid contacts. Run `python -B -m unittest test_open_paths test_subcubic_links test_matched_triples test_pair_reduction`.

[Arbitrary networks of linked triples](SUBCUBIC_LINKS.md). The product probability lemma covers branching, cycles and parallel links. The path construction pays for two simultaneous cuts in a specified case, but a three-triple repeat still gives linear loss. Run `python -B -m unittest test_subcubic_links test_matched_triples test_pair_reduction`.

[Matching private triple contacts](MATCHED_TRIPLES.md). This conditional reduction allows up to three parallel links per matched pair and bounds the loss by .435 per weighted charged query. Cross contacts still permit linear loss on a prefix. Run `python -B -m unittest test_matched_triples test_pair_reduction` here.

[Reducing the loss to two-item queries](PAIR_REDUCTION.md). This separate construction gives a conditional loss bound of .471 per unpaid query, all at width two after fixed goods are removed. It leaves their count open. Run `python -B -m unittest test_pair_reduction` here.

[The mixed-link barrier](MIXED_LINK_BARRIER.md) proves a conserved two-step debt for static link prices. The .178 calculation applies only where its creation inequalities hold. The two-arm boundary fails those inequalities.

[The mixed-link renewal](MIXED_LINK_RENEWAL.md) falsifies a distinct-slot lineage bound by an exact repeatable history.  It is a local proof obstruction, not a counterexample.

[Finite padding reduction](PADDING_REDUCTION.md) reduces arbitrarily padded branch creation to links of arity at most four and records the positive cost of their later padded contacts.

[Branching networks](BRANCH_NETWORKS.md) carries arbitrary degree-three skeletons and pays exact one- and two-branch creation queries. Run `python -B -m unittest test_mixed_link_barrier test_padding_reduction test_branch_networks test_linked_chains` for the latest checks.

[Linked chains and rings](LINKED_CHAINS.md) covers joins at pendant leaves, internal cuts and singleton moves.

[Extending two arms](DOUBLE_ARMS.md) pays repeated extensions of either private leaf in Z.

[Paying the third leaf](THIRD_ARM.md) resolves the preceding Z example using a revised price table and supplies the prices used by the two-arm extension. Other contacts between linked groups remain open.

[Paths of arbitrary length](SMOOTH_PATHS.md). The unpaid count is now confined to contacts with connected groups containing a triple and at least one other clause. The path length restriction and the earlier fork example are removed.

[Carrying small components](SMOOTH_INVENTORY.md). This different approach carries unresolved groups to a terminal entropy bound. It gives a necessary count of difficult contacts for a proportional saving. The count remains uncontrolled.

[Record prefixes](RECORD_PREFIX.md). A comparison with a smaller exact problem gives a necessary inequality at every feasible history of a population record. This draft also gives a longest path with quadratic count even under the previous filter with constant allowance three.

[Which prefixes matter](PREFIX_FILTER.md). The original exceptional count can be quadratic even on a longest path of a depth n-2 tree. The new conditional bound only counts histories before a threshold based on negative labels and positive requirements. Bounding this smaller count remains open.

[Side graphs with vertex deletions](SIDE_CLEARANCE.md). Closed groups can also include side components without induced K(2,3), even if they contain four-vertex paths before the exceptional cover is removed. The proof still requires that cover.

[Nested clearance](NESTED_CLEARANCE.md). The new argument allows any number of disjoint K(2,3) blocks in a closed group, with shared padding subject to a last-removal condition. It removes the size and survival-ratio restrictions of [Nested blocks](NESTED_BLOCKS.md) for that family. Arbitrary side graphs remain open.

[Simultaneous unfinished forks](FREE_FORKS.md). The local payment allows any number of overlapping unfinished forks in the isolated helper family. It assumes six selected positive sources on an induced K(2,3), distinct optional extras, separation from outside positives and no K(2,3) subgraph in the raw side pairs. The global argument still assumes a subquadratic exceptional count.

[Overlap family](OVERLAP_FAMILY.md), [Completed forks](RETIRE_FORKS.md) and [One pending fork](ONE_PENDING_FORK.md) describe the earlier special cases and the search reductions.

## Reading the argument

1. [Split gap](SPLIT_GAP.md), [Dense blocks](DENSE_BLOCKS.md) and [Closing pairs](CLOSING_PAIRS.md) describe the probability and graph estimates.
2. [Six sources](SIX_SOURCES.md), [Live padding](LIVE_PADDING.md) and [Helper charges](HELPER_CHARGES.md) explain the local payments and how simultaneous misses are shared.
3. [Side residuals](SIDE_RESIDUALS.md), [Multiple extras](MULTI_FOUR.md) and [Shared zero](SHARED_ZERO.md) give the reductions, price bands and sharper constants used by the latest calculation.

Earlier drafts record intermediate approaches, including abandoned stronger claims and diagnostic examples. Historical search counts can differ from the current implementation. References to local notes outside this directory may be unavailable. For the released result see the [project README](../../README.md).

## Reproduce

From this directory with Python 3.10 or newer and rustc with Rust 2021 support, run

```sh
python -B test_free_forks.py
python -B -m unittest test_double_arms test_third_arm test_smooth_paths test_smooth_inventory test_packets test_record_prefix test_prefix_filter test_split_gap test_side_clearance test_nested_clearance test_nested_blocks test_shared_zero test_network_surplus test_live_padding
python -B -m unittest discover
```

The second command checks the inventory prices, packet arithmetic, record inequality, prefix filter, nested-block comparisons and related estimates. The first command builds the Rust checker in a temporary directory and tests the current fork certificate. It requires rustc. Without rustc, discovery skips those compiler-dependent checks. Full discovery includes older experiments and can take several minutes. Passing tests check local computations and examples. They do not certify the general proof.
