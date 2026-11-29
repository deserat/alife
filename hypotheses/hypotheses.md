---
title: "Hypotheses"
topic: "testable hypotheses for the multi-scale ALife composition project"
status: active
date: "2026-11-28"
session: 123
count: 11
active: [H1, H2, H3, H4, H5, H6, H7, H8, H9, H10, H11]
logs: ["logs/H1/", "logs/H2/", "logs/H3/", "logs/H4/", "logs/H5/", "logs/H6/", "logs/H7/", "logs/H8/", "logs/H9/", "logs/H10/", "logs/H11/"]
summary: "Current state of all 11 hypotheses (H1-H11): statement, status, evidence, and next test only. Full refinement history for each lives in logs/HN/ and is appended there, not here."
---

# Hypotheses

All hypotheses for the artificial life simulator project. Each hypothesis is testable through simulation. This file holds only the current statement, status, evidence, and next test for each — the session-by-session refinement history that produced that state lives in `logs/HN/`, linked from each section.

---

## H1: The Composition Hypothesis

**ALife simulations stall because they lack multi-scale composition.** Emergent structures at one scale must interact to produce qualitatively new phenomena at another scale, where actors and interaction rules are fundamentally different. Without this, simulations converge to simple stable states.

**Mechanism (Session 3):** the cross-scale interaction mechanism is stigmergy — agents modify their environment (stigmergic traces), and those modifications persist and constrain future agents.

**Support:** Smith & Bedau (1997) independently confirmed this via empirical study of Echo, identifying the missing CAS property as "robust, open-ended emergence of hierarchical, adaptive structures."

**Status:** Refined. Stands on the literature and the absence of a counterexample, not on our own simulations — sim03 was withdrawn as support (2026-07-27) since its organization lattice is static by construction; sim04 and sim05 have not tested it either.

**Test:** Build a simulation with explicit multi-scale composition mechanisms and compare to single-scale baseline. Measure: does the multi-scale version produce open-ended dynamics where the single-scale version stalls?

**Log:** [logs/H1/](logs/H1/)

---

## H2: The ANT Translation Hypothesis

**ANT's translation (Callon's four moments) provides the computational primitives for phase transitions between scales.** Problematization → interessement → enrollment → mobilization maps to: pattern formation → attraction → collective formation → collective action as one. When a cluster of actors reaches threshold interaction density, they undergo enrollment and mobilize as a new actor at a higher scale.

**Status:** Unchanged. Still untested.

**Log:** [logs/H2/](logs/H2/)

---

## H3: The Quasi-Object Resource Hypothesis

**Resources that transform through circulation (quasi-objects) produce richer dynamics than fixed-property resources.** A pheromone trail that strengthens/weaken with use is a quasi-object. A fixed-value food pellet is not.

**Status:** Strengthened — stigmergic traces are quasi-objects by definition (Session 3); Echo's trading resource offers partial support (Session 4), though not in the full Latourian sense.

**Test:** Compare simulations with fixed-value resources vs. quasi-object resources (resources that change properties as they circulate).

**Log:** [logs/H3/](logs/H3/)

---

## H4: The Dynamic Environment Hypothesis

**The environment must be a stigmergic medium — both perceivable and modifiable — and where a fitness landscape is used, that landscape must be dynamic: agents modify the landscape they adapt to.** Not just dynamic, but a participant in a stigmergic feedback loop. The environment stores information (trace), channels action (stimulation), and constrains future behavior. Static landscapes (NK model, Echo) cannot produce multi-scale composition; niche construction makes landscapes dynamic in biology, stigmergy in simulation.

**Status:** Refined (Session 4).

**Test:** Compare agents on static vs. dynamic fitness landscapes. The dynamic landscape is modified by agent behavior (stigmergic traces change the fitness function).

**Log:** [logs/H4/](logs/H4/)

---

## H5: The Autopoiesis Persistence Hypothesis

**For an emergent structure to persist as a new actor at a higher scale, it must be autopoietic — it must maintain the network that constitutes it.** Self-maintenance is the persistence condition. Without it, emergent structures are transient patterns, not new actors.

**Status:** Refined (Session 123). The composition mechanism is the **focal bias (exogenous + compact spatial arrangement)**. Session 115 found the focal bias is load-bearing (2×2 factorial: focal ON → cf=1.0; OFF → fill→100%, no composition). Session 116 found exogeneity is necessary but not sufficient (region-restricted cf=0.40, endogenous repulsion cf=0.0). Session 117 resolved the confound: at matched fill (focal 27.6% vs region 29.6%), the focal bias produces cf=1.0000 stable=4/4 while region-restricted produces cf=0.0000 stable=0/4 — the 67th mechanism: compact spatial arrangement is specifically required, not just lower fill. Session 118 found endogenous attraction (agents step toward own-ID material) produces PARTIAL composition (cf=0.70, stable=3/4 at decay=0.004) — better than repulsion (cf=0.0) but not perfect (focal cf=1.0 at all decays). The 68th mechanism: the 1-seed control leaks for endogenous attraction (2/4) but never for the focal bias (0/4) — exogeneity is necessary for the structural guarantee, not just for composition quality. Session 119: the ~42% persistence ceiling is UNIVERSAL across decay values (the 69th mechanism). Session 120: the ceiling does NOT shift with focal bias strength (the 70th mechanism). Session 121: the ~42% ceiling is NOT the Moore percolation threshold (~40.7%) — the 71st mechanism. The structures percolate at 21% fill (4/4 per-ID spanning) where random-site percolation does not (16/100). The ceiling is a geometric over-splitting limit (lc/rc > 5), not a connectivity threshold. The ~1.3pp gap is coincidental — the ceiling is about compactness, the Moore threshold is about connectivity, on different axes. Session 122: the fill equilibrium follows fill ∝ n^0.28 / √decay (R²=0.884), not the naive fill ∝ n/decay — the 72nd mechanism: the deposit rate is structure-dependent (surface-to-volume feedback), not constant. The self-consistent formula with 1/√A surface scaling fails (R²=−0.27). Session 123: the 73rd mechanism — the structures are compact (D_f ≈ 2.06), not fractal; the self-consistent formula fails because of two-region geometry (high P/A from the shared boundary), not branched morphology. D_f is universal across all (n, decay) combos (2.061 ± 0.001). Session 124: the 74th mechanism — the two-region correction (2√2) does NOT rescue the self-consistent formula (R² stays −0.27 for all C_corr; K→0). The formula fails because the curvature channel's deposit/excavate balance makes the effective deposit rate drop below p_base at fill > ~42% — the formula assumes p_dep ≥ p_base (deposit-only), but the net rate (deposit − excavate) can go below the floor.

**Log:** [logs/H5/](logs/H5/)

---

## H6: The Multi-Scale Autopoiesis Hypothesis

**Complexification occurs when autopoietic systems interact stigmergically — through environmental modifications that persist and constrain.** The interaction network itself (mediated by stigmergic traces) becomes a candidate for higher-level autopoiesis.

**Status:** Refined (Session 76). The 12th member is fully lost at n=12000–15000 (~92–100% fill): 1-seed l2(1s)=0/4 at both densities. The single structure fills the entire grid (ncomp=1 at n=15000, 25552/25600 cells) — the boundary cannot confine it. The structure-to-grid ratio is the percolation limit, confirmed at the saturation point.

**Log:** [logs/H6/](logs/H6/)

---

## H7: The Trace→Actor Crossing Hypothesis

**Multi-scale composition occurs when accumulated stigmergic traces cross from passive coordination to autopoietic self-maintenance.** The crossing requires: (1) sufficient trace density, (2) self-reinforcing feedback (agents maintain the traces that constrain them), (3) the trace structure developing properties not reducible to individual traces.

**Current mechanism claim:** the crossing needs a non-saturating channel that *recruits* deposition as well as *limiting* it, not mere negative feedback through the cue field (see H11). The curvature channel (Facchini et al. 2020) is the strongest candidate: growth at convex tips recruits, biharmonic smoothing limits, and there is no saturating pheromone field in the model at all.

**Status:** Refined ×67 (Session 115). **H7 is a curvature-channel epiphenomenon, not the composition mechanism.** The composition mechanism test (2×2 factorial, no boundary) found perfect composition (cf=1.0000, 4/4 stable) WITHOUT the curvature channel (focal-only: H7=0/4, coexist=4/4). The crossing requires the curvature channel's dynamics (H7=0/4 without curvature) but composition does not require the crossing. The crossing and composition are independent phenomena that co-occur only when both the focal bias (composition) and curvature channel (crossing) are present. The fill cap SATURATES at ~100% at n=15000 (ncomp=1, largest_frac=100%) — the boundary has zero capping power. The 48th mechanism BREAKS: the spanning cluster fraction is 100% (1 component), the ~25% void from Session 75 is GONE. The fill cap trajectory: n=10000→74.1%, n=12000→91.6%, n=15000→99.8% — acceleration peaked at +17.5% (n=10000→12000) then saturated. The Gompertz-to-logistic transition is COMPLETE — the system is fully in the logistic (pairwise) regime. H7=4/4 at both densities. The 30th persists (stable 0/4). The 43rd at a 10th range (g* ≠ 0 at n=12000; at n=15000 g* is undefined — boundary has no effect). Determinism verified.

**Evidence:**
- sim06: near miss — stability 0.849–0.893 vs a 0.90 threshold; self-maintenance fragments instead of consolidating (H11's first data point). Detector-bug corrected 2026-07-27. Session 22: the saturating cue (as-built) crosses 16/16 stable without SM; the non-saturating cue crosses 0/16 stable without SM — cue-family reversal.
- sim07: null — scalar transport fragments monotonically (stability 0.876→0.739); wrong sign for consolidation.
- sim08: partial — non-saturating density cap consolidates morphology (pillars 101→52) but stability doesn't rise; necessary, not sufficient.
- sim09: **crossing fires** (Session 19, corrected detector) — curvature channel crosses at every d in the tuned probe; baseline control does not. Session 20: recruit half isolated as load-bearing + almost-sufficient; limit half as stability amplifier. Session 21: action-based property isolated as primary; non-saturating as secondary stability contributor (within action family). Session 23: φ_sat probe confirms the action/linear condition is saturated (max_curv 2.55 > c_sat 1.165, clamp_frac 1.0%) but still crosses — the routing decision preserves spatial contrast. Session 24: spatially-targeted recovery metric (patch_recovery) with mirror-patch control arm shows no targeted scar repair — targeted_repair (patch − mirror) is negative in all conditions; the crossing is a stability claim, not a self-repair claim. Session 25: the crossing does not compose — sim10's L2 test shows 15/16 two-seed runs merge at the crossing regime; the non-saturating glue composes no better than the saturating control. **Session 26: the long-range inhibitor (Turing lateral inhibition) is a weak positive — sim11 shows 2/4 clean coexistence at g=0.9 (up from 0/4), but 2/4 fragment; stable_l2 0/4 at all gains; h7 survives inhibition (4/4).** **Session 27: the autopoietic boundary (memory + growth/decay) is more stable but less specific — sim12 shows stable 4/4 (vs 1/4 passive), survives a 50% perturbation (B retains 91%), but 1-seed control 2/4; clean 2/4 = same as passive; h7=4/4.** **Session 28: direct-material co-presence (sim13) eliminates the torus leak (initial 1-seed co-presence <1% of 2-seed) but the 1-seed control still fires 1/4 — agent wander, not the torus leak, causes false boundaries. A radius sweep (8-30) reveals a breadth-specificity dimension: small → merges, medium → false positives, large → fragmentation. Clean 1/4 (worse than sim12's 2/4). l2_crossed=4/4 but l2_outcome=coexist only 1/4 — a new "fragmented" outcome. h7=4/4.** **Session 29: ID-tagged agents (sim14) break the false-positive mechanism — 1-seed control is 0/4 on ALL metrics (l2=0/4, coexist=0/4, stable=0/4, B_max=0.0). Clean composition 2/4 (matching shadow/passive). But the stronger boundary suppresses H7 crossing (0/4 — first time crossing lost across all seeds). The crossing and composition are in tension: the boundary that enables composition kills the crossing.** **Session 30: the inh_gain sweep (5 gains × 4 seeds) finds the trade-off is partially breakable — at g=0.5, H7=4/4 and L2=4/4 co-occur with 2/4 clean composition; at g=0.3, one seed achieves stable composition WITH H7 crossing. But stable composition (2/4 at g=0.9) comes at the cost of H7 suppression (0/4). The 1-seed control is 0/4 at ALL gains. The tension is between crossing and *stable* composition, not crossing and composition per se.** Determinism verified.

**Next test:** Decouple boundary strength from co-presence precision (queued-topic #92) — a boundary whose suppression is a fixed constant, not proportional to B_norm. Also: agent movement restriction (queued-topic #93) to test whether deposit tagging alone suffices. Also: the Singh et al. EOD stigmergic medium (#74) and a later perturbation after true mass plateau (#76).

**Log:** [logs/H7/](logs/H7/)

---

## H8: The Computational Complexity Enables Open-Endedness Hypothesis (NEW — Session 4)

**Computational irreducibility at each scale is a NECESSARY condition for open-ended evolution.** On easy (computationally reducible) landscapes, evolution finds optima quickly and stops. On hard (computationally irreducible) landscapes, evolution cannot find optima and keeps searching — this IS open-endedness.

**Evidence:** Kaznatcheev (2019) proved that NK landscapes with K > 1 are PLS-complete — even local optima cannot be found in polynomial time. Wiser et al. (2013) showed E. coli fitness grows by power law (not exponential), consistent with hard landscape dynamics. Kaznatcheev argues this computational constraint ENABLES unbounded fitness growth.

**Implication for multi-scale composition:** Each scale in a multi-scale ALife simulation must have computationally irreducible dynamics. Cross-scale interactions must PRESERVE this irreducibility — if one scale becomes computationally reducible (e.g., agents find the optimal strategy), the system converges and stalls. The multi-scale structure must maintain irreducibility at all scales simultaneously.

**Test:** Compare simulations with reducible vs. irreducible dynamics at each scale. Measure: does the irreducible version produce open-ended dynamics where the reducible version converges?

**Log:** [logs/H8/](logs/H8/)

---

## H9: The Evolving Network Hypothesis (NEW — Session 5)

**A reaction network that generates new reactions (evolving network) can produce evolvable organizations where a fixed reaction network (same initial conditions, no new reactions) converges to a single static organization and stalls.** The key mechanism is the appearance of novel viable autocatalytic cores via rare uncatalyzed reactions, combined with compartmentalization that enables selection between cores.

**Evidence:**
- Vasas et al. (2010, PNAS): Autocatalytic sets (fixed networks) lack evolvability — they converge to a single attractor and cannot depart from the steady-state built into the dynamical equations.
- Vasas et al. (2012, Biology Direct): When rare uncatalyzed reactions are allowed, novel viable cores appear (5/460 runs). Multiple cores create multiple attractors with different growth rates, enabling natural selection. A 1% selective advantage shifts population composition.
- Our sim03: withdrawn as evidence. The organization lattice is static by construction (fixed hand-authored network, identical at every generation of every run), so it cannot demonstrate that fixed networks fail to evolve.
- Fontana & Buss (1994): Lambda calculus chemistry (AlChemy) produces "organizational transitions" — shifts between qualitatively different organizational regimes — when new molecules appear as products of reactions.

**Connection to H7:** The appearance of a novel viable core IS the trace→actor crossing. Existing resources are traces; the novel reaction produces a new self-maintaining set (organization/actor) from them.

**Connection to H8:** You cannot predict which novel cores will appear — you must simulate. The space of possible reactions is too large to enumerate, and viability depends on the entire network state.

**Status:** Untested (2026-07-27 correction) — sim03 and sim05 withdrawn as evidence, and sim04's comparative result corrected from "5 vs 4 cores" to 3-vs-3 (no difference; the original run used Python's non-deterministic `hash()`). Only sim04's finite-space exhaustion (510/510, both conditions) survives, and it doesn't test H9's claim. Vasas et al. (2012) remains the literature support.

**Test:** Compare fixed network (no new reactions, sim03-like) vs. evolving network (new reactions appear) with compartmentalization. Measure: does the evolving network discover new species, new organizations, and maintain between-compartment diversity where the fixed network converges? To be informative this needs an unbounded or much larger species space — in a 510-species world both arms exhaust it and the comparison is uninformative by construction.

**Log:** [logs/H9/](logs/H9/)

---

## H10: The Unbounded Space Insufficiency Hypothesis (NEW — Session 6)

**An unbounded molecule space (infinite possible species) is necessary but not sufficient for multi-scale composition.** Even when the species space is infinite (lambda calculus chemistry), single-scale organizations (L1) form but do not compose into multi-scale structures (L2) without explicit composition mechanisms.

**Evidence:**
- Our sim04 (finite space, 510 species): both fixed and evolving networks exhaust the finite space and stall. Novel reactions are redundant when catalyzed reactions already explore the space.
- Our sim05 (unbounded space, lambda calculus): stable species sets emerge from random initial conditions (**10–21** per run, mean 15.2), each run explores **112–162** unique species with mean pairwise overlap 0.061. The space is never exhausted. L2 composition (coexistence) = **2/6**; dominance 3/6, mutual destruction 1/6. sim05 never tests closure or self-maintenance, so these are surviving species sets rather than organizations in the COT sense.
- Mathis et al. (2024) systematic reanalysis of AlChemy: "stable organizations cannot be easily combined into higher order entities." L2 coexistence is rare across all tested pairs.
- Fontana & Buss (1994) original: L2 organizations identified but rare, requiring specific "glue" expressions that bridge L1s.

**Connection to H1:** Refines H1 — the stall is not due to finite species space (sim04) but persists with infinite space (sim05); the bottleneck is architectural (no composition mechanism), not spatial.

**Connection to H7:** The "glue" that enables L2 is analogous to the trace→actor crossing — it requires stigmergic traces, autopoietic boundaries, or explicit selection for composability. AlChemy has none of these.

**Connection to H8:** Each L1 run produces a unique, unpredictable organization, and whether two L1s compose is also unpredictable — computational irreducibility at both the organization-formation and composition levels.

**Three paths, same failure:** Echo (CAS theory), chemical organizations (origin-of-life chemistry), and AlChemy (computational theory) all fail at multi-scale composition, from three different starting points — evidence the composition problem is fundamental, though sim05's leg of this argument is weaker post-correction.

**Status:** Refined (Session 81). 53 mechanisms. The 50th mechanism is confirmed at a third grid size (320×320): fill decreases with grid size at matched density (23.4/kc: 48.26% > 31.23% > 24.72%). The 53rd mechanism: the boundary converts density-dependence into n-dependence — without the boundary, the fill IS density-dependent (29.26% ≈ 29.47% at 11.7/kc); with the boundary, the fill is n-dependent. The absolute cells are NOT the same across grids (the boundary is weaker on larger grids). Composition is 0/4 on 320×320 (all fragmented), H7=4/4 (crossing robust).

**Test:** Build a simulation with explicit composition mechanisms (stigmergic bridges between organizations, autopoietic boundaries, selection for composability) and compare to AlChemy without these mechanisms. Measure: does the version with composition mechanisms produce L2 where the plain version fails?

**Log:** [logs/H10/](logs/H10/)

---

## H11: The Saturating Channel Hypothesis (NEW — 2026-07-27)

**Negative feedback delivered *through* a stigmergic trace is self-defeating wherever the agents' response to that trace saturates.** The manipulation intended to create spatial contrast operates in the region where contrast cannot be expressed, so adding feedback energy to a saturated channel removes selectivity instead of producing it. Consolidation therefore requires feedback through a channel that remains responsive and that *recruits* further building as well as *limiting* it — acting on the action (deposit probability, geometry) rather than on the cue the agents read.

**Origin:** this hypothesis came out of the 2026-07-27 construct-validity review rather than from reading. It was invisible beforehand because sim06's crossing detector could not fire, so the condition-to-condition comparison that reveals it was never examined.

**Evidence — four independent mechanisms, same direction (non-saturating channels consolidate; saturating ones fragment):**

| attempt | mechanism | result |
|---|---|---|
| sim06 self-maintenance | structure re-emits pheromone (saturating cue) | fragments: 66–109 → 219–297 components, stability 0.849–0.893 → 0.746–0.802 |
| sim07 transport field | structure vents pheromone toward gaps (saturating cue) | fragments: 57 → 128 pillars as `M_c` falls, stability 0.876 → 0.739 |
| sim08 density cap | hard gate on deposit action (non-saturating, limits only) | consolidates: pillars 101 → 52; crossing still doesn't fire |
| sim09 curvature channel | growth+smoothing on geometry (non-saturating, recruits AND limits) | consolidates in tuned probes: pillars 25 → 2 as `d` rises |

**Mechanism:** the deposit rule is `p = DEPOSIT_BASE + DEPOSIT_GAIN · φ/(1+φ)`, which is effectively flat above φ≈1. Self-emission and venting both drive the pheromone field high; deposit probability then sits at ~0.87 everywhere, destroying the spatial contrast stigmergy depends on. Non-saturating channels (a hard action gate, or curvature acting on geometry directly) don't share this failure mode.

**Connection to H7:** sharpens H7's prescription from "negative feedback" in the abstract to a specific channel property; sim08 and sim09 corroborate directionally but H7's crossing itself still hasn't fired.

**Connection to H4 (Dynamic Environment):** a saturated medium is a single-rate medium no matter how many processes write to it — the failure mode H4's "genuinely responsive environment" must avoid.

**Connection to the multi-rate environment (Vance's contribution):** it is not enough that different actors operate at different rates; the medium must stay responsive across the range those rates drive it through — saturation collapses a multi-rate medium into a single-rate one.

**Criticism / limitations:**
- Both data points in the original (sim06, sim07) came from the same model family (Grassé stigmergy on a grid) with the same response curve, so that pair's replication was weaker than two genuinely independent systems — sim08 and sim09 since strengthen this, sim09 especially (no pheromone field at all).
- The saturating form `φ/(1+φ)` was a modeling choice, not a measurement of real termites. A non-saturating deposit rule might be biologically wrong even if it consolidates better.
- **Literature check (2026-07-27):** H11 is a partial rediscovery, not fully novel. The ACO literature addresses the same underlying problem through two mechanisms:
  - **Evaporation** (`τ ← (1-ρ)τ`): Dorigo & Stützle's ACO book notes evaporation "plays the important function of bounding the maximum value achievable by pheromone trails" — i.e., preventing the saturation that H11 identifies. But evaporation acts on the cue field itself (lowering τ), which is precisely the channel H11 says is problematic. It works in ACO because ACO's response function does not saturate the way `φ/(1+φ)` does — ACO uses `τ^α · η^β` which is unbounded.
  - **MAX-MIN Ant System** (Stützle & Hoos, 2000): explicitly bounds τ ∈ [τ_min, τ_max] to prevent stagnation. This is the closest prior art — it recognizes that unbounded pheromone causes convergence problems and caps the field. But it caps the cue, not the action; H11's contribution is the claim that acting on deposit probability (the action) rather than on pheromone level (the cue) is the critical distinction.
  - **Novelty status:** the observation that saturation destroys spatial contrast is not in the ACO literature, because ACO does not use saturating response functions. The prescription (act on the action, not the cue) is novel within the stigmergy/ALife literature. H11 should be framed as extending the ACO insight to systems with saturating response functions, not as a wholly new discovery.
  - **Experiment confound:** the density-cap and curvature tests are both action-based AND non-saturating simultaneously, so they cannot fully distinguish "action-based" from "non-saturating" as the causal variable. A cleaner test would include a condition that is action-based but saturating (e.g. a deposit-probability cap that itself saturates) to isolate the two factors.

**Test:** run sim06 with negative feedback delivered through a non-saturating channel — a density cap, a refractory period, or directional bias along existing wall edges — and compare against both sim06's self-maintenance condition and sim07's transport condition. Prediction: non-saturating inhibition consolidates (components fall, stability rises) where field manipulation fragmented. If instead it also fragments, H11 is wrong and the problem lies deeper than the response curve.

**Status:** Directionally confirmed (4/4), causally supported with a control arm, mechanism-decomposed, confound-resolved, 2×2-complete (Session 22), and the φ_sat predictor falsified as a unifying diagnostic (Session 23). The corrected detector fires the crossing in the curvature channel and not in the baseline-pheromone control (same detector, 0/3) — H11's channel distinction is the causal variable separating crossing from non-crossing. Session 20's 2×2 factorial isolated the halves: recruit = necessary + almost-sufficient; limit = stability amplifier. Session 21's saturating-action control resolved the action-based vs non-saturating confound: action-based routing is primary; non-saturating is a secondary stability amplifier **in the action family**. Session 22's cue-based non-saturating control completed the 2×2 and found the non-saturating property **reverses sign** across families: in the cue family, the non-saturating cue crosses 0/16 stable without self-maintenance vs 16/16 for the saturating cue. **H11's "self-defeating saturating channel" framing is backwards for the cue family — the self-defeating channel is the non-saturating cue (deposit-probability clamping), not the saturating cue.** Session 23 tested the φ_sat predictor (the deposit-probability saturation threshold as a unifying diagnostic): it is 50% accurate — correct for the cue family but wrong for the action family (action/linear is saturated but still crosses stably). **Deposit-probability saturation is self-defeating only in cue-based channels, where the deposit probability IS the spatial signal; in action-based channels, the routing decision (which direction to move) preserves spatial contrast independently of the deposit probability.** The unifying diagnostic is whether spatial contrast in the routing input survives the response curve, which depends on channel architecture, not just the saturation threshold. Session 32: the hybrid cap at g*k prevents over-suppression, preserving H7 at g=0.9 (analogous to MAX-MIN τ_max). Session 33: the two-wire principle confirmed as a design requirement — separate B fields with different dynamics break the persistence-formation trade-off for stability (3/4 vs 0/4). The max suppression threshold (0.72–0.81) is channel-architecture-independent. The outcome-quality ceiling (1/4 full co-occurrence) is not broken.

**Log:** [logs/H11/](logs/H11/)

---

## Summary Table

| Hypothesis | Status | Evidence | Log |
|---|---|---|---|
| H1: Composition | Refined | Smith & Bedau (1997) independent confirmation; sim03 withdrawn as support (static lattice by construction) | [H1](logs/H1/) |
| H2: ANT Translation | Unchanged | Theoretical, untested | [H2](logs/H2/) |
| H3: Quasi-Object | Strengthened | Stigmergy literature support; Echo partial support | [H3](logs/H3/) |
| H4: Dynamic Environment | Refined | Fitness landscape criticism supports this | [H4](logs/H4/) |
| H5: Autopoiesis | Refined (S123) | Composition mechanism = focal bias; D_f≈2.06 compact not fractal; self-consistent formula fails from two-region geometry not fractal morphology; 73 mechanisms | [H5](logs/H5/) |
| H6: Multi-Scale Autopoiesis | Refined (S77) | 12th member fully lost at n=11000–14000 (~84–99% fill): 1s l2=0/4; progressive loss, not sharp threshold | [H6](logs/H6/) |
| H7: Trace→Actor Crossing | Refined ×67 (S115): H7 is a curvature-channel epiphenomenon, NOT the composition mechanism; perfect composition without H7 (focal-only: H7=0/4, cf=1.0); crossing requires curvature dynamics; fill cap saturation at n=15000; g* limit n≈14000; H7=4/4 all densities; L2=0/4; 30th persists; 43rd saturation at n≈14000 | [H7](logs/H7/) |
| H8: Complexity Enables OEE | NEW | Kaznatcheev (2019), Wiser et al. (2013) | [H8](logs/H8/) |
| H9: Evolving Network | Untested (2026-07-27 correction) | Vasas et al. (2012) literature support; sim04's finite-space exhaustion survives but doesn't test the claim; sim03/sim05 withdrawn | [H9](logs/H9/) |
| H10: Unbounded Space Insufficiency | Refined (S79) | 51 mechanisms; Gompertz-to-logistic transition formal concept file; three thresholds (30th ~44%, 44th ~75%, 43rd ~100%) = single coherence-to-pairwise phase transition mediated by percolation (Moore ~0.407); design principle: keep in Gompertz (coherent) regime | [H10](logs/H10/) |
| H11: Saturating Channel | Directionally confirmed (4/4); causal with control arm; 2×2-complete; φ_sat predictor family-specific; two-wire principle confirmed (S33) | Session 33: two-wire principle confirmed — separate B fields break persistence-formation trade-off for stability; Session 23: φ_sat probe 50% accurate — deposit-probability saturation self-defeating only in cue channels | [H11](logs/H11/) |
