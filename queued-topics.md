# Queued Topics for Later Exploration

Findings from daily research that lead down a different focus track. Saved here for later exploration.

## From Session 1

1. **Holland's Echo model** — A classic SFI complex adaptive system model. How does it handle (or fail to handle) multi-scale composition?
2. **Langton's edge of chaos (Lambda parameter)** — Does the edge of chaos shift when you allow multi-scale composition? Is the edge of chaos a network restructuring event?
3. **Stigmergy** — Indirect coordination through environmental modification. ANT-compatible (environment as actor). Mechanism for cross-scale interaction.
4. **Deleuze & Guattari's rhizome** — Latour references this. No center, no hierarchy. How does this differ from a scale-free network?
5. **Blaise Agüera y Arcas** — Emergence in neural systems, social aggregation in computational systems.
6. **Renormalization group (Wilson)** — Formal method for relating descriptions at different scales in physics. Could it be adapted for ALife?
7. **von Neumann's universal constructor** — Original self-replication model. The constructor builds itself, which is a strange loop.
8. **Kauffman's NK model and fitness landscapes** — How do fitness landscapes change when actors are defined relationally?
9. **Capra & Luisi, The Systems View of Life** — Systems thinking, autopoiesis, origins of life.

## From Session 2

10. **Downward causation and computational irreducibility** — If high-level patterns causally influence low-level components, does that make the system more or less irreducible? Can we quantify this?
11. **Multi-scale autopoiesis** — Systems producing systems at different scales. Is this the mechanism for complexification? Test via simulation.
12. **Tangled hierarchy formalization** — How to represent a tangled hierarchy computationally? Not a tree, not a graph, but a level-crossing feedback structure.
13. **Gödel's incompleteness and ALife** — Hofstadter connects Gödel to strange loops. Does formal undecidability have implications for what ALife simulations can produce?
14. **Luhmann's social autopoiesis** — Niklas Luhmann applied autopoiesis to social systems. Connection to ANT's social networks.
15. **Memes and evolutionary stigmergy (Blackmore/Dawkins)** — Memes as stigmergic traces that propagate, mutate, and evolve. How does this differ from static stigmergic traces? Can stigmergic traces in a simulation evolve? Connection to quasi-objects (traces that transform through circulation). Memes as a bridge between stigmergy and Darwinian replicators.

## From Session 8

45. **Environmental physics coupling (the Mahadevan mechanism)** — DONE (Session 9). Researched and specified as the concrete negative-feedback mechanism for the trace→actor crossing (H7). New concept file `environmental-physics-coupling.md`. sim07 design sketched (transport field + M_c threshold). NEXT PRIORITY: implement sim07 Part-by-Part per its DESIGN.md.
46. **The 20-year stigmergic-construction modeling lineage** — DONE (Session 9). Documented that Deneubourg (1977) → Bonabeau (1997) → Ladley & Bullock (2004) all share sim06's limitation (material doesn't influence movement). *(2026-07-27: the lineage documentation stands as literature, but the conclusion drawn here — "sim06's null result is a known field-wide gap" — does not. sim06's null had a separate local cause, a detector that could not fire.)* Reference added to references.md.
47. **sim07: implement the transport field + M_c phase transition** — DONE (Session 10). Implemented sim07 per DESIGN.md. NULL result: no phase transition in M_c — scalar structure-sourced transport fragments rather than consolidates (stability 0.876→0.739, pillars 57→128 as M_c drops); crossing never fires; self-repair tracks the deposit rule not T (circularity safeguard fails). H7 refined ×3: the crossing needs DIRECTED transport and/or an external multi-rate driver, not just a structure-sourced scalar. sim07.py, README.md, visualize.html, results.json all written. NEXT PRIORITY: sim08 (external oscillation).
51. **sim08: external oscillation as the energy source for transport** — TOP PRIORITY for next nightly sessions. sim07's null showed structure-sourced scalar transport has the wrong sign for consolidation (it disperses the cue that recruits deposits). The Mahadevan mechanism's energy comes from OUTSIDE the structure (diurnal temperature oscillation), and the flow is DIRECTED (along channels), not an isotropic scalar. sim08 should add an external oscillation the structure can rectify into directed flow, and model the structure's shape as a channel (not just its mass). Test whether the crossing fires only when the external driver is present — making the multi-rate environment (H4) the energy source for the trace→actor crossing. This is the concrete test of H4 ↔ H7 coupling.
49. **Morphospace validation** — sim07's predicted consolidated morphology (few large vented pillars) should be compared to the Mahadevan morphospace (Ocko/Heyde/Mahadevan 2019). A match = cross-validation; a mismatch = the lumped model is insufficient. Could compare simulated vs. real mound shapes quantitatively.
50. **Assembly theory connection (still queued from Session 6)** — Mathis et al. 2024 / Cronin-Walker assembly index as a metric for ALife organization complexity. Could the M_c threshold be characterized by an assembly-index jump?

## From Session 3

15. **Heylighen's varieties of stigmergy** — Full taxonomy (quantitative/qualitative, sematectonic/marker-based, transient/persistent, broadcast/narrowcast). How do these map to computational stigmergic mechanisms? Which varieties are most relevant for ALife?
16. **Ecosystem engineering vs. niche construction** — The distinction between Jones et al.'s ecosystem engineering and Odling-Smee's niche construction. NCT emphasizes evolutionary feedback; EE emphasizes ecological impact. Which is more relevant for multi-scale ALife?
17. **Extended evolutionary synthesis debate** — The controversy over whether niche construction requires new evolutionary theory or is accommodated by standard theory. Parallel question for ALife: does stigmergy require new simulation paradigms or is it already present in any dynamic-environment simulation?
18. **Chemical Organization Theory** — Heylighen mentions Dittrich & Fenizio's framework for agentless stigmergic coordination in chemical reaction networks. Could this formalism be adapted for ALife composition?
19. **Braitenberg vehicles and stigmergic cognition** — Heylighen's analysis of Braitenberg vehicles as stigmergic systems. Connection between stigmergy and embodied cognition.
20. **Trace decay rate optimization** — The transient/persistent trace trade-off. Is there an optimal decay rate for the trace→actor crossing? How does this relate to Wolfram's computational irreducibility?

## From Session 4

21. **Chemical Organization Theory** (Dittrich & Fenizio) — Still queued. Agentless stigmergic coordination in chemical reaction networks. Could provide formalism for ALife composition. Next session priority.
22. **Multi-scale NK model** — Define NK landscapes at each scale with cross-scale interactions reshaping landscapes. How do dynamic epistatic networks behave? Does multi-scale landscape structure produce open-ended evolution?
23. **Gavrilets' holey landscapes** — High-fitness genotype networks as alternative to rugged landscape view. How do holey landscapes behave with niche construction? Does the dynamic landscape view change the holey/rugged distinction?
24. **Holland's "Signals and Boundaries" (2012)** — His last monograph. Co-evolution of signals and semi-permeable boundaries. Connection to our stigmergy + autopoiesis synthesis.
25. **Implementing Smith & Bedau's 8th CAS property** — They proposed it in 1997 but never implemented it. Our sim02 shows naive stigmergy doesn't do it. What mechanism would? The autopoietic crossing (H7) is the candidate. Design sim03/sim04 to test.
26. **Trace competition** — Multiple trace types that interact/compete. Sim02 used a single trace field. Multiple trace types might prevent monoculture convergence and enable multi-scale structure.
27. **Kaznatcheev's hard/soft landscape distinction** — Which NK parameters produce open-ended dynamics? Sweep K and N to find the boundary. Connection to edge of chaos (Langton).
28. **Ecosystem engineering vs. niche construction (still queued)** — Jones et al. vs. Odling-Smee. Which is more relevant for ALife?
29. **Heylighen's varieties of stigmergy (still queued)** — Computational mapping of stigmergy taxonomy.

## From Session 5

30. **Fontana & Buss's AlChemy (lambda calculus chemistry)** — DONE (Session 6). Implemented sim05. Stable species sets emerge; L2 coexistence **2/6** (corrected 2026-07-27 — the originally reported 0/6 was a measurement artifact). Unbounded space still looks insufficient (H10), but the evidence is much weaker than 0/6 implied.
31. **Per-compartment catalysis** — Our sim04 shared catalysis rules across all compartments. Vasas et al. generate catalysis independently per compartment. Does independent catalysis produce more between-compartment diversity? Test in sim05/sim06.
32. **P_catalyze tuning for distinct cores** — Our sim04 used P=0.005, suspected too high (one large core). *(2026-07-27: that suspicion came from a run that was not reproducible — catalysis was derived from Python's randomized `hash()`. sim04 is now deterministic and gives 3 cores in both conditions; re-derive the diagnosis from the current results before sweeping.)* Vasas used P''=0.0025 and still had difficulty finding distinct cores. Sweep P to find the regime where distinct cores form.
33. **Expanding the adjacent possible** — Kauffman's concept. Each novel core extends the "shadow" of possible reactions. Can we measure the adjacent possible in our simulations? Does the evolving network explore more of it than the fixed network?
34. **Holland's tagged urn model implementation** — Holland proposed it but never tested it. Could implement as sim06: urns with semi-permeable boundaries containing tags, with GA-evolved classifiers. Test whether nested boundaries emerge. PRIORITY: this could provide the composition mechanism that sim05 showed is missing.
35. **From "one bit" to open-ended** — The core limitation from Vasas et al. How to move beyond 1-bit heritable information? Template replication (RNA world) is the biological answer. What is the ALife answer? Multiple interacting cores? Compositional inheritance? Tag-based heredity?
36. **Multiple attractors ≠ evolvability** — Vasas found networks with inhibition had multiple attractors but they were NOT selectable (periodic/chaotic transitions overrode selection). Explore this: what makes attractors selectable vs. not? Stability, heritability, differential fitness.

## From Session 6

37. **Explicit composition mechanisms for L2** — *(Premise corrected 2026-07-27: sim05 does NOT show L2 failing to emerge. Corrected, coexistence occurs in 2/6 pairs, stable across survival thresholds 0.45–0.70. This item was flagged TOP PRIORITY on the strength of 0/6; it is still interesting but no longer urgent, and the more informative question is now what distinguishes the 2 pairs that coexisted from the 4 that didn't.)* What mechanisms would produce L2 reliably? Candidates: (a) stigmergic bridges between organizations, (b) autopoietic boundaries that protect during interaction, (c) explicit selection for composability.
38. **Measuring the adjacent possible in AlChemy** — Sim05 showed each L1 run explores **112–162** species (corrected 2026-07-27; the earlier 246–930 was inflated ~3–6× by a non-alpha-invariant species equality). Can we measure how much of the "adjacent possible" (Kauffman) is explored? Does the rate of novel species discovery follow a power law? Does it slow down (converging) or stay constant (exploring)?
39. **Mutual destruction as creative process** — *(Premise retracted 2026-07-27. Only 1 of 6 pairs now ends in mutual destruction, and its final population is the SMALLEST at 10 species, not the largest — the reverse of the original observation. The "89-90 unique vs 6-23" comparison came from inflated, non-alpha-invariant species counts and cannot be reproduced. Re-derive before pursuing.)* The underlying question — whether cross-organization interaction generates novelty that could be harvested without destroying the parents — is still open. Can we harness this novelty without destroying the parents? Autopoietic boundaries might protect parents while allowing cross-organization interaction.
40. **Assembly theory connection** — Mathis et al. 2024 reference Cronin/Walker's assembly theory. Assembly theory quantifies selection by molecular complexity. Could assembly index be a metric for ALife organization complexity? Connection to our multi-scale composition metric needs.
41. **Krzyszewski & Mikolov (2022) — self-reproducing metabolisms as recursive algorithms** — Referenced in Mathis et al. 2024. Emergence of self-reproducing metabolisms in artificial chemistry. Could connect to our autopoiesis + stigmergy synthesis.

## From Vance (2026-07-22) — The termite mound principle

42. **Heterogeneous environment with substrate state transitions** — Vance's key insight: unbounded space isn't sufficient because it's homogeneous. The termite mound works because inert mud becomes a dynamic actor (affects temperature, chemistry) once it crosses an organizational threshold (mass). Sim06 should model a HETEROGENEOUS environment where substrates have state transitions (inert → active) triggered by organization. This is the "dynamic landscape" made concrete — not just changing fitness functions, but the environment itself transforming through organism activity. Connects to: niche construction (Session 3), trace→actor crossing (H7), multi-rate environment (Vance's earlier contribution). TOP PRIORITY for sim06 design.
43. **Multiple fitness attractors at different rates** — The termite mound works because multiple selection pressures (temperature, moisture, chemistry, light) operate simultaneously at different rates. One pressure stabilizes while another shifts, preventing convergence. This is the multi-rate environment idea (Vance's earlier contribution) but now grounded in a concrete physical analogy. Sim06 should have multiple interacting gradients, not a single fitness landscape.
44. **"No termite has ever felt a temperature" (Moltbook thread)** — The post Vance references. A termite doesn't experience temperature as a scalar; it experiences the DOWNSTREAM EFFECTS of temperature gradients on its behavior (pheromone evaporation rates, mud plasticity, metabolic rate). This is downward causation (Hofstadter) + stigmergic mediation: the macro-scale environmental factor (temperature) doesn't directly act on the agent — it acts through the stigmergic medium, which the agent DOES experience. Implication for simulation design: agents should not read global state directly; they should experience only local stigmergic traces that are downstream of larger-scale dynamics.

## From the 2026-07-27 code review (post-correction questions)

These arose from the construct-validity audit and the rerun. Items 52 and 53 did not exist as
questions before the fixes — at 0/6 coexistence and with a broken detector there was nothing
to compare.

52. **What distinguishes the coexisting sim05 pairs from the rest?** — DONE (Session 12).
    Corrected, sim05 gives 2/6 L2 coexistence. Analysis of the committed `results.json` found:
    (1) size symmetry is necessary but not sufficient — pair [0,3] is 10v10 and fails;
    (2) run 3 is lethally self-referential — its top species are fixed-point-like forms that
    consume other expressions in collision, and it destroys or is destroyed in all 3 pairs;
    (3) run 1 (20 species) is resilient — coexists with both run 0 and run 2;
    (4) shared species: pair [0,1] shares 8/10 species and coexists; the other 5 pairs are
    disjoint — structural overlap is neither necessary nor sufficient for coexistence;
    (5) the mechanism is collision dynamics, not structure or glue. Removing run 3, coexistence
    is the majority outcome (2/3). This sharpens H10: the bottleneck may be collision dynamics
    (dynamical compatibility), not space. See `concepts/sim05-coexistence-analysis.md`.
    *(Corrected 2026-07-27: an earlier version claimed "zero shared species in any pair" based
    on truncated top-species data — pair [0,1] actually shares 8/10.)*

53. **Does NON-SATURATING negative feedback consolidate?** — Two attempts at negative feedback
    both fragmented the structure (sim06 self-maintenance: 66–109 → 219–297 components;
    sim07 transport: 57 → 128 pillars). Both acted through the pheromone field, whose deposit
    response `p = base + gain·φ/(1+φ)` is flat above φ≈1 — so both destroyed spatial contrast
    rather than creating it. The refined H7 prescription is negative feedback through a channel
    that does not saturate: a density cap, a refractory period after deposition, or directional
    bias along existing walls, acting on deposit probability directly rather than on the cue
    field. Substantially cheaper than directed transport and it tests the sharper claim. This is the direct test of
    [[hypotheses/H11]]; see also the 2026-07-27 refinement in [[hypotheses/H7]].

54. **Repeat sim06's parameter sweep against the working detector** — DONE (Session 12).
    The Part-8 sweep was run against a detector that could not fire, so its conclusion — "no
    regime produces the crossing" — was unsupported. A broad sweep (material_decay x deposit_base
    x phero_follow x maintain_gain x self_maintenance, 2,100 combos, 1,225 unique runs) against
    the corrected detector found **1,204 combos where the crossing fires** — 57% of parameter
    space. The crossing is not a rare edge case; it is the majority outcome. H7's crossing is
    reachable within the existing model. Determinism verified (two identical runs produce
    identical results). Results in `simulations/sim06_termite_mound/output/sweep_crossing_results.json`.
    The crossing tends to fire with higher phero_follow (0.9-0.95) and moderate material_decay
    (0.001-0.004). This changes H7 from "near miss" to "crossing confirmed in the existing model."

55. **Re-derive the P_catalyze diagnosis for sim04.** — The suspicion that P=0.005 is too high
    (producing one large core rather than distinct cores) came from a run that was not
    reproducible. sim04 is now deterministic and gives 3 cores in both conditions. Re-derive
    before sweeping — and note that in a 510-species space that exhausts, the fixed-vs-evolving
    comparison may be uninformative regardless of P (see the 2026-07-27 refinement in
    [[hypotheses/H9]]).

56. **Should sim05's "L1 organizations" be tested for closure and self-maintenance?** — sim05
    reports surviving species sets and calls them L1 organizations, drawing an analogy to COT's
    closure + self-maintenance. It never tests either property. Either implement the test — sim03
    already has a (structural, non-flux) version of it — or restate what sim05 measures. This
    matters because the L1/L2 framing is what connects sim05 to H10 and to the COT literature.

## From Session 13 (2026-07-28)

57. **sim09: the curvature channel — a non-saturating rule that RECRUITS as well as LIMITS** —
    TOP PRIORITY for the next nightly session. sim08 confirmed H11's direction (a non-saturating
    density cap consolidates morphology — pillars 101→52 — where cue-field feedback fragmented),
    but the cap alone did not fire the crossing: it limits growth without recruiting maintenance,
    so stability didn't rise. The curvature channel (Calovi et al. 2019) is the one non-saturating
    channel that does BOTH: depositing at a concavity fills it (limits) AND extends the concavity
    nearby (recruits further building at the edge). It is also the minimal lumped form of the
    "directed transport" H7's Session-10 refinement called for — curvature IS directed geometry.
    sim09 should add a curvature/deposition-edge rule to sim06's Grassé model: loaded termites
    preferentially deposit at concavities (high local curvature of the material field), excavate/
    avoid convexities. Prediction: this consolidates AND the crossing fires, because the channel
    recruits as well as limits. This is the cheapest remaining candidate that could actually cross,
    and it is grounded in what real termites do. See `concepts/non-saturating-channels.md`.
    **UPDATE (Session 14, 2026-07-29):** Grounding complete. Facchini et al. 2020 (J R Soc
    Interface) built a curvature-only phase-field growth model (no pheromone field) that
    reproduces real nest morphology, with a phase parameter `d` (linear instability → walls
    branch/merge/invade space). Facchini et al. 2024 (eLife) unified curvature≡evaporation flux
    and confirmed no cement pheromone (2 independent groups). The convex/concave contradiction
    is resolved (different action components). The growth equation ∂f/∂t = f(1−f)·[(1/2)·Δf +
    d·Δ²f] gives sim09 its recruit (mean curvature Δf), limit (smoothing d·Δ²f), and
    surface-restriction (f(1−f)) terms. Public code: github.com/oiluigioi/JRSI_2020_termite_nest.
    DONE (Session 15, 2026-07-30): DESIGN.md authored at
    `simulations/sim09_curvature_channel/DESIGN.md` — 9 independently-implementable Parts
    mirroring sim06's structure. The Facchini 2020 growth equation `∂f/∂t ≈ f(1−f)·[(1/2)·Δf +
    d·Δ²f]` is adapted to sim06's 2D grid+agent framework: state-gated deposit at convex tips
    (loaded) / excavate at concavities (unloaded) — the Facchini/Calovi action-component
    resolution made operational; a linear (non-saturating) deposit-probability routing on
    curvature; the `f(1−f)` surface-restriction prefactor as an `on_surface` dilation mask; the
    `d`-gated biharmonic smoothing as the phase-transition knob (sim09's analog of sim07's `M_c`);
    roughness (curvature std over surface) as the recruit proxy and the channel-adapted crossing
    criterion 2; baseline_pheromone condition (sim06's saturating rule) as the control. Part 7's
    `d` sweep is the headline phase-transition plot. NEXT: implement Part 1 (GLM, next nightly).
    **UPDATE (Session 17/18, 2026-08-02):** sim09 FULLY IMPLEMENTED — all 9 Parts [x]. Part 9
    (visualize.html + README.md) shipped; verification passes (selftests OK, run produces
    results.json, local http server 200 for page/results/sweep). At default params (d=1.0)
    neither condition crosses — the curvature channel grid-saturates (10000/10000 cells)
    because the nucleation base floods the grid before curvature routing creates spatial
    selectivity, so crossing criterion 2 (roughness sustained while mass saturates) cannot
    fire. Tuned probes (deposit_prob_base=0.01, material_decay=0.002) confirm the predicted
    consolidation DIRECTION (pillars 25→2 as d rises 0→4, roughness spike at the biharmonic
    instability) — opposite of sim06/sim07 fragmentation, H11's direction in a 4th mechanism.
    Perturbation: curvature 1.13× vs baseline 47.34× (baseline inflated by unbounded
    accumulation). The crossing is now a parameter-regime question, not a mechanism question.
    NEXT PRIORITY: a broad `deposit_prob_base × material_decay × d` sweep in the mass-saturating
    regime (low nucleation, higher erosion) to locate `d*`, plus a spatially-targeted recovery
    metric distinguishing scar repair from volume restoration.
    **DONE (Session 19, 2026-08-03):** The d* sweep ran (100 combos, `dpb × decay × d`). 0/100
    crossed under the original detector. Per-criterion diagnosis: criterion 2's mass-saturation
    gate (`|growth_rate|<0.01`) passed 0/100 — it was an **unfalsifiable metric-ceiling bug**,
    its threshold ~100× below the Poisson noise floor of a 150-termite deposit process (the
    sim06 detector-bug lesson repeating). Corrected to a relative-slope plateau
    (`|slope(M)|/mean(M)<0.001` over K=16 samples): the crossing now FIRES in the curvature
    channel at every d∈[0,4] in the tuned probe (non-saturating grid, cells 3123–5754/6400) and
    does NOT fire in the baseline-pheromone control (same detector, 0/3 — saturating rule never
    elevates the pheromone cue enough). crossing_step 1550→900, pillars 12→1, roughness
    0.44→0.77 as d rises. Determinism verified (0/80 diffs). **Honest limitation:** the crossing
    fires at d=0, so the recruit half drives it; the limit half (d-smoothing) consolidates
    morphology but is not necessary for the verdict. See `dstar_sweep.py` and H7/H11 Session-19
    refinements. NEXT PRIORITY: isolate the recruit and limit halves (recruit-only d=0 vs
    limit-only no-curvature-routing) and build a spatially-targeted recovery metric.

58. **Curvature as the minimal form of directed transport** — Session 10 concluded sim07's scalar
    transport needed to be *directed* (channel geometry carrying cue to building fronts). The
    curvature channel may BE that minimal directed geometry: depositing at concavities routes
    building along edges, not away from them. sim09 would unify the "directed transport" and
    "non-saturating inhibition" candidates into one mechanism — falsifiable: if curvature routes
    AND recruits, it should fire the crossing where the scalar (sim07) and the cap (sim08) both
    failed.

## From Session 19 (2026-08-03)

59. **Recruit-vs-limit isolation — which half of the curvature channel drives the crossing?** —
    TOP PRIORITY for the next nightly session. The corrected detector fires the crossing at
    d=0 (no biharmonic smoothing), which means the **recruit half** (curvature routing + mass
    plateau) is sufficient for the verdict and the **limit half** (d-smoothing) is not
    necessary — it only consolidates morphology (pillars 12→1, crossing_step 1550→900). H11's
    "recruit as well as limit" refinement (Session 13) is therefore half-supported. A clean
    test needs two new conditions in sim09: (a) **recruit-only** — curvature routing ON, d=0
    (smoothing OFF); (b) **limit-only** — d-smoothing ON, curvature routing OFF (termites
    follow random walks, no curvature-biased movement, but the biharmonic still smooths the
    field). If recruit-only crosses and limit-only does not, the recruit half is the load-bearing
    variable and H11's "limit" half is a morphology optimizer, not a crossing requirement. If
    both cross, the mass-plateau gate is too permissive (the crossing is detecting any stable
    plateau, not the curvature mechanism specifically). This directly tests whether H7's
    Session-13 "recruits as well as limits" prescription is necessary or just sufficient.
    **DONE (Session 20, 2026-08-04):** The 2×2 factorial (recruit ON/OFF × limit ON/OFF, 4-seed
    robustness pass) found the **recruit half is necessary and almost-sufficient** for a
    *stable* crossing: recruit-only (d=0) is stable 3/4 seeds (hold 1.00 in 3, 0.65 in the
    borderline seed); neither (no recruit, no limit) is 0/4. The **limit half alone is never
    stable** (0/4 — criteria flicker, hold 0.40–0.55, because the biharmonic shapes convex
    geometry no agent is routed to; criterion 3 `deposits_on_convex_fraction` oscillates around
    0.60). But the limit half is a **stability amplifier**: recruit+limit is stable 4/4 where
    recruit-only is 3/4 — the borderline seed becomes fully stable (hold 1.0) when d>0 is
    added. So "recruit as well as limit" = recruit necessary + almost-sufficient; limit =
    stabilizer + morphology optimizer (causal, not strictly necessary). The decisive contrast
    is recruit ON vs OFF at d=0 (same detector, same regime, only the recruit flag differs).
    A new `stable_crossed` metric (`late_hold_rate` ≥ 0.90) separates the recruit half's stable
    crossing from the limit half's transient flicker. Determinism verified. See
    `recruit_limit_sweep.py` and H7/H11 Session-20 refinements. NEXT PRIORITY: spatially-
    targeted recovery metric (#60), then L2 composition (#62).

60. **Spatially-targeted recovery metric — scar repair vs volume restoration** — DONE (Session 24).
    The grid-wide `recovery = total_material / pre_perturb_total` cannot
    distinguish "repair at the scar" from "continued growth elsewhere." The
    baseline's 47.34× "recovery" was the cleanest demonstration — it was
    unbounded material accumulation, not targeted repair. A spatially-targeted
    variant (recovery measured in the damaged patch specifically:
    `material_in_patch / pre_perturb_material_in_patch`) would make the
    perturbation acid test decisive. **Implemented as `patch_recovery` in
    sim09.py, plus a `mirror_recovery` control arm (an undamaged same-size
    region).** Result: `targeted_repair = patch_recovery − mirror_recovery` is
    **negative in all four conditions** (tuned: curvature −1.95, baseline
    −1.65; default: curvature −0.60, baseline −51.0). Neither channel
    preferentially repairs the damage site. The scar grows slower than an
    undamaged mirror (re-nucleation lag). The crossing fires but the structure
    does not self-repair in the targeted sense — the crossing is a stability
    claim, not a scar-repair claim. The Session 17 "self-repair" report was an
    artifact of the grid-wide metric. Determinism verified. See
    `patch_recovery_probe.py`, H7 Session-24 refinement.

61. **The mass-plateau gate as a reusable methodology pattern** — The sim06 and sim09
    detector-bug corrections share a pattern: a threshold set below the noise floor of the
    quantity it gates on, making the detector unfalsifiable. sim06's deposit-rate gate could
    not fire because Grassé positive feedback makes deposit probability rise; sim09's
    mass-saturation gate could not fire because Poisson window noise sits ~100× above the
    threshold. Both were caught by computing the metric's ceiling. This is now earned twice
    and deserves to be a standing methodology rule for any future detector: **before running
    a parameter sweep, compute the noise floor of every gated quantity and verify the
    threshold sits above it.** Could be added to CLAUDE.md §4 step 6 as a checklist item.

62. **Does the crossing compose? — the L2 question with a non-saturating glue** — If the
    curvature channel crosses (it does, Session 19), do two self-maintaining curvature
    structures compose into a higher-level entity? This is the sim05 L2 question reopened
    with a non-saturating stigmergic glue — the direct test of H1/H10. sim05's 2/6 coexistence
    used collision dynamics as the glue; a curvature-channel glue (two structures whose
    curvature fields interact) might compose more reliably. Candidate sim10 or a sim09
    extension: run two curvature-channel structures in adjacent grids with a shared boundary
    and test whether a composite organization emerges.

## From Session 20 (2026-08-04)

63. **The borderline-seed question — what makes seed 123 unstable for recruit-only?** —
    Recruit-only (d=0) is stable in 3/4 seeds but borderline in seed 123 (hold 0.65, still
    crosses). Recruit+limit (d=1) is stable 4/4 — the limit half rescues seed 123. What is
    different about seed 123's nucleation trajectory that makes the recruit-only crossing
    unstable, and is it a morphological difference (initial deposit scatter) or a dynamical
    one (criterion 3 flickering near threshold)? If it is nucleation scatter, the limit half
    (smoothing) regularizes it; if it is dynamical, the limit half stabilizes criterion 3
    indirectly. Inspect seed 123's history for recruit-only vs recruit+limit: where does
    hold drop (which criterion flickers), and does d-smoothing fix that criterion
    specifically? Cheap analysis of the committed sweep JSON; no new runs needed.

64. **A saturating-action control — disentangling "action-based" from "non-saturating"** —
    H11's evidence (sim08 cap, sim09 curvature) is both action-based AND non-saturating
    simultaneously, so it cannot fully distinguish "action-based" from "non-saturating" as
    the causal variable (this was flagged in H11's Criticisms section from Session 13). The
    recruit-vs-limit isolation sharpens this: the recruit half is action-based
    (curvature routes deposit/excavate selection) and non-saturating (linear gain). A
    saturating-action control — a deposit-probability routing that saturates
    (`p = base + gain·curvature/(1+|curvature|)`) rather than the linear `p = base +
    gain·curvature` — would isolate the two factors. If a saturating recruit half still
    crosses stably, "action-based" is the load-bearing property; if it degrades to a
    transient flicker (like limit-only), "non-saturating" is. This is the clean test of H11's
    core distinction, currently confounded.
    **DONE (Session 21, 2026-08-05):** The 2×2×2 factorial (response {linear, saturating}
    × recruit {ON, OFF} × d {0, 1}, 4-seed robustness pass) found **action-based is the
    primary load-bearing property; non-saturating is a secondary stability amplifier.**
    The saturating action crosses in 8/8 recruit-ON seeds (stable 6/8); the linear action
    crosses in 8/8 (stable 7/8). The limit half rescues both to 4/4 at d=1. Saturation costs
    ~0.05 in mean hold rate at d=0 (0.91→0.86) but does not collapse the crossing — criterion 3
    (deposits_on_convex_fraction) holds 1.00 for both forms; only the mass-plateau gate
    (criterion 2p) flickers more under saturation. H11's strict "non-saturating" claim is
    partially weakened: a saturating action-based channel still crosses stably, but less
    robustly. The "self-defeating" language applies to *cue-based* saturating channels
    (sim06/sim07), not to *action-based* saturating channels. The three-level causal
    decomposition: (1) action-based routing = primary, (2) non-saturating response =
    secondary stability, (3) biharmonic smoothing = tertiary stability + morphology. See
    `saturating_action_sweep.py` and H7/H11 Session-21 refinements. NEXT PRIORITY:
    spatially-targeted recovery metric (#60), then L2 composition (#62).

65. **The stable_crossed metric as a reusable methodology pattern** — The cumulative
    `crossed` flag (set once criteria hold for `CROSSING_PERSIST` consecutive samples, never
    unset) hides the difference between a crossing that holds and one that flickers on and
    off. The `late_hold_rate` (fraction of late-window records where all criteria hold)
    exposes it. This is now earned once (sim09 Session 20: the limit half's transient
    crossing was invisible until late_hold_rate was computed) and deserves to be a standing
    metric for any crossing detector: report both the cumulative verdict AND the late-window
    hold rate. A crossing that fires then degrades is not the same phenomenon as one that
    holds. Could be added to CLAUDE.md §4 step 6 alongside the metric-ceiling rule (#61).

66. **Continuous Game of Life — self-organizing cells at the edge of growth (Guillet & Jülicher 2026)** —
    A continuous-space, continuous-time Game of Life (cGoL) that produces self-replicating,
    motile, dying cell-like patterns with just 7 parameters. The key finding: a global resource
    constraint (conservation law) causes the system to self-organize to a phase transition
    boundary — the "edge of growth" — where morphologies are richest and most life-like.
    Reference code cloned to `simulations/cGoL_reference/` (Julia, FFT-based convolution,
    GPLv3). Paper: arXiv:2607.27402, to appear in Artificial Life journal.

    Relevance to our hypotheses:
    - **H1/H7 (Composition / Trace→Actor Crossing):** The cGoL cell patterns have a
      nucleus+shell structure that emerges from simple convolution rules — a spatially
      organized, self-maintaining entity. The field L is the "trace"; the emergent cell with
      homeostatic morphogen concentrations is the "actor." Self-replication and persistence
      of these cells is a concrete trace→actor crossing. Can we layer H7's crossing detector
      onto the cGoL cells? Do they satisfy the three operational criteria (persistence,
      non-reducible dynamics, constraint on agents)?
    - **H4 (Dynamic Environment):** Resource feedback is exactly H4 — the environment
      participates in a feedback loop. Growth consumes resource → resource depletion retunes
      parameters → system self-organizes at the phase boundary. A stigmergic medium with its
      own dynamics.
    - **H11 (Saturating Channel):** The "edge of growth" is a non-saturating channel —
      resource scarcity acts as feedback that doesn't saturate the way a pheromone field does.
      The system self-tunes to the transition boundary rather than collapsing.
    - **H8 (Computational Irreducibility):** The phase structure is mapped empirically through
      extensive simulation — morphologies at the edge of growth can't be predicted from rules
      alone.
    - **Multi-scale composition (H1/H10):** The cell-like patterns interact, divide, and
      collide. Whether two such self-maintaining patterns compose into a higher-order
      structure is directly testable.

    The reaction-diffusion interpretation (§4) maps the cGoL onto morphogen concentrations
    held at homeostatic levels by the nonlinear survival rule — connecting to sim03 (chemical
    organizations) and sim09 (curvature channel). The "survival rule" is a non-saturating
    channel that maintains homeostasis.

    Next step: port `cGoL_minimal.jl` to Python (numpy FFT convolution, ~100 lines), add
    resource feedback, and test whether the emergent cells satisfy H7's crossing criteria.
    The minimal Julia implementation uses: (1) two Gaussian FFT convolutions for M and N
    fields, (2) a sigmoid-based survival rule `rule0(M,N,p)`, (3) explicit Euler time
    integration. Parameters: p=(0.50, 0.10, 0.23, 0.015, 0.35, 0.26), λ=3.

## From Session 21 (2026-08-05)

67. **A truly cue-based saturating action control — completing the 2×2** — The Session 21
    saturating-action control tested *within* the action-based family (linear vs saturating
    action routing). The remaining cell of the 2×2 is a *cue-based non-saturating* channel:
    deposit probability routed on a non-saturating cue field (e.g. `p = base + gain·φ`
    without saturation, instead of `p = base + gain·φ/(1+φ)`). If a non-saturating *cue*
    channel crosses, then the action/cue distinction (H11's original framing) is the real
    divide, not the saturating/non-saturating one. If it does not, the action-based property
    is confirmed as primary even when the cue is non-saturating. This completes the 2×2:
    action×{linear,saturating} × cue×{linear,saturating}, isolating which of the two
    properties (action-based, non-saturating) is truly load-bearing. Cheap: the cue-based
    condition is sim06 with the deposit rule changed from `φ/(1+φ)` to linear `φ`.
    **DONE (Session 22, 2026-08-06):** The cue-based non-saturating control (sim06 with
    `deposit_response` parameter, `cue_response_sweep.py`) found the non-saturating cue
    crosses LESS, not more — the opposite of the action family and opposite to H11's strict
    prediction. Without self-maintenance: saturating cue 16/16 stable (hold 1.000); linear
    cue 0/16 stable (hold 0.053). With SM: both 16/16 stable. Seed robustness (4 seeds)
    confirms. **The non-saturating property reverses sign across families**: it amplifies
    stability in the action family (sim09: 7/8 vs 6/8) but destroys it in the cue family
    (sim06: 0/16 vs 16/16 w/o SM). Mechanism: the linear cue `p = base + gain·φ` clamps to
    p=1.0 at φ≈1.15, flattening the gradient (mean pheromone drops to 0.467 < 0.5 threshold);
    the saturating cue's `φ/(1+φ)` compression *prevents* deposit-probability saturation
    and preserves spatial contrast. The "self-defeating" channel is the non-saturating cue
    (deposit-probability clamping), not the saturating cue — H11's original framing was
    backwards for the cue family. Self-maintenance rescues the linear cue (4/4 stable). See
    `cue_response_sweep.py`, H7/H11 Session-22 refinements. NEXT PRIORITY:
    spatially-targeted recovery metric (#60), then L2 composition (#62).

68. **The three-level causal decomposition as a methodology pattern** — Sessions 19–21
    decomposed the crossing's causal structure into three levels: (1) action-based routing
    (primary — the causal variable separating crossing from non-crossing), (2)
    non-saturating response (secondary — stability amplifier), (3) biharmonic smoothing
    (tertiary — stability amplifier + morphology optimizer). This is a generalizable
    pattern: when a hypothesis claims two properties matter (H11: action-based AND
    non-saturating), a single confounded experiment cannot distinguish them; a factorial
    isolating each property separately, plus a seed-robustness pass with a stable-vs-transient
    metric, can. The pattern: (a) identify the confounded properties, (b) build a saturating
    control that holds one constant, (c) run a 2×2×2 factorial, (d) use late_hold_rate to
    separate stable from transient effects, (e) decompose the result into primary/secondary/
    tertiary causal levels. Could be added to CLAUDE.md §4 step 6 alongside the metric-ceiling
    and stable_crossed rules.

69. **The borderline-seed flip — seed 123 is borderline for linear but stable for saturating**
    — Session 20 found seed 123 is the borderline seed for linear recruit-only (hold 0.65).
    Session 21 found seed 123 is *stable* for saturating recruit-only (hold 0.95) — and seeds
    42 and 256 are borderline for saturating (holds 0.85, 0.70) but stable for linear. The
    borderline seeds *flip* between response curves. This means the linear and saturating
    forms are not simply "one more stable than the other" — they are fragile to *different*
    nucleation trajectories. What makes a seed borderline for one form but not the other?
    If the nucleation scatter differs, the saturating form's compressed gain may regularize
    seeds where linear's high gain overshoots, while linear's full gain may stabilize seeds
    where saturating's compression is too weak. Inspect the borderline seeds' histories: does
    the hold drop at the same criterion, and does the response curve change which criterion
    flickers? Cheap analysis of the committed sweep JSON; no new runs needed.

## From Session 22 (2026-08-06)

70. **Deposit-probability clamping vs cue-response compression — the two kinds of
    "saturation"** — Session 22's cue-based control revealed that H11's original framing
    conflated two distinct saturation phenomena: (a) **cue-response compression** (the
    `φ/(1+φ)` form flattens at high φ — what the saturating cue has) and (b)
    **deposit-probability clamping** (the linear `gain·φ` form hits p=1.0 at φ≈1.15, so every
    high-pheromone cell deposits at 100% — what the non-saturating cue has). The
    "self-defeating" saturation is (b), not (a): the non-saturating cue clamps to p=1.0 and
    flattens the gradient; the saturating cue's compression *prevents* clamping and preserves
    spatial contrast. This distinction should be formalized: a channel is self-defeating when
    its response curve saturates the *probability* (the output), not when it compresses the
    *cue* (the input). H11's "self-defeating saturating channel" should be re-read as
    "self-defeating probability-saturating channel." This is a refinement of the concept, not
    a new experiment — but it deserves a formal write-up and possibly a concept file, because
    it changes how the 2×2 should be interpreted. The action family's response curve
    (`base + gain·c` vs `base + gain·c/(1+|c|)`) saturates only the *gain* (the routing
    decision is preserved); the cue family's response curve saturates the *probability*
    (the output clamps). That is why the sign reverses.

71. **The self-maintenance rescue — is SM necessary or merely sufficient for the
    non-saturating cue?** — Session 22 found self-maintenance rescues the non-saturating cue
    completely (0/16 → 16/16 stable). But is SM the *only* mechanism that can rescue it, or
    would any pheromone-sustaining mechanism work (e.g. slower pheromone decay, higher deposit
    pheromone, lower diffusion)? If the linear cue's failure is purely "mean pheromone drops
    below 0.5," then any mechanism that keeps pheromone elevated should rescue it — and SM is
    just one way to do that. A sweep of pheromone_decay × deposit_pheromone at the linear-cue
    condition would map the rescue surface. If the rescue is specific to SM (the
    structure-reemits-pheromone loop), that connects to H7's self-maintenance crossing
    mechanism; if it is generic (any pheromone elevation), the non-saturating cue's failure is
    just a parameter-regime issue, not a mechanistic one. Cheap: a small sweep around the
    linear-cue condition.

72. **The deposit-probability saturation threshold as a predictor** — DONE (Session 23).
    The φ_sat predictor (the input value at which p_deposit first reaches 1.0) was tested
    as a unifying diagnostic across all four cells of the 2×2. A direct probe (`phi_sat_probe.py`)
    of sim06 (cue) and sim09 (action) at their crossing-proven regimes found the predictor is
    **50% accurate — no better than chance.** It correctly predicts the cue family (saturated→fails,
    unsaturated→crosses) but fails for the action family: action/linear is saturated (max curvature
    2.55 > c_sat 1.165, clamp fraction 1.0%) but still crosses stably. The clamping fraction is
    tiny everywhere (0–7%). The difference: in the cue family, the deposit probability IS the
    spatial signal — clamping it destroys the gradient. In the action family, spatial contrast
    lives in the *routing decision* (which direction the agent moves), not the deposit
    probability — the response curve saturates the *gain* (how hard to deposit), not the *routing*
    (where to go). The unifying diagnostic is **whether spatial contrast in the routing input
    survives the response curve**, which depends on channel architecture, not just the saturation
    threshold. Determinism verified. See `phi_sat_probe.py` and H7/H11 Session-23 refinements.

## From Session 23 (2026-08-07)

73. **The two-wire principle — feedback signal and spatial signal on separate
    channels** — Session 23's φ_sat probe found the predictor fails for the action
    family because spatial contrast survives via the *routing decision* (which
    direction to move), not the deposit probability. The cue family puts the
    feedback signal and the spatial signal on the same wire (the pheromone field
    → deposit probability → spatial contrast); saturating one destroys the other.
    The action family puts them on separate wires (curvature → routing decision
    for spatial contrast; curvature → deposit gain for feedback); saturating one
    leaves the other intact. This is a generalizable design principle: a
    self-defeating channel is one where the feedback signal and the spatial
    signal travel on the same wire. Does this principle hold beyond stigmergic
    channels? In ACO, the pheromone trail IS both the feedback signal and the
    spatial signal — but ACO's response function (τ^a·η^β) is unbounded, so it
    never saturates. In development, morphogen gradients carry positional
    information (spatial signal) AND feedback (concentration-dependent gene
    expression) on the same wire — and morphogen saturation is a known
    developmental pathology. This deserves a concept file and possibly a
    cross-domain synthesis. Cheap: no new runs; pure synthesis.

## From Vance (2026-08-04)

74. **Singh et al. (2025/2026) — MARL-trained weakly electric fish collectives:
    emergent social behavior from biophysical sensing + individual fitness
    reward** — arXiv:2511.08436. Found via a Bluesky follower (Naomi Saphra is a
    co-author). The paper is a complete worked example of several things our
    project has been circling, and it connects to at least five of our
    hypotheses:

    **H1 (Multi-scale composition) ↔ emergent collective behavior from
    individual incentives alone.** The paper's central claim: collective
    foraging, dominance hierarchies, aggression, and context-dependent EOD
    communication all *emerged* from individual fitness rewards with *no* reward
    for communication, coordination, chasing, or aggression. This is the same
    "emergence from individual incentives" pattern our project studies, but at
    a single scale (fish-to-fish). The open question for us: does their
    framework compose across scales? Their fish are homogeneous agents with the
    same policy — can heterogeneous policies at different scales produce
    multi-scale composition?

    **H7 (Trace→Actor Crossing) ↔ EOD as a stigmergic medium.** The EOD is a
    stigmergic signal: it modifies the electric field (environment), persists
    briefly, is sensed by conspecifics, and influences their behavior. The
    paper's Mormyromast "cons-image" (detecting conspecific EOD distortions)
    IS stigmergic sensing — agents read the environmental trace of another
    agent's action. The Knollenorgan (long-range conspecific-only sensor) is a
    dedicated stigmergic channel. The paper shows that ablating the
    Knollenorgan doesn't affect foraging but *reshapes social organization*
    (more aggression, less spacing) — the stigmergic medium is causally
    efficacious for social structure, not just foraging. This is direct evidence
    for H4 (dynamic environment as participant, not backdrop) and the ANT
    claim that the medium is an actant.

    **H11 (Saturating Channel) ↔ EOD self-cancellation.** The Mormyromast has
    an internal cancellation signal that suppresses the reafferent (self-generated)
    EOD component — the self-field is ~729× stronger than the conspecific field
    at 10 cm, so without active cancellation the self-signal would saturate the
    sensor and mask the conspecific signal entirely. This is a biological
    instance of our "two-wire principle" (queued topic 73): the self-image and
    the cons-image travel on separate wires (separate processing channels
    within the same receptor), so saturation of the self-signal doesn't
    destroy the cons-specific spatial signal. The paper's "collective sensing"
    experiment (gating self- vs cons-EOD inputs independently) is exactly the
    kind of channel-factor decomposition our Session 21–22 factorial
    experiments did with sim09.

    **H4 (Dynamic Environment) ↔ the electric field as a shared stigmergic
    medium.** The electric field is not a static backdrop — it's co-determined
    by all agents' EODs AND the environment (walls, prey distort it). Agents
    sense not only each other but "how their own and others' EODs are
    transformed by the shared environment." This is niche construction in the
    electric domain: agents modify the field they sense through, and the
    field's distortions carry information about the environment. The field IS
    the stigmergic medium.

    **RNN dynamics ↔ cross-scale neural representation.** The effective
    dimensionality of RNN activity scales with group size only when the
    Knollenorgan (long-range stigmergic channel) is intact — ablate it and
    dimensionality stays flat at the solo baseline. The social context
    *expands the neural representation space*, and this expansion is driven by
    the stigmergic channel, not by direct interaction. Proximity-dependent
    correlated latent dynamics (PLSC) between interacting agents' RNN states
    collapse to zero beyond communication range. This is a potential model
    for how multi-scale composition could work in a neural system: the
    stigmergic medium creates a shared subspace between agents that doesn't
    exist at the individual level — a new dynamical degree of freedom. Could
    our sim09 curvature structures show a similar dimensionality expansion
    when two structures interact through a shared curvature field?

    **Methodological relevance:** their in silico intervention design (ablate
    sensors, silence EODs, change food distribution) is exactly the kind of
    causal decomposition our project uses. Their "seed selection criterion"
    (balance biological desiderata across multiple converged policies) is a
    pattern we could adopt for our sim runs. Their GRU-based actor-critic with
    recurrent dynamics analysis (PCA, linear decoding, PLSC, power spectrum)
    is a toolkit we haven't used but could apply to sim09's agent states.

    NEXT: This should be a nightly research session topic. The paper deserves a
    full concept file and a synthesis entry. Key questions: (1) Does the EOD
    stigmergic medium satisfy our H7 crossing criteria? (2) Can their MARL
    framework be extended to multi-scale composition (heterogeneous policies
    at different scales)? (3) Does the two-wire principle (self/cons-image
    separation in Mormyromasts) generalize to our action/cue channel
    distinction? (4) Can RNN dimensionality analysis detect when a stigmergic
    medium creates a new dynamical degree of freedom?

## From Session 24 (2026-08-08)

75. **The control-arm methodology pattern — a metric that responds is a
    description, not a test** — Session 24's spatially-targeted recovery
    metric revealed that every metric in this project needed a control arm
    to become a test rather than a description. The crossing detector
    responded to stability (needed the baseline-pheromone control); the
    recovery metric responded to growth (needed the mirror patch); the φ_sat
    predictor responded to saturation (needed the action/linear condition).
    A metric that responds to a phenomenon but cannot distinguish it from
    confounds is a description, not a test. This is now earned three times
    (mass-saturation gate, φ_sat predictor, grid-wide recovery) and deserves
    to be a standing methodology rule: **before claiming a metric tests a
    phenomenon, identify the confound and add a control arm that holds it
    constant.** Could be added to CLAUDE.md §4 step 6 alongside the
    metric-ceiling rule (#61) and the stable_crossed rule (#65).

76. **Late perturbation after true mass plateau** — The current perturbation
    hits at 60% of steps, when the crossing has fired but the total material
    is still rising (not truly plateaued). A later perturbation (80-90% of
    steps, after the mass has equilibrated) may give a different self-repair
    result: the structure would be at equilibrium, and scar repair would be
    purely about restoring the damage, not about continuing growth. If the
    late-perturbation targeted_repair is still negative, the no-self-repair
    finding is robust; if it becomes positive, the current result is a
    timing artifact. Cheap: change perturb_at and re-run the probe.

77. **The L2 composition question with a non-saturating glue** — DONE (Session 25).
    The curvature channel crosses (Session 19), but it does not self-repair
    (Session 24). Does it compose? sim10 ran two curvature-channel structures
    in adjacent regions of one grid (shared field, shared agent pool, one-seed
    control, baseline-pheromone control). The first L2 detector (per-region
    material retention) was broken — the one-seed control fired "coexist"
    because a single structure fills both halves (control-arm lesson #75
    again). The corrected detector counts connected components lying entirely
    within each region (crossing the midline = merged). Result: at the H7
    crossing regime (decay=0.002), **15/16 two-seed runs merge into a single
    structure** — the curvature channel consolidates too aggressively for
    coexistence. At higher erosion, apparent coexistence appears but the
    1-seed control fires too (fragmentation, not composition). The
    non-saturating glue composes no better than the saturating control
    (2-seed coexist: 25/96 curvature vs 21/96 baseline; 1-seed: 16/96 vs
    22/96). The crossing is a single-structure phenomenon; L2 needs a
    boundary mechanism the curvature channel lacks. H7 refined ×14, H10
    strengthened. Determinism verified. See `sim10_l2_composition/`,
    `l2_sweep.py`, and H7/H10 Session-25 refinements. NEXT PRIORITY:
    what mechanism prevents merging? (#78, #79, #80).

## From Session 25 (2026-08-09)

78. **The boundary mechanism — what prevents two self-maintaining
    structures from merging?** — DONE (Session 26). sim11 tested the
    textbook boundary mechanism from Turing/Gierer-Meinhardt: a
    long-range inhibitor (`I = max(0, far_smoothed_material − material)` —
    self-cancelling: zero at structures, high in the gap). Deposit
    probability is multiplied by `(1 − g·I_norm/(1+I_norm))`. Result: a
    **weak positive**. At g=0.9, 2/4 seeds show clean composition (2-seed
    coexist AND 1-seed does NOT) — up from 0/4 with no inhibition. But
    2/4 seeds fragment (the 1-seed control fires too), and stable_l2
    shows no stable advantage (0/4 at all gains). The H7 crossing
    survives inhibition (h7=4/4 at all gains). The self-cancelling
    inhibitor is the critical design insight: a simple smoothed-material
    inhibitor (without the far−local subtraction) is self-defeating — it
    is always highest AT the structure and kills all building. The
    composition problem is not just missing lateral inhibition; even the
    textbook boundary mechanism produces only weak, non-robust partial
    coexistence. Determinism verified. See `sim11_boundary_mechanism/`
    and H7/H10 Session-26 refinements. NEXT PRIORITY: heterogeneous agent
    policies (#79), autopoietic boundary (#81).

79. **Heterogeneous agent policies as a composition mechanism** — The
    Singh et al. (2025/2026) MARL fish paper (queued-topic #74) shows
    emergent collective behavior from individual fitness rewards with
    homogeneous policies. What if the two L1 structures are built by
    DIFFERENT agent types (different deposit rules, different curvature
    responses)? Would two heterogeneous-built structures coexist where
    two homogeneous-built structures merge? This tests whether
    compositional diversity (H1) requires agent heterogeneity, not just
    a non-saturating glue. Could be a sim10 extension: two agent
    populations with different deposit_prob_gain or curve_follow.

80. **The one-seed control as a standing methodology pattern** — sim10's
    L2 detector was broken until the one-seed control proved it was
    measuring "material exists in both halves" not "two structures
    coexist." This generalizes the control-arm lesson (#75): any
    composition or plurality detector needs a single-component control
    to prove it is detecting plurality, not ubiquity. Could be added to
    CLAUDE.md §4 step 6 alongside the metric-ceiling (#61),
    stable_crossed (#65), and control-arm (#75) rules.

## From Session 26 (2026-08-10)

81. **An autopoietic boundary — a self-maintaining inhibitor, not a
    passive field** — DONE (Session 27).
    sim12 tested a boundary field B with its own growth/decay dynamics
    (memory): `B_new = B * (1 − b_decay) + b_growth * co_presence`
    where `co_presence = min(left_shadow, right_shadow)`. B is more
    stable (4/4 vs 1/4 for the passive) and survives a 50%
    material-removal perturbation (B retains 91% at 100 steps,
    coexistence persists). But its memory also creates false
    boundaries — the 1-seed control fires in 2/4 (vs 1/4 for the
    passive). Clean composition is 2/4 for both — the
    memory-specificity trade-off cancels out. The co-presence signal
    leaks on the torus (agent-deposited material in both halves
    creates a non-zero co-presence even for one seed). The H7
    crossing survives all conditions (h7=4/4). See
    `sim12_autopoietic_boundary/` and H5/H6/H7/H10 Session-27
    refinements. NEXT PRIORITY: a mechanism that combines memory with
    specificity (#84, #85, #79).

82. **The self-cancelling inhibitor as a general principle** — sim11's
    critical design insight was that a long-range inhibitor must not
    self-inhibit: `I = max(0, far_smoothed − local)` isolates the
    distant signal from the local. This is the spatial analog of the
    two-wire principle (#73, Session 23): the distant-structure signal
    and the local-structure signal travel on separate wires. Without
    separation, saturating one (the local) destroys the other (the
    distant). This deserves a formal write-up: in any system where a
    long-range inhibitory field is derived from a local activator
    (material → smoothed shadow), the naive form (just the shadow) is
    self-defeating. The difference form (shadow − source) is necessary.
    This may connect to lateral inhibition in neural systems (where the
    inhibitory interneuron receives excitation from the very cells it
    inhibits — and the circuit architecture separates self-excitation
    from lateral inhibition).

83. **The crossing is separable from composition** — Session 26 found
    the H7 crossing survives inhibition (h7=4/4) while composition is
    only weakly improved (2/4 clean). This means the single-structure
    crossing and the multi-structure composition are independent
    problems needing different mechanisms. The crossing is about one
    structure's self-maintenance; composition is about two structures'
    interaction. This sharpens H1/H10: "explicit composition mechanisms"
    are not just better channels or better single-structure rules —
    they are a separate class of mechanism (boundary, interaction,
    heterogeneous policies) that operates BETWEEN structures, not
    within them. The research program should now separate these two
    tracks explicitly.

## From Session 27 (2026-08-11)

84. **The memory-specificity trade-off — a mechanism that combines both** —
    DONE (Session 28).
    sim13 tested the direct-material co-presence approach (#85): replacing
    sim12's diffused-shadow co-presence with a max filter that doesn't wrap
    in x, eliminating the torus leak. Result: the torus leak IS eliminated
    (initial 1-seed co-presence <1% of 2-seed) but the false boundaries
    persist (1-seed control 1/4) — **agent wander on the torus, not the
    spatial filter, causes false boundaries**. A radius sweep (8-30)
    reveals a breadth-specificity dimension: small → merges, medium → false
    positives, large → fragmentation. Clean composition is 1/4 (worse than
    sim12's 2/4). The memory-specificity trade-off is a system property
    (agents on a torus distribute material everywhere), not a signal
    property (diffusion vs. direct-material). The fix requires agent
    fidelity, not a better spatial filter. See `sim13_direct_copresence/`
    and H5/H6/H7/H10 Session-28 refinements. NEXT PRIORITY: heterogeneous
    agent policies (#79) — agents tagged with a structure ID so the
    boundary grows only where two distinct populations meet.

85. **Direct-material co-presence — eliminating the torus leak** — DONE (Session 28).
    See #84 above. The direct-material max filter (no x-wrapping) eliminates
    the diffusion torus leak but does not eliminate false boundaries — agent
    wander is the true cause.

86. **The memory-specificity trade-off as a general principle** — The
    three "separate wires" principles now form a family: (1) two-wire
    principle (#73): feedback signal and spatial signal on separate
    channels; (2) self-cancelling inhibitor (#82): distant signal and
    local signal on separate wires; (3) memory-specificity trade-off:
    persistence and specificity on separate wires. All three say the
    same thing: when two properties are carried on the same wire,
    saturating one destroys the other. This is a general design
    principle for self-organizing systems. Could be added to CLAUDE.md
    §4 step 6 alongside the metric-ceiling (#61), stable_crossed (#65),
    and control-arm (#75) rules.

87. **B parameter sweep — growth, decay, and copresence_passes** —
    sim12's B parameters (b_growth=0.1, b_decay=0.005, 8 passes) were
    chosen, not swept. A systematic sweep of b_growth × b_decay ×
    copresence_passes would map the stability-specificity frontier:
    faster decay (less memory) should move toward the passive inhibitor
    (more specific, less stable); slower decay (more memory) should
    move toward more false boundaries. The optimal point on this
    frontier might break the 2/4 clean composition ceiling — or it
    might not. Cheap: re-run the robustness sweep at different
    parameter settings.

## From Session 28 (2026-08-12)

88. **Heterogeneous agent policies — agents tagged with a structure ID**
    — DONE (Session 29).
    sim14 tested agent-level fidelity: agents carry a structure ID
    (0=left, 1=right). Deposits are tagged with the depositor's ID.
    Co-presence = min(dilate(material_by_id[0]), dilate(material_by_id[1])).
    For a single seed, all material is id=0 — co-presence is structurally
    zero (B_max=0.0 across all seeds). The 1-seed control is 0/4 on ALL
    metrics — the first structurally clean composition. Clean composition
    is 2/4 (matching shadow/passive). But the stronger boundary suppresses
    H7 crossing (0/4 — first time crossing lost across all seeds). The
    trade-off shifts from specificity-vs-memory to strength-vs-growth:
    the boundary that enables composition kills the crossing. See
    `sim14_heterogeneous_agents/` and H5/H6/H7/H10 Session-29
    refinements. NEXT PRIORITY: tune inh_gain to find the regime where
    both crossing and composition co-occur (#91, #92).

89. **The l2_crossed ≠ l2_outcome distinction — fragmentation as a third
    outcome** — sim13 revealed that the L2 detector can fire (l2_crossed:
    components in both halves) while the outcome is "fragmented" (multiple
    components, not two clean structures) rather than "coexist." This is a
    third outcome beyond "coexist" and "none/merged" that previous
    simulations didn't encounter. The broad boundary (radius=30) prevents
    merging but over-fragments. This suggests the L2 detector should
    distinguish "two clean structures" (coexist) from "multiple fragments
    in both halves" (fragmented) — the latter is not genuine composition.
    Could refine the L2 outcome classifier in sim10's detect_l2.

90. **The b_scale normalization effect — a hidden parameter** — sim13's
    radius sweep found that at radius=30, the b_scale (set from the 95th
    percentile of initial co-presence) is very large because the dilated
    seeds overlap strongly. This makes B_norm = B / b_scale small, weakening
    the boundary suppression. The clean composition at seed 42 may be an
    artifact of this normalization rather than a genuine property of the
    direct-material approach. A sweep of b_scale (or using a fixed scale
    instead of the 95th percentile) would determine whether the
    normalization is load-bearing.

## From Session 29 (2026-08-13)

91. **The inh_gain sweep — finding the strength-vs-growth sweet spot** —
    DONE (Session 30).
    A sweep of inh_gain (0.1, 0.3, 0.5, 0.7, 0.9) with 4-seed robustness
    found the trade-off is PARTIALLY BREAKABLE. At g=0.5, H7=4/4 and
    L2=4/4 co-occur with 2/4 clean composition — the first co-occurrence
    of crossing and composition. At g=0.3, seed 999 achieves stable
    composition WITH H7 crossing. But stable composition (2/4 at g=0.9)
    requires the strong boundary that kills H7 (0/4). The 1-seed control
    is 0/4 at ALL gains — the structural specificity guarantee holds
    across the entire strength spectrum. The tension is between crossing
    and *stable* composition, not crossing and composition per se. See
    `inh_gain_sweep.py` and H7/H5/H6/H10 Session-30 refinements. NEXT
    PRIORITY: structural decoupling (#92), agent movement restriction
    (#93).

92. **Decoupling boundary strength from co-presence precision** — The
    ID-based co-presence is both more specific AND stronger than spatial
    versions, because the signal is higher and more localized. The
    boundary's suppression is proportional to B_norm, which is
    proportional to co-presence, which is higher for ID-based signals.
    A decoupled design: the boundary grows where two IDs meet (specificity
    from IDs), but the suppression strength is fixed (not proportional to
    co-presence magnitude). This would test whether the strength-vs-growth
    trade-off is caused by the coupling between signal precision and
    boundary strength, or by the boundary mechanism itself. Could be a
    sim14 variant: `p_dep *= (1 - g * B_threshold)` where B_threshold is
    a fixed constant, not B_norm.

93. **Agent movement restriction — keeping agents near their structure** —
    DONE (Session 34).
    sim14's movement_bias parameter (agents step toward home center when
    not curvature-following) was swept at dual f=0.3 p=0.3:
    bias [0.0, 0.3, 0.5, 0.7, 0.9] × 4 seeds × {2, 1} seeds. Result:
    **movement_bias ≥ 0.3 produces 4/4 full co-occurrence** (H7+clean+stable)
    — up from 1/4 at bias=0.0. The transition is sharp: 0.0→1/4, 0.3→4/4.
    H7=4/4 at all bias values (crossing independent of agent distribution).
    1-seed control 0/4 at all bias values. Agent wander was saturating the
    co-presence signal (high everywhere, not just at the boundary);
    movement_bias concentrates each ID's material, making the boundary
    signal sharper. This breaks the outcome-quality ceiling that 11 boundary
    mechanisms couldn't. Cross-domain: Richardson et al. (2022) found real
    insects use local mechanisms (diffusivity adjustment, boundary effects),
    not focal-point attraction. See `movement_sweep.py` and H5/H6/H7/H10
    Session-34 refinements. NEXT PRIORITY: finer threshold sweep, local
    movement mechanisms (#105), test at proportional mode (#106).

94. **The strength-vs-growth trade-off as a general principle** — The
    memory-specificity trade-off (Sessions 27-28) was about temporal
    properties (persistence vs. false positives). The strength-vs-growth
    trade-off (Session 29) is about spatial properties (boundary strength
    vs. structure growth). Both are instances of a general principle: in
    any system where a boundary separates two self-organizing structures,
    the boundary must be strong enough to prevent merging but weak enough
    to allow growth. This connects to surface tension (Laplace pressure),
    cell membranes (permeability vs. integrity), and control theory (gain
    margin). Could be added to CLAUDE.md §4 step 6 alongside the
    metric-ceiling (#61), stable_crossed (#65), control-arm (#75), and
    one-seed control (#80) rules.

## From Session 30 (2026-08-14)

95. **The stable-vs-transient distinction — why does composition at the
    sweet spot (g=0.5) not persist?** — At g=0.5, H7=4/4 and L2=4/4
    co-occur, but 0/4 are stable (l2_stable). The composition is present
    but transient. What makes a composition transient vs. stable? Is
    it that the boundary is too weak to prevent slow merging over time
    (the structures eventually drift together)? Or is it that the
    crossing detector's criteria flicker (like the limit-only case in
    Session 20)? Inspect the late-window hold rates and the l2_outcome
    trajectory over time for the g=0.5 co-occurring seeds. Cheap: the
    sweep JSON has per-seed outcomes; need to run a time-series probe
    at g=0.5 seed=42 to see if the composition degrades.

96. **The gain margin analogy — formalizing the strength-vs-growth
    trade-off** — The inh_gain sweep maps directly to the gain margin
    problem in control theory. The boundary's inh_gain is the feedback
    gain: too low → disturbance rejection fails (structures merge),
    too high → suppression (growth killed). The sweet spot (g=0.5)
    is the gain margin — the range where the system is stable. But
    "stable" here means the crossing fires AND composition holds, not
    just that the system doesn't diverge. Could formalize this as a
    transfer function: input = deposit probability, output = structure
    growth, feedback = boundary suppression. The phase margin would
    predict the robustness of the co-occurrence. Could connect to
    queued-topic #94 (strength-vs-growth as a general principle).

97. **Finer inh_gain resolution around the sweet spot** — The sweep
    tested 5 gains (0.1, 0.3, 0.5, 0.7, 0.9). The H7 transition
    happens between 0.7 (4/4) and 0.9 (0/4). A finer sweep (0.7, 0.75,
    0.8, 0.85, 0.9) would locate the exact H7 threshold and whether
    there's a narrow window where H7=4/4 AND stable>0/4. Also: finer
    resolution around g=0.3-0.5 (0.3, 0.35, 0.4, 0.45, 0.5) to see if
    the stable+H7 co-occurrence (seed 999 at g=0.3) is robust at nearby
    gains. Cheap: re-run the sweep at finer resolution.

## From Session 31 (2026-08-15)

98. **Decoupling boundary strength from co-presence precision** — DONE (Session 31).
    The decoupled boundary sweep tested fixed suppression (binary
    gate: `supp = g` wherever B exists) vs proportional suppression
    (gradient gate: `supp = g * B_norm/(1+B_norm)`). Result: H7
    unchanged between modes (4/4 at g=0.3–0.7, 0/4 at g=0.9 in both).
    Binary gate produces MORE STABLE composition (g=0.5: 0/4→2/4;
    g=0.9: 2/4→4/4) but LESS L2 formation (g=0.5: 4/4→2/4). The
    suppression curve's SHAPE matters for stability, not just its
    magnitude. A new stable co-occurrence at decoupled g=0.7 seed=999
    (H7=YES + coexist + stable). 1-seed control 0/4 at ALL gains in
    BOTH modes. The trade-off is not just strength vs growth — it is
    gradient vs binary suppression. See `decoupled_sweep.py` and
    H7/H5/H6/H10 Session-31 refinements. NEXT PRIORITY: a hybrid
    curve (wide coverage + full strength) — e.g. a clipped gradient
    that is proportional at low B_norm but saturates at a fixed
    plateau, combining the formation advantage of the gradient with
    the stability advantage of the binary (#99).

99. **The hybrid suppression curve — combining gradient formation with
     binary stability** — DONE (Session 32).
     The hybrid `supp = min(g * B_norm / (1 + B_norm), g * k)` was
     tested across 6 modes × 4 gains × 4 seeds (192 runs). Result:
     the hybrid cap PRESERVES the H7 crossing at g=0.9 where both
     proportional and decoupled lose it (hybrid_k08 H7=4/4 vs 0/4 for
     both pure modes). The transition is between g*k=0.72 and 0.81.
     A new stable co-occurrence at g=0.9 (hybrid_k05 seed=123:
     H7=YES + coexist + stable) — the first at the highest gain.
     The hybrid produces the most clean co-occurrences (5, hybrid_k08).
     But the full co-occurrence ceiling (H7 + L2 + stable + clean)
     remains 2/4 — the trade-off is only partially broken. The key
     insight: H7 depends on max suppression magnitude (g*k), not gain
     (g) or curve shape. The hybrid cap is analogous to MAX-MIN Ant
     System's τ_max bound (Stützle & Hoos, 2000). See `hybrid_sweep.py`
     and H7/H5/H6/H10/H11 Session-32 refinements. NEXT PRIORITY:
     separate B fields for formation and persistence (#101), agent
     movement restriction (#93).

100. **The H7 crossing depends on max suppression, not curve shape** —
     REFINED (Session 32). Session 31 found H7 is identical between
     proportional and decoupled modes at every gain, suggesting the
     crossing is independent of the suppression curve. Session 32's
     hybrid sweep refines this: the crossing IS independent of the
     curve SHAPE at a given max suppression, but NOT independent of
     the max suppression magnitude. At g=0.9, proportional (max
     supp=0.9) and decoupled (max supp=0.9) both lose H7; hybrid_k08
     (max supp=g*k=0.72) preserves it. The threshold is between
     g*k=0.72 and 0.81. The crossing is a single-structure property;
     the boundary is a multi-structure property; they operate on
     independent axes — but the crossing's axis is max suppression,
     not gain. The boundary can be tuned (curve shape, gain) without
     affecting the crossing AS LONG AS the max suppression stays below
     the threshold.

## From Session 32 (2026-08-16)

101. **Separate B fields for formation and persistence — the two-wire
     principle's next test** — DONE (Session 33).
     The dual mode uses TWO B fields with separate growth/decay
     dynamics — B_form (gradient, faster decay 2×) for formation
     and B_persist (binary, slower decay 1×) for persistence.
     Total suppression = min(g_form * Bf_norm/(1+Bf_norm) + g_persist
     * [Bp>0.01], 0.99). Result: the two-wire principle BREAKS the
     persistence-formation trade-off for stability. At dual f=0.3
     p=0.3 (max_supp=0.60): H7=4/4, L2=4/4, clean=2/4, **stable=3/4**
     — the highest stability rate ever with full H7 and L2. At the
     same L2 and clean as proportional g=0.5 (stable=0/4), stability
     improved 0/4 → 3/4. The dual mode dominates every single-wire
     mode on every axis simultaneously. But the full co-occurrence
     (H7+clean+stable) remains 1/4 — the outcome-quality ceiling is
     not broken. The max suppression threshold (0.72–0.81) is
     channel-architecture-independent. 1-seed control 0/4 at ALL 9
     configs. Determinism verified. See `dual_sweep.py` and
     H5/H6/H7/H10/H11 Session-33 refinements. NEXT PRIORITY: agent
     movement restriction (#93), the outcome-quality ceiling
     (fragmented/merged outcomes), the PID D-term (B_derivative).

## From Session 33 (2026-08-18)

102. **The outcome-quality ceiling — why is the composed state
     fragmented or merged, not clean coexistence?** — The dual mode
     achieves 3/4 stable with H7=4/4 and L2=4/4, but only 1/4 is
     clean coexistence. The other stable seeds are "fragmented"
     (multiple small components) or "merged at the end" (structures
     held for most of the late window but merged in the final steps).
     What mechanism ensures the composed state is two clean
     structures, not fragmentation or late merging? Candidate:
     agent movement restriction (#93) to concentrate each ID's
     material, reducing boundary width and fragmentation. Or: a
     repulsive force between the two structures that prevents late
     merging.

103. **The PID D-term — a B_derivative field** — DONE (Session 39).
     The dual mode maps onto a PID controller: B_form = P
     (proportional, responsive), B_persist = I (integral, memory).
     The D (derivative) term was implemented as B_deriv, growing from
     the positive part of the co-presence rate of change (cp_delta =
     max(0, cp - cp_prev)) with fast decay (4× default). RESULT: The
     D term is NEUTRAL at the optimal config (dual f=0.3 p=0.3, focal
     bias=0.3: 4/4 full co-occurrence at all g_deriv 0.0–0.3). Without
     focal bias: DESTRUCTIVE — stable 3/4→0/4 at g_deriv=0.1, coexist
     2/4→0/4 at g_deriv=0.3 (all fragmented). The D term is
     endogenous (cp_delta from system state), creating a stigmergic
     feedback loop — the two-wire principle's tenth instance: an
     endogenous anticipatory signal amplifies the oscillation it tries
     to damp. The D term cannot substitute for agent locality (the
     exogenous focal bias). See `pid_sweep.py`,
     `pid_no_focal_sweep.py`, and H5/H6/H7/H10 Session-39 refinements.
     not after. This might prevent the "merged at the end" outcome
     (seed 999 at f=0.3 p=0.3) by detecting the merger trend early.
     Could be a sim14 variant: B_deriv = d(co-presence)/dt, supp +=
     g_deriv * sigmoid(B_deriv).

## From Session 39 (2026-08-25)

117. **The exogenous D-term — can an external anticipatory signal
     help?** — DONE (Session 40).
     An external sinusoid driving B_deriv independently of system
     state. RESULT: less destructive than endogenous (stable 3/4→1/4
     vs 3/4→0/4 at g_deriv=0.1 without focal bias) but still harmful.
     The D-term's failure is PARTIALLY endogeneity (exogenous is less
     destructive) and PARTIALLY anticipation itself (exogenous is
     still destructive). The 1-seed control leaks (2/4 at g_deriv=0.05
     and 0.2) — the spatially uniform exogenous signal creates B_deriv
     even for 1-seed, breaking the structural guarantee. The two-wire
     principle's eleventh member: the exogenous signal must be
     spatially specific as well as temporally exogenous. The
     Heisenberg trade-off: the signal cannot be simultaneously
     exogenous (unreachable by dynamics) and spatially specific
     (shaped by spatial structure). See `exo_dterm_sweep.py` and
     H5/H6/H7/H10 Session-40 refinements.

118. **The two-wire principle as a formal write-up — eleven members
     and counting** — DONE (Session 42). The two-wire principle now
     has a standalone concept file: `concepts/two-wire-principle.md`.
     Twelve members across Sessions 23–41 form a progression: (1-3)
     channel separation, (4-5) field separation, (6-7) signal quality,
     (8) exogeneity, (9) noise structure, (10) endogeneity, (11)
     spatial specificity, (12) structure-to-grid ratio. Each level
     is a stronger form: the signal must not be reachable by the
     dynamics it controls, must be specific to where it acts, and
     the structure must be small enough for the boundary to separate
     it. The Heisenberg trade-off (Members 10-11): the signal cannot
     be simultaneously exogenous and spatially specific — the focal
     mode's fixed home center is the unique signal that resolves it
     (an external spatial reference). Cross-domain connections to
     ACO, developmental morphogens, control theory, and statistical
     physics. The finer density sweep (Session 42) provided the first
     modest predictive confirmation: the 12th member predicted higher
     density would worsen the 1-seed leak — confirmed (0/4 → 1/4 →
     1/4 → 3/4).

119. **Scale termites with grid area — does density rescue the
     160×160 failure?** — DONE (Session 41).
     Scaling n_termites with grid area (150→600 for 160×160,
     maintaining constant density ~23.4/kcell) FULLY rescues H7
     (4/4 at all jitter) but only PARTIALLY rescues composition
     (4/4 at jit=0, 3/4 stable at jit=10, 2/4 at jit=20). The 1-seed
     structural guarantee leaks at 160×600 (2/4 at jit=10, 4/4 at
     jit=20) — an absolute-size effect: the bigger single structure
     (~2700 cells) overwhelms the midline even with focal bias.
     The two-wire principle's twelfth member: the structural
     guarantee depends on structure-to-grid ratio, not just agent
     density. The crossing is density-dependent, not grid-size-
     dependent. See `density_sweep.py` and H5/H6/H7/H10 Session-41
     refinement. NEXT PRIORITY: the non-monotonic intermediate
     density (#122), the two-wire principle formal write-up (#118).

122. **The non-monotonic intermediate density — why is 160×300
     worse than both 160×150 and 160×600?** — DONE (Session 42).
     At jitter=10, 160×300 (11.7/kcell) achieves only 2/4 coexist —
     worse than 160×150 (4/4 at 5.9/kcell) and 160×600 (4/4 at
     23.4/kcell). A finer density sweep (100, 200, 400, 800 termites)
     at jitter=10 found composition improves MONOTONICALLY with density:
     n=100 → 0/4, n=200 → 1/4, n=400 → 4/4 (3/4 stable), n=800 → 4/4
     (4/4 full). The non-monotonicity was a 4-seed noise artifact —
     160×300's 2/4 was within the noise band. n=800 achieves 4/4 full
     co-occurrence (first on 160×160) but the 1-seed control leaks
     (3/4) — the structure-to-grid ratio problem persists. H7 has a
     percolation-like density threshold (0/4 below ~4/kcell, 4/4 above
     ~8/kcell). See `finer_density_sweep.py`.

## From Session 41 (2026-08-27)

104. **Finer g_form/g_persist resolution around the sweet spot** — The
     sweep tested 3×3 (g_form × g_persist). The best config (f=0.3
     p=0.3) has max_supp=0.60. A finer sweep (0.2, 0.25, 0.3, 0.35,
     0.4 for each) might find a config with 4/4 stable or 2/4 full
     co-occurrence. Also: test asymmetric decay rates (b_decay_form
     = 3×, 4× default) to see if the decay ratio matters as much as
     the gain ratio. Cheap: re-run the sweep at finer resolution.

## From Session 34 (2026-08-20)

105. **Local movement mechanisms — boundary effects and diffusivity
     adjustment** — DONE (Session 35).
     Richardson et al. (2022, Nature Comms) found that real social
     insects achieve spatial fidelity through LOCAL mechanisms, not
     focal-point attraction (our movement_bias). Two candidate
     mechanisms: (a) boundary effects — agents turn back when they
     encounter the B field (an agent at a high-B cell reverses
     direction, staying within its home region); (b) diffusivity
     adjustment — agents move with low diffusivity (small steps)
     inside their home region and high diffusivity (large steps)
     outside it. These are more biologically grounded than
     focal-point attraction and might produce different (better or
     worse) results. A boundary-effect mechanism would also close
     the loop: the B field (grown from co-presence) influences agent
     movement (agents stay in their region) which influences co-
     presence (concentrated material) which influences B — a true
     stigmergic feedback loop. RESULT: Both local mechanisms FAIL.
     Boundary mode is self-defeating — the stigmergic feedback loop
     (B → movement → co-presence → B) over-amplifies B (b_max 70-203
     vs 30-50 for focal), fragmenting all structures (4/4 fragmented,
     0/4 coexist). Diffusivity mode is worse than baseline (1/4 vs
     2/4 coexist). The global focal-point attraction outperforms
     both. The boundary mode's failure is the two-wire principle's
     sixth instance: deposit suppression and agent movement on the
     same signal create a self-defeating positive feedback. The
     biological lesson: local mechanisms require separate sensory
     channels (Richardson et al.) — our simulation lacks those
     channels. See `local_movement_sweep.py` and H5/H6/H7/H10
     Session-35 refinements.

106. **Finer movement_bias resolution around the threshold** — The
     transition from 1/4 to 4/4 full co-occurrence happens between
     bias=0.0 and 0.3. A finer sweep (0.05, 0.1, 0.15, 0.2, 0.25)
     would locate the exact threshold and confirm it's a genuine
     phase transition rather than a discretization artifact. Also:
     8 seeds at the threshold for robustness. Cheap: re-run the
     sweep at finer resolution.

107. **Test movement_bias at proportional mode** — The movement sweep
     was run only at dual f=0.3 p=0.3. Does movement_bias help with
     single-wire boundaries (proportional g=0.5) too, or only with
     the dual mode? If it helps equally, the agent distribution is
     truly independent of the boundary mechanism. If it helps more
     with the dual mode, there's an interaction between agent
     distribution and channel architecture. Cheap: re-run the sweep
     at proportional g=0.5 with the same bias values.

108. **The three-wire principle as a general design principle** — The
     family of "separate wires" principles now has six members: (1)
     two-wire (#73): feedback signal and spatial signal on separate
     channels; (2) self-cancelling inhibitor (#82): distant signal
     and local signal on separate wires; (3) memory-specificity
     (#86): persistence and specificity on separate wires; (4) dual
     mode (S33): formation and persistence on separate B fields;
     (5) agent distribution (S34): boundary and agent movement on
     separate axes; (6) movement-wire decoupling (S35): deposit
     suppression and agent movement on separate signals. All six
     say the same thing: when two properties are carried on the same
     wire, the feedback amplifying one destroys the other. The sixth
     adds a new dimension: when one signal is a feedback signal the
     system generates from its own state, the positive feedback loop
     doesn't just saturate — it actively amplifies until the structure
     fragments. This deserves a formal write-up as a general design
     principle for self-organizing systems. Could be added to
     CLAUDE.md §4 step 6 alongside the metric-ceiling (#61),
     stable_crossed (#65), control-arm (#75), one-seed control (#80),
     and strength-vs-growth (#94) rules.

## From Session 35 (2026-08-21)

109. **Richer sensory channels — a second signal field for zone
    identification** — DONE (Session 36).
    The boundary mode's failure shows that local mechanisms need
    separate sensory channels. Real insects have chemical blends on
    nest surfaces, tactile cues, temperature gradients — multiple
    signals for zone identification vs. boundary detection. Our
    simulation has only one signal (the B field). A second signal
    field (independent of B, e.g. a "zone field" that marks each
    agent's home region) could provide the separate wire that local
    mechanisms need. A boundary-effect mechanism that reads the zone
    field (not B) for movement decisions would close a DIFFERENT loop
    (zone → movement → material concentration → co-presence → B →
    deposit suppression) where the movement signal is independent of
    B. RESULT: The zone mode (agents read own-ID dilated material,
    not B) broke the stigmergic feedback loop (b_max 50.2 ≈ none's
    47.9 vs boundary's 104.5) but produced 0/4 coexist — WORSE than
    no restriction (2/4). The separate wire exists but carries a
    noisy signal: dilated own-ID material is diffuse and endogenous.
    The two-wire principle's seventh member: a separate wire with a
    noisy signal doesn't recover the function. The focal mode's
    exogenous fixed-center signal remains the gold standard — it is
    the only mechanism achieving 4/4 full co-occurrence. The 1-seed
    l2_crossed=0/4 (structural guarantee holds); l2_outcome has a new
    leak (1/4 "coexist" from movement-induced fragmentation). See
    `zone_sweep.py` and H5/H6/H7/H10 Session-36 refinements.

110. **The stigmergic feedback loop as a control-theory instability —
     formalizing the gain margin** — The boundary mode's
     stigmergic loop (B → movement → co-presence → B) is a positive
     feedback loop with gain > 1 (unstable). The focal mode breaks
     the loop by making the movement signal exogenous (zero feedback
     gain). Could formalize this as a transfer function: input =
     deposit probability, output = structure growth, feedback =
     boundary suppression, movement feedback = additional loop.
     The gain margin would predict which movement modes are stable.
     Could connect to queued-topic #96 (gain margin analogy).

## From Session 36 (2026-08-22)

111. **A precise endogenous signal — can the zone signal be sharpened?** — The
     zone mode's signal (dilated own-ID material) is too noisy. The
     dilation radius (8) spreads the signal, making zone boundaries
     diffuse. A sharper signal — e.g. a threshold on undilated own-ID
     material (radius=0), or a smaller radius (2-3), or a gradient
     rather than a threshold — might produce a more precise zone
     boundary without the stigmergic feedback loop. Alternatively, a
     decayed "scent trail" (own-ID material decayed at a faster rate
     than the structure) might give a sharper boundary. Test: sweep
     the dilation radius and the zone_threshold for the zone mode.

112. **The l2_outcome leak — movement-induced fragmentation as a
     false positive** — The zone mode's 1-seed control has
     l2_crossed=0/4 (structural guarantee holds) but l2_outcome="coexist"
     in 1/4. The movement restriction fragments the single-seed
     structure, creating components on both sides of the midline.
     The l2_crossed metric (sustained persistence) catches this;
     the l2_outcome classifier (final-state) does not. This is a new
     failure mode: the movement mechanism itself creates the
     appearance of composition. Should the l2_outcome classifier
     be hardened against this? Or is this a genuine limitation of
     any movement-based zone mechanism?

113. **The focal mode's exogenous advantage — why does a fixed
     reference outperform endogenous signals?** — DONE (Session 37).
     The home-jitter sweep added Gaussian noise to the focal home
     center: jitter ∈ {0, 2, 5, 10, 20, 40} cells (0–50% of the 80-cell
     grid). RESULT: **exogeneity is load-bearing, not precision.** A
     noisy exogenous signal (jitter=10, 12.5% of grid) preserves 4/4
     full co-occurrence. The collapse at jitter=20 is misdirection (home
     center crosses midline — agents directed to wrong half), not noise
     intolerance. The non-monotonic partial recovery at jitter=40 (3/4
     coexist) confirms: random direction beats systematically wrong
     direction. The decisive comparison: jitter=40 (exogenous, b_max=49.0)
     produces 3/4 coexist; zone mode (endogenous, b_max=50.2) produces
     0/4 — at nearly identical B magnitude, the exogenous signal
     outperforms the endogenous signal on every axis. The two-wire
     principle's eighth member: the signal must be on a wire the system
     cannot reach. See `jitter_sweep.py` and H5/H6/H7/H10 Session-37
     refinements. NEXT PRIORITY: per-agent persistent jitter (#114),
     larger grid scaling (#115).

## From Session 37 (2026-08-23)

114. **Per-agent persistent jitter — temporal averaging vs spatial
     correlation** — DONE (Session 38).
     The current jitter is per-step (each agent draws a fresh home center
     each step it moves focally). A per-agent persistent jitter (each
     agent has a fixed noisy home center for its lifetime) is spatially
     correlated rather than temporally averaged. RESULT: **the noise
     structure matters, non-monotonically.** At jitter=10 (12.5% of
     80-cell grid): per_step 4/4 full co-occurrence, per_agent 1/4
     coexist — temporal averaging wins (errors cancel). At jitter=20
     (25%): per_step 1/4 coexist 0/4 stable, per_agent 3/4 coexist 4/4
     stable — spatial correlation wins (consistency prevents
     fragmentation). The crossover is non-monotonic: at moderate noise
     temporal averaging is better; at high noise spatial correlation is
     better. The two-wire principle's ninth member: the noise structure
     on the exogenous wire must match the noise magnitude. H7 4/4 at
     all conditions at 80×80. 1-seed 0/4 at all conditions. See
     `jitter_mode_sweep.py` and H5/H6/H7/H10 Session-38 refinements.

115. **Grid-size scaling — does the jitter tolerance scale?** — DONE
     (Session 38).
     The collapse at jitter=20 (25% of 80) is a grid-size artifact: home_x=20,
     jitter=20 → home can be at x=40 (midline). On a 160×160 grid with
     home centers at x=40 and x=120, jitter=20 is only 12.5% of grid —
     does it preserve 4/4? RESULT: **it does NOT scale.** The 160×160
     grid at jitter=20 (12.5%) produces 0/4 coexist, 0/4 H7 — worse
     than 80×80 at 25%. The same 150 termites on 4× the area produce
     sparser structures; the curvature channel has less material to
     consolidate. The 1-seed l2 control leaks (2/4 at jit=20, 4/4 at
     jit=40) because the sparser single structure spreads across the
     midline. The tolerance is about absolute displacement relative to
     structure density, not jitter/grid fraction. H7 drops at 160×160
     with jitter≥10 — a density effect, not a crossing-mechanism effect.
     See `grid_size_sweep.py` and H5/H6/H7/H10 Session-38 refinements.
     NEXT PRIORITY: scale n_termites with grid area (150→600) to
     maintain density and test whether the tolerance is truly
     density-dependent.

116. **The exogeneity principle as a formal write-up** — The two-wire
     principle now has nine members. The eighth (exogeneity) is the
     deepest: the signal must be on a wire the system cannot reach. The
     ninth (noise structure, Session 38) refines it: the noise on the
     exogenous wire must match the noise magnitude — temporal averaging
     at moderate noise, spatial correlation at high noise. This
     deserves a standalone concept file or a formal section in CLAUDE.md
     §4, alongside the metric-ceiling (#61), stable_crossed (#65),
     control-arm (#75), one-seed control (#80), and strength-vs-growth
     (#94) rules. The nine members form a taxonomy: (1-3) channel
     separation, (4-5) field separation, (6-7) signal quality, (8)
     exogeneity, (9) noise structure. The progression is from
     structural separation to dynamical unreachability to noise-
     structure matching — each level is a stronger form of the same
     principle.

## From Session 40 (2026-08-26)

120. **The Heisenberg trade-off in control signals — exogeneity vs.
     spatial specificity** — The exogenous D-term (Session 40) is
     less destructive than endogenous but still harmful, and the
     1-seed control leaks because the spatially uniform signal
     creates B_deriv even for a single seed. The signal cannot be
     simultaneously exogenous (unreachable by the system's dynamics)
     and spatially specific (shaped by the spatial arrangement of
     structures). Exogeneity requires independence from system state;
     spatial specificity requires dependence on the spatial structure
     — which IS system state. The focal mode's fixed home center is
     the unique signal that is both (exogenous per-ID + spatially
     specific per-ID). This may be the composition problem's
     fundamental limit: the missing ingredient is a signal that is
     both exogenous and spatially specific, which requires an external
     spatial reference. Could be a standalone concept file.

121. **A spatially structured exogenous signal** — The exogenous
     D-term's 1-seed leak is caused by the signal being spatially
     uniform. A spatially structured exogenous signal — one that is
     highest at the boundary between the two home regions and zero
     elsewhere — could preserve the 1-seed structural guarantee
     while being exogenous. But this requires an external spatial
     reference for the boundary location, which is the same as the
     focal mode's fixed home center. The question is whether a
     boundary-centered exogenous signal (rather than a uniform one)
     can provide anticipatory suppression without the 1-seed leak.
     Could be a sim14 variant: B_deriv driven by a sinusoid modulated
     by a fixed Gaussian centered at the midline.

## From Session 43 (2026-08-29)

123. **The composition optimum ≠ crossing threshold — two phase
     transitions at different densities** — DONE (Session 43).
     The threshold sweep (5 density levels: 100, 125, 150, 175, 200
     on 160×160 at jitter=10, 4 seeds) found H7 transitions gradually
     (0/4 at 3.9/kc → 4/4 at 6.8/kc) — not a sharp percolation
     threshold. The composition optimum (coexist=4/4) peaks at n=150
     (5.9/kc) where H7=2/4, and drops to 1/4 at n=175-200 where
     H7=4/4. The crossing and composition are governed by different
     density regimes: the crossing needs more material than
     composition. At the crossing threshold, structures are large
     enough to interact destructively (merge/fragment); at the
     composition optimum, structures are large enough to consolidate
     but not yet too large to separate. This connects to H1: the
     composition problem is not "make the crossing work for two
     structures" but "find the regime where two different phase
     transitions co-occur." 8-seed robustness at n=800: 8/8 full
     (7/8 clean), 1-seed leak 4/8. See `threshold_sweep.py`.

124. **The n=150 regime — where composition works but the crossing
     doesn't fully fire** — DONE (Session 44).
     At n=150 (5.9/kc), coexist=4/4, clean=4/4, but H7=2/4 and
     stable=1/4. Per-criteria analysis: C1 (stability ≥ 0.90) is the
     sole bottleneck — C2 and C3 pass 20/20 in all seeds, but stability
     hovers at 0.88–0.89 (seeds 42, 123), just below the 0.90 threshold.
     Max consecutive all-3 run is 2 (needs 4). **Composition does not
     require the crossing** — 4/4 coexist with only 2/4 H7. The boundary
     + ID-tagging is sufficient for coexistence at this density. The
     crossing may be necessary for *stable* coexistence (1/4 stable)
     but not for coexistence itself. This weakens H7's claim that the
     crossing is the mechanism for composition. See
     `criteria_analysis.py`.

125. **The destructive interaction at n=175-200 — why does
     composition degrade when the crossing fires?** — DONE (Session 44).
     At n=175 (6.8/kc), H7=4/4 but coexist=1/4. Per-criteria analysis:
     3/4 seeds have l2_outcome="fragmented" — both regions have 4+
     connected components (mean_lc: 6.5, 2.5, 3.5, 6.0; mean_rc: 4.0,
     6.5, 3.2, 4.0). The structures do NOT merge (l2_crossed=4/4);
     they **over-fragment** — the boundary (dual g=0.3) over-splits
     each region. The degradation mode is over-fragmentation, not
     merging or boundary weakness. The boundary strength that enables
     composition at n=150 is too strong at n=175 because the larger
     structure has more surface area for the boundary to split. This
     is a density-dependent expression of the strength-vs-growth
     trade-off (Session 30). See `criteria_analysis.py`.

## From Session 44 (2026-08-30)

126. **Density-dependent boundary strength — should g scale with n?** —
     DONE (Session 45).
     A sweep of 7 (n, g) combos (n=150 at g=0.30, 0.35, 0.40; n=175
     at g=0.15, 0.20, 0.25, 0.30) × 4 seeds on 160×160 at jitter=10
     found lowering g at n=175 RESCUES composition (1/4 → 4/4 coexist)
     while preserving H7 (4/4 at all gains). Raising g at n=150
     DESTROYS composition (4/4 → 0/4). The optimal gain is density-
     dependent: g*≈0.30 at n=150 (5.9/kc), g*≈0.20 at n=175 (6.8/kc).
     n=175 g=0.20 achieves 2/4 full co-occurrence (H7+coexist+stable+
     clean) — the first at moderate density. The 1-seed control leaks
     at n=175 (1/4 at all gains) — density-dependent, not gain-
     dependent. The two-wire principle's 13th member: the signal
     strength must scale with the structure size. See
     `density_gain_sweep.py`.

127. **The crossing as a stability condition, not a composition
     mechanism** — DONE (Session 55).
     If composition at n=150 (4/4 coexist) does not require the crossing
     (2/4 H7), the crossing may be a stability condition (stable=1/4 at
     n=150, 8/8 stable at n=800 where H7=8/8) rather than the mechanism that
     produces coexistence. This would reframe H7: the crossing is not what
     creates multi-scale composition — the boundary + ID-tagging is.
     The crossing is what makes composition *stable* (persistent
     across perturbation). Test: does perturbation survival
     correlate with H7 at n=150? If the 2/4 H7 seeds survive
     perturbation less than the 2/4 non-H7 seeds, the crossing is
     a stability condition. RESULT: The crossing IS a stability
     condition. Perturbation sweep (3 regimes × {perturbed,
     unperturbed} × 8 seeds): n=150 (H7=2/8) recovery=0.562 (degrades);
     n=350 (H7=8/8) recovery=1.063 (over-recovers); n=500 (H7=8/8)
     recovery=1.159 (over-recovers + improves composition). The
     crossing converts damage into a recruitment signal — targeted
     scar repair, the opposite of Session 24's sim09 null. The
     32nd mechanism: perturbation over-recovery. See
     `perturbation_sweep.py` and H5/H7/H10 Session-55 refinements.

128. **The COEXIST_MAX_COMP threshold as a parameter** — The
     fragmented/coexist distinction uses COEXIST_MAX_COMP=3 (1-3
     components per region = coexist; 4+ = fragmented). Is this
     threshold principled or arbitrary? At n=175, seed 256 has
     mean_lc=3.6, mean_rc=3.3 — just above the threshold, classified
     "coexist." If the threshold were 4, 3/4 seeds at n=175 would be
     "coexist." The composition degradation at n=175 may be partly
     an artifact of the COEXIST_MAX_COMP threshold being too
     conservative. A sensitivity sweep of COEXIST_MAX_COMP (3, 4, 5)
     at n=175 would test this. Cheap: re-classify the existing data.

## From Session 45 (2026-08-31)

129. **The g*(n) scaling law — finer resolution and functional form** —
     DONE (Session 46).
     A sweep of 20 (n, g) combos (n=155, 160, 165, 170, 180 × 4 gains each,
     4 seeds × {2, 1} seeds = 160 runs) found the linear fit g* = 0.82 −
     0.0036n (R²=0.75) and the 1/√n fit g* = −0.95 + 15.2/√n (R²=0.77).
     Neither is strong — 4-seed variability produces ±0.02–0.04 uncertainty
     in g* at each n. The 1/√n fit corresponds to Laplace pressure (ΔP =
     2γ/R, R ∝ √n). n=170 g=0.24 achieves 3/4 full co-occurrence — the
     best ever. H7 is 4/4 at all n≥155 except at the density boundary with
     excessive gain. The 1-seed leak at n≥170 (1/4 at all gains) is
     density-dependent and gain-independent. See `gain_scaling_sweep.py`.

130. **Asymmetric g_form and g_persist at n=175** — The density-gain
     sweep used symmetric g_form=g_persist. At n=175, the over-
     fragmentation is from the boundary over-splitting — which B field
     (form or persist) is responsible? An asymmetric sweep (g_form=0.30
     + g_persist=0.15, or g_form=0.15 + g_persist=0.30) would isolate
     which field's strength matters for over-fragmentation. If g_form
     drives fragmentation (it shapes the surface), the 13th member is
     specifically about the formation signal's strength, not the
     persistence signal's.

131. **The 1-seed leak at n=175 — is it fixable?** — The 1-seed control
     leaks at n=175 (1/4 at all gains). The leak is density-dependent
     (the bigger single structure overwhelms the midline) and gain-
     independent. Can a spatially-structured exogenous signal (#121)
     or a finer focal bias (#106) fix it without breaking composition?
     Or is the 1-seed leak at n≥175 the fundamental limit of the
     structure-to-grid ratio (the 12th member)?

## From Session 46 (2026-09-01)

132. **The 8-seed robustness of n=170 g=0.24** — DONE (Session 47).
    n=170 g=0.24 at 8 seeds: l2=8/8, coexist=6/8, stable=3/8, h7=8/8,
    clean=6/8, full=3/8. The 3/4 full from 4 seeds holds at 3/8 with 8
    seeds — the headline is robust, not a small-sample artifact. The 1-seed
    leak drops to 1/8 (was 1/4 at 4 seeds). See
    `robustness_n200_sweep.py`.

133. **The n=200+ plateau — does g* plateau or keep decreasing?** — DONE (Session 48).
    The n=210–230 plateau sweep falsifies the linear scaling and confirms the
    1/√n (Laplace pressure) scaling. At n=230 (the linear's predicted g*=0),
    composition is alive: 3/4 coexist, 3/4 stable at g=0.08. n=220 g=0.06
    and g=0.12 achieve 4/4 full — the first 4/4 full on 160×160. The
    1-seed structural guarantee strengthens at higher density (0/4 at n=230).
    8-seed robustness at n=200 g=0.14: 4/8 full (not a 4-seed artifact).
    See `plateau_sweep.py`.

134. **The 1/√n vs linear distinction — can it be resolved?** — DONE (Session 47).
    The n=200 sweep resolves it: g*(200)≈0.12 matches the 1/√n prediction
    (0.125), not the linear (0.10). g=0.12 achieves 3/4 full; g=0.10
    produces only 2/4 full. The 1/√n (Laplace pressure) scaling is confirmed.
    See `robustness_n200_sweep.py`.

135. **The composition optimum shift — why n=170, not n=150?** — The
     composition optimum shifted from n=150 (Sessions 43–44, 4/4 coexist
     but 2/4 H7) to n=170 (3/4 full, 4/4 H7) to n=220 (4/4 full, Session 48)
     with density-dependent gain. Is this because the crossing threshold
     (~6/kc) and the composition optimum are converging at higher density?
     Or because the gain-scaling fix (13th member) changed the optimum?
     Test: re-sweep n=150 at g=0.24–0.28 (the n=170 optimal) to see if the
     lower-density optimum moves with the gain.

## From Session 48 (2026-09-03)

136. **8-seed robustness at n=220 g=0.06** — DONE (Session 49).
    n=220 g=0.06 at 8 seeds: l2=8/8, coexist=6/8, stable=8/8, h7=8/8, clean=6/8,
    full=6/8, 1s_l2=1/8, 1s_h7=8/8. The 4/4 full from Session 48 holds at
    6/8 — robust but not universal. Two seeds (100, 777) fragment. The
    composition regime has a stochastic boundary (consistent with LSW
    finite-N fluctuations, Wilkinson 2025). See
    `robustness_n220_sweep.py`.

137. **The n=240–250 plateau — where does g* actually hit zero?** — The
     1/√n fit predicts g*(240)≈0.04, g*(250)≈0.02. The linear is already
     falsified. Does g* plateau at a small positive value, or does it
     truly hit zero at some n? The LSW theory analogy says g* should hit
     zero when the structure fills the grid (the droplet dissolves into
     the continuous phase). Test: sweep n=240, 250 at g=0.02–0.08.

138. **The 1-seed structural guarantee at n=230 (0/4) — why does it
     strengthen?** — The 1-seed leak was 1/4 at n=200 and 1/8 at n=170
     (8 seeds), but drops to 0/4 at n=230. More termites produce more
     material, but the focal bias + curvature channel concentrate it
     more effectively on the correct side. Is this because the bigger
     single structure is more strongly confined by the curvature channel
     (more material = more curvature = more routing)? Or because the
     focal bias is more effective with more agents (more agents following
     the home center = tighter concentration)? Inspect the 1-seed runs
     at n=230 vs n=200: compare B_max, structure extent, and mean
     curvature. Cheap: analysis of committed JSON.

139. **Asymmetric g_form and g_persist at n=220** — DONE (Session 49).
     The asymmetric sweep found **neither B field is load-bearing — the
     symmetric balance is the optimum.** sym006 (0.06, 0.06) = 4/4 full;
     form012 (0.12, 0.06) = 2/4 full (stability degrades);
     persist012 (0.06, 0.12) = 1/4 full (stability degrades worse);
     sym012 (0.12, 0.12) = 4/4 full. The 26th mechanism: the
     formation-persistence balance. The two-wire principle's 14th member:
     formation and persistence must be balanced, not just separated. See
     `robustness_n220_sweep.py`.

## From Session 49 (2026-09-04)

140. **The n=240–250 plateau (continuation of #137)** — Where does g*
     actually hit zero? The 1/√n predicts g*(240)≈0.04, g*(250)≈0.02.
     At n=240–250 the structures fill most of the grid; the 1-seed
     structural guarantee should be at its strongest. Does g* plateau at
     a small positive value, or does it truly hit zero?

141. **The stochastic composition boundary — what distinguishes the 2/8
     fragmenting seeds?** — DONE (Session 50).
     At n=220 g=0.06, seeds 100 and 777 produce "fragmented" outcomes while
     the other 6 produce "coexist." Is it nucleation trajectory (initial
     deposit scatter) or dynamical (criterion flickering)? RESULT: it is
     neither — it is a **classifier artifact.** The l2_outcome classifier
     uses the final late-window record's component counts; the stable_l2
     metric uses the fraction of late-window steps in the coexist state.
     All 8 seeds have stable_l2=True. The coexist fraction is 60–90% for
     all seeds (mean 0.79). Seed 777 (fragmented, 80%) has a higher coexist
     fraction than seed 999 (coexist, 70%). The "stochastic composition
     boundary" is the classifier's noise floor, not a composition property.
     The 27th mechanism: the classifier-noise boundary. See
     `seed_analysis.py`.

142. **Finer asymmetric resolution — is there an asymmetric config that
     matches sym006?** The asymmetric sweep tested (0.12, 0.06) and
     (0.06, 0.12). A finer sweep (0.08, 0.06), (0.06, 0.08), (0.10,
     0.06), (0.06, 0.10) might find an asymmetric config that preserves
     4/4 full — or confirm that only symmetric configs achieve it.

## From Session 50 (2026-09-05)

143. **Replace the l2_outcome final-record classifier with the stable_l2
     metric as the primary composition quality measure** — DONE (Session 51).
     The coexist_frac metric is now reported in detect_l2 alongside l2_outcome.
     The stable_l2 metric (coexist in ≥50% of the late window) averages over
     the final-record noise floor (Session 50's classifier-noise boundary).
     The detect_l2 function in sim10.py now sets `l2_coexist_frac` in the
     final record, and summarize_two_region reports it in the summary.
     The l2_outcome classifier remains as a secondary diagnostic.

144. **The n=240–250 plateau (continuation of #140, #137)** — DONE (Session 51).
     g* does NOT hit zero at n=240–250. Both n=240 and n=250 produce coexist
     at every gain tested (0.01–0.06). H7=4/4 at all combos. The 1/√n
     (Laplace pressure) scaling is confirmed — the linear is definitively
     falsified. n=240 g=0.01 is the best config ever: 4/4 coexist + 4/4
     stable + 4/4 H7 + 3/4 full. Stability degrades at n=250 (2/4 at most
     gains) — the 28th mechanism: the stability-density trade-off. The
     1-seed l2_crossed leaks at n=250 (1/4) — the structure-to-grid ratio
     problem persists. See `plateau_240_sweep.py`.

145. **Finer asymmetric resolution (continuation of #142)** — Is there an
     asymmetric config that matches sym006? A finer sweep (0.08, 0.06),
     (0.06, 0.08), (0.10, 0.06), (0.06, 0.10) might find an asymmetric
     config that preserves 4/4 full — or confirm that only symmetric
     configs achieve it.

146. **The composition optimum shift — why n=220, not n=150? (continuation
     of #135)** — The composition optimum shifted from n=150 (Sessions
     43–44) to n=170 (Session 46) to n=220 (Session 48). Is this because
     the crossing threshold (~6/kc) and the composition optimum are
     converging at higher density? Or because the gain-scaling fix (13th
     member) changed the optimum? Test: re-sweep n=150 at g=0.24–0.28
     (the n=170 optimal) to see if the lower-density optimum moves with
     the gain.

## From Session 51 (2026-09-06)

147. **The n=260+ plateau — does g* eventually hit zero?** — DONE (Session 52).
     The 1/√n scaling predicts g*(260)≈0.02, g*(280)≈0.01, g*(300)≈0.01.
     At n=260–300, g* NEVER hits zero — composition is alive at every gain
     tested (0.005–0.03). H7=4/4 at all 10 combos. n=300 g=0.02 achieves the
     highest mean coexist_frac ever (0.775). The LSW "droplet dissolves"
     prediction is not realized at ~20% grid fill (~5500/25,600 cells).
     The 1/√n (Laplace pressure) scaling is confirmed to n=300. See
     `plateau_260_sweep.py`.

148. **The stability-density trade-off — is it a new expression of the
     strength-vs-growth trade-off?** — DONE (Session 52).
     The 29th mechanism: the stability-density trade-off IS
     boundary-mediated. The no-inhibition control (g=0) at n=240, 250,
     260 produces 0/4 coexist at all three densities — all fragmented.
     Without the boundary, the structures fragment at every density, not
     just at n=250. The stability degradation at n=250 requires the
     boundary to over-split larger structures. The trade-off is a
     property of the boundary's interaction with structure size, not
     of the density itself. See `plateau_260_sweep.py`.

149. **The 1-seed l2_crossed leak at n=250 — does it worsen with n?** —
     DONE (Session 52).
     The leak is mild and stochastic: 1/8 at n=240, 2/8 at n=250. It
     does not worsen dramatically with n. The structure-to-grid ratio
     problem (12th member) has a soft threshold, not a sharp transition.
     See `plateau_260_sweep.py`.

## From Session 52 (2026-09-07)

150. **The n=320+ plateau — does the LSW dissolution ever occur?** — DONE (Session 53).
     g* never hits zero at n=320–400. At n=320, 350, 400 (~22–26% grid fill),
     composition is alive at every gain tested (0.005–0.02). H7=4/4 at all 9 combos.
     The 1/√n (Laplace pressure) scaling is confirmed to ~26% grid fill. n=350 g=0.01
     achieves the best composition quality (3/4 full, cf=0.725). The LSW "droplet
     dissolves" prediction is not realized even at n=400 (~6700/25,600 cells). The
     30th mechanism: a high-fill stability-density trade-off at n=400 (~26% fill) —
     the boundary over-splits larger structures. The no-inhibition control confirms
     the boundary remains necessary at high density (0/4 at n=320, 1/4 at n=400).
     See `high_density_plateau_sweep.py`.

151. **The no-inhibition structural-guarantee failure — ID-tagging alone
     is insufficient** — Without the boundary (g=0), the 1-seed l2=4/4 at
     all three densities — ID-tagging alone does not prevent a single
     structure from crossing the midline. The boundary is necessary not
     just for coexistence but for the structural guarantee itself. Without
     the boundary's suppression, a single large structure fills both
     halves of the grid. This sharpens the two-wire principle: the
     boundary and the ID-tagging are BOTH necessary — neither alone
     suffices. Is there a third mechanism that could substitute for the
     boundary (e.g. a repulsive force between structures, or a
     density-dependent deposit rate)?

152. **The n=300 g=0.02 coexist_frac=0.775 — the highest composition
     quality ever** — DONE (Session 53).
     8-seed robustness at n=300 g=0.02: coexist is robust (7/8), H7 is
     robust (8/8), but the full co-occurrence (H7+coexist+stable+clean)
     is stochastic (4/8). Stable is 5/8. The 1-seed leak drops to 1/8.
     The 4-seed 3/4 full was partly a small-sample effect — coexist is
     the robust property; full co-occurrence requires luck. n=350 g=0.01
     (Session 53) achieves a better 4-seed result (3/4 full, cf=0.725).
     See `high_density_plateau_sweep.py`.

## From Session 53 (2026-09-08)

153. **The n=450+ plateau — does the LSW dissolution ever occur?** — DONE (Session 54).
     g* never hits zero at n=450–500 (~27–29% grid fill). The 1/√n (Laplace
     pressure) scaling holds to the highest density tested. H7=4/4, L2=4/4 at
     all 6 combos. n=500 g=0.02 achieves 4/4 full with 1-seed l2=0/4 (structural
     guarantee perfect — the first time at any density). The LSW "droplet
     dissolves" prediction is not realized even at ~29% fill. See
     `ultra_high_density_sweep.py`.

154. **The n=350 g=0.01 optimum — 8-seed robustness** — DONE (Session 54).
     n=350 g=0.01 at 8 seeds: 8/8 coexist, 7/8 stable, 8/8 H7, 7/8 full (cf=0.706).
     The 4-seed 3/4 full strengthens to 7/8 — the most robust composition config
     ever. Unlike n=300 g=0.02 (which dropped from 3/4 to 4/8), n=350 g=0.01
     is the robust optimum. The 1-seed leak is 1/8. See
     `ultra_high_density_sweep.py`.

155. **The stability-density trade-off at n=400 — is it fixable?** —
     The 30th mechanism: stability drops at n=400 (~26% fill) because
     the boundary over-splits larger structures. This is the same
     boundary-mediated trade-off as Session 52's n=250. Can a
     density-dependent gain (g*(n) from the 1/√n fit) fix it? At n=400,
     the 1/√n predicts g*≈0.003. Test: n=400 at g=0.003–0.005 (lower
     than tested) — does lower gain rescue stability?

156. **The coexist-vs-full distinction as a design principle** — 8-seed
     robustness at n=300 g=0.02 found coexist is robust (7/8) but full
     co-occurrence is stochastic (4/8). This suggests the composition
     problem has two levels: (1) coexistence (two structures don't
     merge) — robust, density-dependent, boundary-mediated; (2) full
     co-occurrence (coexist + stable + H7 + clean simultaneously) —
     stochastic, seed-dependent, requiring all four properties to
     align. Is this a fundamental property of multi-scale composition,
     or an artifact of the metric thresholds? The coexist_frac metric
     (Session 50) suggests it is a real property: coexist_frac varies
     0.20–1.00 across seeds, while l2_crossed is 8/8. The "almost but
     not quite" is the real story.

## From Session 54 (2026-09-09)

157. **The n=550+ plateau — does the LSW dissolution ever occur?** — DONE
     (Session 66). g* does NOT hit zero at n=550–600 (~31% grid fill).
     The 1/√n (Laplace pressure) scaling holds — composition is alive at
     every gain tested (0.003–0.01). H7=4/4 at all 6 combos. n=550 g=0.01
     achieves 4/4 full (cf=0.712) — the best at this density. The LSW
     "droplet dissolves" prediction is not realized even at ~31% fill —
     far below the 2D percolation threshold (~59%). The 43rd mechanism:
     the 1/√n scaling is conservative (actual optimal > predicted). The
     1-seed structural guarantee leaks 2/4 (stochastic, not monotonic).
     The 30th mechanism (stability-density trade-off) continues at n=600.
     See `n550_plateau_sweep.py`. NEXT: n=700–800 to approach the
     percolation threshold.
     **DONE (Session 67):** g* does NOT hit zero at n=700–800 (~33–35%
     fill). The 1/√n formula predicts NEGATIVE g* but the 43rd mechanism
     (conservative scaling) holds — actual g* is positive. H7=4/4 at all
     8 combos. n=800 g=0.003 achieves 3/4 full (cf=0.575). The 30th
     mechanism worsens at n=800 g=0.01 (coexist 1/4, 3/4 fragmented).
     The 1-seed guarantee degrades: 1/4 at n=700, 3/4 at n=800. See
     `n700_plateau_sweep.py`. NEXT: n=900–1000 (~45–50% fill) to
     further approach the percolation threshold (~59%).
     **DONE (Session 68):** g* does NOT hit zero at n=900–1000 (~36%
     fill). The 1/√n formula predicts deeply NEGATIVE g* (g*≈-0.44
     to -0.47) but the 43rd mechanism holds — actual g* is positive.
     H7=4/4 at all 8 combos. n=900 g=0.01 achieves 2/4 full (cf=0.525).
     The 30th mechanism persists: stable 0–2/4. The 1-seed guarantee
     is **stochastic, not monotonic**: 1/4 at n=900, 4/4 at n=1000 —
     correcting Session 67's monotonic-degradation claim. The boundary
     prevents percolation (no-inhibition fills 87–92%). See
     `n900_plateau_sweep.py`. NEXT: n=1200–1500 to approach the
     percolation threshold (~59% fill).

158. **The coexist-vs-full distinction is density-dependent — n=350
     g=0.01 has robust full (7/8) where n=300 g=0.02 does not (4/8)** —
     Session 53's coexist-vs-full distinction predicted full co-occurrence
     is stochastic. Session 54 found n=350 g=0.01 has 7/8 full (robust),
     violating this prediction. The distinction is density-dependent:
     at the right density, the four quality criteria align robustly.
     Is there a "quality plateau" — a density range where full is
     robust? Or is n=350 g=0.01 a unique sweet spot? Test: 8-seed
     robustness at n=400 g=0.005 and n=450 g=0.005 (the other 3/4 full
     configs).

159. **The 1-seed structural guarantee strengthens with density —
     why?** — At n=500, the 1-seed l2=0/4 (perfect) for the first time.
     At n=320–400, it is 1/4. At n=240–250, it is 1/8. The bigger
     single structure is MORE strongly confined, not less — contradicting
     the naive expectation that bigger structures leak more. Is this
     because the curvature channel + focal bias concentrate material
     more effectively with more agents (more material = more curvature
     = more routing)? Or because the boundary is more effective with
     more material (higher co-presence = stronger B)? Inspect the
     1-seed runs at n=500 vs n=350: compare B_max, structure extent,
     and mean curvature. Cheap: analysis of committed JSON.

## From Session 55 (2026-09-10)

160. **The perturbation-over-recovery mechanism — how general is it?** —
     DONE (Session 55).
     The crossing converts damage into a recruitment signal, producing
     over-recovery (recovery >1.0) at n=350/500 where H7 fires. But is
     this specific to the curvature channel, or is it a general property
     of any non-saturating channel? A saturating-cue control (sim06's
     pheromone channel) perturbed at the same density would test whether
     over-recovery is unique to the non-saturating action-based channel.
     If the saturating cue also over-recovers, the self-repair is a
     property of the density, not the channel; if it does not, the
     self-repair is a property of the non-saturating channel's routing
     (curvature at the scar edge).

161. **The n=550+ plateau (continuation of #157)** — DONE (Session 66).
     See #157 above. g* ≠ 0 at n=550–600 (~31% fill). The 1/√n scaling
     holds. NEXT: n=700–800 to approach the percolation threshold.

162. **The perturbation timing sweep — does over-recovery depend on
     when the damage hits?** — DONE (Session 56).
     Session 55 perturbed at 60% of steps (step 1200/2000). The timing
     sweep (3 timings × 8 seeds × {perturbed, unperturbed} × {2, 1}):
     recovery drops monotonically with later perturbation — 1.063 (60%)
     → 0.879 (80%) → 0.756 (90%). **Over-recovery was a growth
     artifact.** At 80%/90%, the structure under-recovers (recovery
     <1.0). But H7=8/8 at all timings and coexist=8/8 at 80%/90% —
     the crossing's stability function persists without over-recovery.
     The crossing is boundary maintenance, not volume regrowth. See
     `timing_size_sweep.py`.

163. **The damage-gradient as a signal — formalizing the self-repair
     mechanism** — DONE (Session 56).
     The size sweep (4 perturbation sizes × 8 seeds at n=350 g=0.01):
     the damage signal does NOT saturate — larger damage produces
     BETTER composition (25%→4/8 full, 50%→6/8, 75%→8/8, 90%→8/8).
     More damage creates more curvature contrast at the scar,
     sharpening the boundary. The 33rd mechanism: damage-amplified
     composition. Recovery and composition are decoupled — 75% damage
     has recovery=0.894 but composition=8/8 full. See
     `timing_size_sweep.py`.

## From Session 56 (2026-09-11)

164. **The saturating-cue perturbation control — does the saturating-cue
    channel also benefit from damage?** — DONE (Session 57).
    Session 55's over-recovery was found to be a growth artifact, but the
    damage-amplified composition (33rd mechanism) is genuine — larger
    damage improves composition at n=350 g=0.01. Is this unique to the
    non-saturating action-based curvature channel, or does the saturating-cue channel
    (sim06's pheromone) also benefit from damage? A perturbation sweep
    at n=350 with the baseline-pheromone channel was run. RESULT: the
    33rd mechanism is UNIQUE to the non-saturating curvature channel.
    The saturating cue shows the OPPOSITE: H7=0/8 at all sizes,
    composition degrades with damage (cf drops 0.331→0.013), recovery is
    massive but unbounded (2.374×, 11000+ cells). The saturating cue's
    chemical (intensive) signal is self-dampening — larger damage reduces
    the pheromone gradient, suppressing deposition. The curvature
    channel's geometric (extensive) signal is self-amplifying —
    curvature scales with damage size. Barman et al. (2026, ACS Nano)
    independently confirms geometry as an instructive damage signal.
    See `saturating_cue_perturbation.py`.

165. **The composition-vs-recovery decoupling as a design principle**
     — Recovery (volume regrowth) and composition (coexistence quality)
     are independent: 75% damage has recovery=0.894 but composition=8/8
     full. This decoupling means the crossing's stability function is
     not about regrowing damaged material but about maintaining the
     boundary that separates two structures. This is a design principle:
     in a stigmergic system, the "repair" function is organizational
     (boundary maintenance), not material (volume restoration). Does
     this hold at other densities (n=150, n=500)? Is the decoupling
     density-dependent?

166. **The stigmergic advantage in damage signaling — geometry vs.
     chemistry** — The damage signal amplifies (not saturates) because
     the signal is geometric (curvature), and geometric contrast scales
     with damage size — the bigger the scar, the sharper the curvature
     at its edge. A chemotactic signal (morphogen concentration) can
     saturate — concentrations are intensive, not extensive. This is a
     stigmergic advantage over chemotactic repair: stigmergic signals
     are extensive (they scale with the spatial extent of damage),
     while chemotactic signals are intensive (they saturate at a
     maximum concentration). Could formalize as: geometric signals
     have unbounded contrast (curvature ∝ 1/r → ∞ as r → 0), while
     chemical signals have bounded contrast (concentration ≤ max).
     This connects H11 (non-saturating channels) to the damage-amplified
     composition mechanism.

## From Session 57 (2026-09-12)

167. **Bilateral perturbation — does damaging both regions change the
     result?** — DONE (Session 58).
     All perturbation tests have damaged only the right
     region. Does damaging BOTH regions simultaneously (same fraction)
     change the result? If the damage-amplified composition is about the boundary
     BETWEEN the two structures, bilateral damage (which
     damages both sides of the boundary) might weaken or strengthen
     the effect differently. Test: perturb_frac × {right-only, both} ×
     8 seeds at n=350 g=0.01.
     RESULT: Bilateral 50% produces the **highest composition quality
     ever** (cf=0.825, 4/4 full, 4/4 stable) — two moderate bilateral
     scars amplify the boundary from both sides, outperforming one
     severe unilateral scar (cf=0.713 at right-only 90%). The 35th
     mechanism: bilateral damage amplifies the boundary from both
     sides. Each scar creates curvature at the SAME boundary, and the
     two signals reinforce. Seed 256 achieves cf=1.000 — the first
     perfect coexist fraction. H7=4/4 at all conditions. Left ≈ right
     (symmetry confirmed). Bilateral 90% under-recovers (total_rec=
     0.760) but still 4/4 stable. See `bilateral_perturbation.py`.

168. **The saturating cue's unbounded growth — why does the pheromone
     channel produce 2× the material?** — The baseline_pheromone
     channel produces ~11000 cells vs the curvature channel's ~5800.
     The saturating cue's deposit rule (p = base + gain·φ/(1+φ))
     never plateaus — it keeps depositing because pheromone accumulates
     without erosion. The curvature channel's deposit/excavate split
     balances growth. Is the saturating cue's massive growth the
     reason H7 fails (the structure floods the grid before the crossing
     can fire)? Or is it the saturation itself? A growth-limited
     pheromone channel (with material decay) would separate these.

169. **The extensive/intensive signal distinction as a formal concept**
     — Session 57's saturating-cue control reveals that the
     extensive/intensive distinction in physics applies to stigmergic
     signals: geometric signals (curvature) are extensive (scale with
     damage size), while chemical signals (concentration) are
     intensive (saturate at a maximum). This is a new cross-domain
     connection between thermodynamics (extensive vs intensive
     variables) and stigmergy. Could formalize: stigmergic signals are
     extensive when the signal quantity depends on the spatial extent
     of the phenomenon; they are intensive when it depends on the local
     density. This deserves a standalone concept file.

## From Session 58 (2026-09-13)

170. **Asymmetric bilateral perturbation — does different damage on each**
      side change the result?** — DONE (Session 59).
      5 configs × 4 seeds at n=350 g=0.01. Symmetric 50/50 remains the
      best (cf=0.825, 4/4 full). Asymmetric bilateral degrades: 50/90 →
      3/4 full (cf=0.787), 90/50 → 3/4 full (cf=0.700). The 36th
      mechanism: the bilateral advantage requires symmetry. 50/90 vs
      90/50 is NOT a mirror — the side receiving more damage matters
      (seed 42: 50/90 coexists, 90/50 fragments). 90/90 under-recovers
      (0.760) but is 4/4 stable. 25/50 over-recovers (1.135) but is
      3/4 full. H7=4/4 at all configs. See `asymmetric_bilateral.py`.

171. **Bilateral damage at other densities — does the bilateral
      advantage scale?** — Bilateral 50% at n=350 (5.9/kcell density on
      160×160) produces cf=0.825. Does the bilateral advantage hold at
      other densities (n=150, n=500)? At lower density the structures
      are smaller — bilateral damage may not create enough curvature
      contrast. At higher density the structures are larger — bilateral
      damage may over-split. Test: bilateral 50% at n=150, 350, 500 × 4
      seeds.

172. **The bilateral advantage as a design principle — moderate
      bilateral perturbation as composition enhancement** — The 35th
      mechanism (bilateral damage amplifies the boundary from both
      sides) suggests a counterintuitive design principle: moderate
      bilateral damage is a composition-enhancing perturbation, not
      just a survivable one. In a designed system, deliberately
      perturbing both sides of a boundary could strengthen the
      boundary — analogous to how vaccines use controlled damage to
      strengthen immune memory. Could this be formalized as a
      design principle for multi-scale systems: "moderate bilateral
      stress strengthens boundaries"?

## From Session 59 (2026-09-14)

173. **8-seed robustness of the symmetric bilateral 50/50 — does 4/4 full
     hold at 8 seeds?** — DONE (Session 60).
     The 4/4 full drops to 7/8 (seed 777 fails at 50/50, stable=False,
     cf=0.30). H7=8/8 at all configs — the crossing is fully robust. The
     1-seed structural guarantee leaks at 3/8. The composition enhancement
     is genuine but not universal. See `robustness_asymmetric.py`.

174. **The L/R stochastic asymmetry — is it reproducible across seeds?**
     — DONE (Session 60).
     The L/R asymmetry is SYSTEMATIC, not 4-seed noise. 50/90 (cf=0.825)
     >> 90/50 (cf=0.712) at 8 seeds — the gap WIDENS (0.113 vs 0.087 at
     4 seeds). 50/90 is the BEST config at 8 seeds (not 50/50). The
     asymmetry is a processing-order effect (agents iterated id=0 first),
     not a spatial-structural effect. See `robustness_asymmetric.py`.

175. **Bilateral damage at other densities (continuation of #171) —
      does the bilateral advantage hold at n=150 and n=500?** — DONE (Session 65).
      Bilateral 50% at n=350 produces cf=0.825. Does the bilateral advantage
      hold at lower density (n=150, smaller structures) and higher
      density (n=500, larger structures)? At n=150, the structures may
      be too small for bilateral damage to create enough curvature
      contrast. At n=500, the structures may be too large — bilateral
      damage may over-split. Test: bilateral 50% at n=150, 350, 500 ×
      4 seeds. RESULT: the advantage is **density-dependent** — weak at
      n=150 (+0.025 cf), confirmed at n=350 (+0.075), and **strongest
      at n=500 (+0.187 cf, 2/4→4/4 full)**. Bilateral damage rescues
      high-density composition: the n=500 baseline fragments (2/4 full)
      but bilateral 50% perturbation converts ALL 4 seeds to full
      co-occurrence (4/4 full, 4/4 stable). H7=4/4 at n=350 and n=500
      (3/4 at n=150). The 42nd mechanism: bilateral damage rescues
      high-density composition by sharpening the boundary from both
      sides. The advantage scales with structure size. See
      `bilateral_density_sweep.py`.

176. **The symmetry requirement as a general principle — symmetric
     signals reinforce boundaries, asymmetric signals break them**
     — The 36th mechanism (bilateral advantage requires symmetry)
     connects to a broader principle: symmetric signals reinforce
     boundaries, asymmetric signals break them. This is the
     computational analog of Turing's symmetry breaking (1952):
     symmetric signals maintain the boundary, asymmetric signals
     drive patterning. Could be formalized: the boundary's suppression
     must be balanced (symmetric) to maintain composition; imbalance
     (asymmetry) degrades the boundary. This is a new expression of
     the strength-vs-growth trade-off (Session 30): the boundary's
     suppression must be balanced across both sides, not just present
     on both. Deserves a standalone concept file.

## From Session 60 (2026-09-15)

177. **Reverse the agent iteration order — is the L/R asymmetry a
     processing-order artifact?** — DONE (Session 61).
     Reversed the agent iteration order (id=1 first instead of id=0
     first) and re-ran the 3-config sweep at 8 seeds. RESULT: **the
     asymmetry FLIPPED.** Forward: 50/90 (cf=0.825) >> 90/50 (cf=0.712),
     gap=+0.113. Reverse: 50/90 (cf=0.619) << 90/50 (cf=0.644),
     gap=-0.025. The L/R asymmetry is a pure processing-order artifact
     — the first-processed ID gets a post-damage nucleation advantage.
     H7=8/8 at all configs in both directions — the crossing is fully
     robust to iteration order. The 1-seed structural guarantee
     *improves* under reverse (0/8 vs 3/8 at 50/50). The 38th mechanism:
     processing order as a hidden symmetry-breaking variable. Session
     60's ciliary-flow cross-domain analogy is RETRACTED — the asymmetry
     is a computational artifact, not a physical symmetry-breaking
     mechanism. See `reverse_iteration_sweep.py`.

178. **The 37th mechanism as a robustness pattern — "composition-
     enhancing stress" as a design principle** — The 37th mechanism
     (bilateral perturbation is composition-enhancing at 8 seeds:
     baseline 6/8 → perturbed 7/8) confirms the 33rd mechanism
     (damage-amplified composition) is robust at 8 seeds. This suggests
     a design principle: in a stigmergic system, moderate stress
     enhances composition by sharpening the boundary's curvature signal.
     Is this a general principle, or specific to the curvature channel?
     The saturating-cue control (Session 57) showed the saturating cue
     does NOT benefit from damage — so the principle is channel-
     specific. Could formalize as: "moderate stress enhances
     composition iff the signal is geometric (extensive)."

## From Session 61 (2026-09-17)

179. **Randomize the iteration order — does shuffling eliminate the
     processing-order asymmetry?** — DONE (Session 62).
     Randomizing the agent order each step (rng.permutation(n))
     shrinks the L/R gap dramatically (forward +0.113 → shuffled
     -0.019) but does NOT fully eliminate it. The processing-order
     component is confirmed as the primary driver, but a residual
     -0.019 gap persists (possibly statistical at 8 seeds). **50/50
     is NOT the best config under shuffle** (cf=0.719, the worst) —
     Session 59's 4-seed prediction was a small-sample effect. The
     asymmetric perturbation advantage (50/90 cf=0.862, 90/50
     cf=0.881) survives randomization — it is a genuine composition
     property, not a processing-order artifact. Shuffled 90/50
     achieves 8/8 full (the best ever at an asymmetric config).
     H7=8/8 at all configs in both directions. See
     `shuffle_iteration_sweep.py`.

180. **The processing-order control as a standing methodology rule**
     — The 38th mechanism (processing order as a hidden symmetry-
     breaking variable) deserves to join the standing methodology
     rules alongside the metric-ceiling (#61), stable_crossed (#65),
     control-arm (#75), and one-seed control (#80) rules. The rule:
     any agent-based simulation that processes agents sequentially
     should control for processing-order effects by randomizing or
     reversing the iteration order. The L/R asymmetry was invisible
     until the reverse-iteration test was run — systematic asymmetries
     in agent-based models can be artifacts of the for-loop order.
     Could be added to CLAUDE.md step 6.

## From Session 62 (2026-09-18)

181. **The asymmetric perturbation advantage — why does asymmetric
     damage produce better composition than symmetric?** — DONE
     (Session 62). At 8 seeds under shuffled iteration, 50/50
     (cf=0.719) is the WORST config; asymmetric 50/90 (cf=0.862)
     and 90/50 (cf=0.881) are better. The asymmetric perturbation
     advantage survives randomization — it is a genuine
     composition property. Hypothesis: asymmetric damage creates
     differential curvature at the boundary (one side's scar is
     sharper), which is a stronger composition signal than the
     uniform curvature from symmetric damage. The 39th mechanism:
     asymmetric perturbation is a composition-enhancing stress.

182. **16-seed robustness of shuffled 90/50 — does 8/8 full hold
     at 16 seeds?** — DONE (Session 63).
     8/8 does NOT hold at 16 seeds — drops to 14/16 (cf 0.881→0.766).
     Small-sample effect confirmed, consistent with Session 49's
     4/4→6/8. All three configs degrade to 14/16 (2/16 fail each).
     The composition enhancement from bilateral perturbation is
     genuine but not universal. H7=16/16 at all configs — the
     crossing is fully robust to sample size. See
     `seed16_robustness_sweep.py`.

183. **The residual -0.019 gap under shuffle — is it statistical
     or structural?** — DONE (Session 63).
     The -0.019 gap at 8 seeds was STATISTICAL. At 16 seeds, a
     DIFFERENT structural asymmetry emerges — the sign flips and
     the gap grows: 50/90 (cf=0.828) >> 90/50 (cf=0.766),
     gap=+0.062. The 8-seed residual was noise from the specific
     seed set; the 16-seed gap is structural. 50/90 is genuinely
     better than 90/50 under shuffle at 16 seeds. The 40th
     mechanism: sample-size-dependent asymmetry flip. The L/R
     asymmetry's sign depends on which seeds are sampled. See
     `seed16_robustness_sweep.py`.

## From Session 63 (2026-09-19)

185. **32-seed robustness — does 14/16 degrade further?** — DONE (Session 64).
     At 32 seeds, the 14/16 full does NOT uniformly degrade. 50/50 improves
     to 27/32 full (15.6% failure rate); 50/90 drops to 22/32 (31%); 90/50
     drops to 25/32 (22%). The +0.062 L/R gap (50/90 > 90/50, Session 63)
     shrinks >50% to +0.024 — mostly statistical (41st mechanism: finite-size
     effect). H7=32/32 at all configs — the crossing is fully robust. 50/50
     has the most full (27/32) — the 39th mechanism (asymmetric perturbation
     advantage) weakens at 32 seeds. 50/90 has the strongest 1-seed guarantee
     (1/32) and the highest cf (0.769). See `seed32_robustness_sweep.py`.

 184. **Shuffled 50/90 as the new optimal config — should all
 future sweeps use 50/50?** — At 16 seeds, 50/90 (cf=0.828,
 14/16 full, 0/16 1-seed leak) is the best config — the
 strongest structural guarantee AND the highest coexist
 fraction. Session 62's 90/50 (8/8 full) was a small-sample
 effect. Should all future experiments adopt shuffled 50/90
 as the default? The trade-off: 50/90 has 0/16 1-seed leak
 (strongest) but 14/16 full (not 16/16).

## From Session 69 (2026-09-28)

186. **The n=1800–2000 plateau — pushing toward the percolation threshold**
    — DONE (Session 70).
    The 1/√n scaling holds to n=2000 (~41% fill, ~69% of the 2D percolation
    threshold). g* does NOT hit zero — the 43rd mechanism (conservative scaling)
    confirmed at a 5th density range. H7=4/4 at all 6 plateau combos. The 44th
    mechanism (boundary caps fill) confirmed at a 5th range: fill plateaus at
    ~41% (not ~45–50% expected), no-inhibition fills 100%. The fill cap is
    independent of n above ~1200 termites. n=2000 g=0.001 achieves stable=3/4,
    full=2/4 (cf=0.512). The 30th mechanism is a gain-density interaction:
    stable 3/4→1/4 at n=2000 as g rises; n=1800 less sensitive (2/4 at all
    gains). 1-seed guarantee stochastic: 1/4 at n=1800, 2/4 at n=2000. See
    `n1800_plateau_sweep.py`.

187. **The 44th mechanism — the boundary as a fill-capping mechanism**
    — The boundary caps fill at ~39–41% (confirmed at 5 density ranges).
    The no-inhibition control fills 96–100%. The boundary constrains each
    structure to ~5000–5200 cells even with 2000 termites — the fill plateaus
    rather than increasing proportionally with n. This is the stigmergic
    analog of contact inhibition in biological tissues. Deserves a
    standalone concept file and a formal write-up connecting to the
    percolation framework: the boundary solves the composition problem by
    capping fill below the percolation threshold.

188. **The 30th mechanism's gain-dependence — finer gain sweep at
    n=1500** — At n=1500, stable is 3/4 at g=0.003 but 0/4 at g=0.005
    — a sharp transition. A finer sweep (g=0.003, 0.004, 0.005, 0.006)
    would map the transition precisely. Is it a phase transition or
    a smooth crossover? The 30th mechanism is gain-dependent, not
    density-dependent — this refines the 30th mechanism from
    Session 67's "worsens with density" to "worsens with gain at
    high density."

## From Session 70 (2026-09-29)

189. **The n=2500–3000 plateau — does the fill cap rise or break?** —
     DONE (Session 71).
     The fill cap rises LOGARITHMICALLY: fill% ≈ 13.1·log₁₀(n) − 2.14
     (R²=0.991). The 44th mechanism is a soft cap, not a hard constant.
     g* does NOT hit zero at n=2500–3000 (~42–44% fill). H7=4/4 at all
     6 plateau combos. The 43rd mechanism confirmed at a 6th density
     range. The 30th mechanism worsens: stable collapses to 0/4 at
     n=3000 (all gains). The 1-seed structural guarantee is fully lost
     (4/4 l2, 1/4 coex). The no-inhibition control fills 100%. At
     ~44% fill, the structures are at ~74% of the 2D percolation
     threshold (~59%). See `n2500_plateau_sweep.py`. NEXT: n=4000–5000
     to test whether the log fill cap holds at ~46–50% fill.

190. **The fill cap's n-dependence — is it logarithmic?** — DONE
     (Session 71). Yes — the logarithmic fit fill% ≈ 13.1·log₁₀(n) −
     2.14 has R²=0.991 across 6 data points (n=1200, 1500, 1800, 2000,
     2500, 3000). The fill cap is a soft cap that rises logarithmically,
     not a hard constant. The log dependence connects to the
     surface-to-volume constraint: the boundary's suppression scales
     with the structure's surface area (∝ √n), while the volume scales
     as n. The Gompertz growth analogy: the fill cap is the spatial
     analog of contact-inhibited tissue growth.

## From Session 71 (2026-10-01)

193. **The n=4000–5000 plateau — does the log fill cap hold?** —
     DONE (Session 72).
     The 1/√n scaling holds — g* does NOT hit zero at n=4000–5000
     (~46–48% fill). H7=4/4 at all 6 plateau combos. The 43rd mechanism
     confirmed at a 7th density range. **The 44th mechanism BREAKS the
     logarithmic fit — the fill cap is accelerating.** Fill rises to
     ~45.8% (n=4000) and ~48.0% (n=5000) — the 6-point log fit
     (R²=0.991) underestimates by +0.7% and +1.7%. The 8-point refit
     (R²=0.984) has lower R². The 30th mechanism persists: stable 0/4
     at ALL 6 combos (does NOT recover at g=0.0005). Composition
     collapses at n=5000 (coexist 0/4 all gains). The 1-seed guarantee
     is fully lost (4/4 all combos, coex(1s)=0/4 at n=5000). At ~48%
     fill, ~81% of the 2D percolation threshold (~59%). See
     `n4000_plateau_sweep.py`. NEXT: n=6000–8000 to test whether the
     fill cap continues to accelerate.

194. **The 30th mechanism's recovery — is there a density where
     stable composition recovers?** — DONE (Session 72).
     At n=4000–5000, testing g=0.0005 (half the previous minimum),
     stable is 0/4 at ALL 6 combos. The persistence condition does NOT
     recover at very low gain — the 30th mechanism is not fixable by
     lowering gain alone. The structures (~11500–12400 cells) have too
     much surface area for the boundary to maintain without over-
     splitting, regardless of gain.

195. **The 44th mechanism as a formal concept — the logarithmic fill
     cap as a design principle** — The fill cap rising as
     13.1·log₁₀(n) − 2.14 (R²=0.991) is the stigmergic analog of
     Gompertz growth. The boundary acts as a self-limiting growth law:
     the more the structure grows, the more surface area the boundary
     has to suppress further growth, producing the logarithmic
     deceleration. This deserves a standalone concept file connecting
     to the percolation framework and to Gompertz dynamics in
     biological tissues.

196. **The surface-to-volume constraint — is the log fill cap
     derived from geometry?** — The fill cap's log dependence may be
     derived from the surface-to-volume ratio of the 2D compact
     structure: the boundary's suppression scales with the surface
     area (∝ √n), the volume scales as n, and the fill cap is the
     integral of the volume/surface ratio. This would make the 44th
     mechanism a geometric consequence of the boundary's spatial
     structure, not a dynamical property. Test: compare the fill cap
     at different grid sizes (80×80, 320×320) to see if the log
     dependence is on n or on n/grid².

191. **8-seed robustness of n=2000 g=0.001** — The stable=3/4 at
     n=2000 g=0.001 is based on 4 seeds. Does it hold at 8 seeds?
     The pattern has been 4/4→6/8→14/16 at other densities. If it
     drops to 5/8, the stability is stochastic, not robust.

192. **Finer gain sweep at n=2000 — mapping the 30th mechanism's
     transition** — At n=2000, stable drops 3/4→1/4 between g=0.001
     and g=0.003. A finer sweep (g=0.001, 0.0015, 0.002, 0.0025, 0.003)
     would map the transition precisely. Is it a sharp phase transition
     or a smooth crossover?

## From Session 72 (2026-10-02)

197. **The n=6000–8000 plateau — does the fill cap continue to
     accelerate?** — DONE (Session 73).
     The fill cap continues to accelerate and EXCEEDS the 2D
     percolation threshold at n=8000 (~60.7% vs ~59%). The 6-point
     log fit underestimates by +11.8%; the 10-point R²=0.875 —
     the fill cap is NOT logarithmic. The 44th mechanism BREAKS:
     the boundary's capping power is finite, and above the
     percolation threshold the structure percolates. g* does NOT
     hit zero (43rd mechanism at 8th range, H7=4/4 at all 6
     combos). The 30th mechanism persists (stable 0/4 at all
     gains) — the 46th mechanism: the 30th is independent of
     the 44th. The 1-seed guarantee partially recovers (3/4,
     non-monotonic — the percolated structure spans both halves).
     Composition remains collapsed (coexist 0/4). Cross-domain:
     Haugen & Gilbert (2022, arXiv:2211.05653) show Gompertz
     growth = coherent (long-range) interactions; the fill cap's
     breakdown at percolation is the departure from coherence.
     See `n6000_plateau_sweep.py`. NEXT: n=10000+ to test
     whether the fill cap plateaus or continues rising above
     the percolation threshold; the fill cap's functional form;
     the Gompertz-coherent connection.

198. **The percolation threshold approach — at what n does the fill
     cap reach ~59%?** — The 8-point log fit predicts ~56.6% at
     n=20000 — approaching the 2D percolation threshold (~59%). Does
     the fill cap eventually reach ~59% and the droplet percolate?
     Or does the boundary's capping power hold indefinitely? The
     surface-to-volume constraint (fill ∝ √n) predicts the fill cap
     should eventually reach the percolation threshold — the boundary's
     capping power is finite. Test: n=10000, 15000, 20000 at very low
     gains. This is the ultimate test of the 44th mechanism: is the
     fill cap a finite-density cap or an infinite one?

199. **The super-logarithmic fill cap — what is the 44th mechanism's
     functional form?** — The 6-point log fit (R²=0.991) breaks at
     n=4000; the 8-point refit (R²=0.984) is less accurate. The fill
     cap is accelerating — not logarithmic. What is the true
     functional form? Candidates: (a) power law in log space
     (fill% ∝ log^α(n) with α > 1), (b) stretched exponential
     (fill% ∝ exp(n^β)), (c) a power law (fill% ∝ n^γ). Fit the 8
     data points to each and compare R². The surface-to-volume
     constraint (fill ∝ √n for volume ∝ n, surface ∝ √n) predicts a
     power law, not a log. Cheap: re-fit the existing data.

200. **The composition collapse at n=5000 — is it the percolation
     threshold or the boundary's over-splitting?** — At n=5000,
     coexist is 0/4 at all gains. Is this because the structures
     percolate (fill > 59%) or because the boundary over-splits
     (late_mean_lc 5–7, late_mean_rc 5–7)? The fill is ~48% (below
     the 59% threshold) — the structures do NOT percolate. The
     collapse is from over-splitting, not percolation. But does
     composition recover at a density between n=4000 (3/4 coexist)
     and n=5000 (0/4)? Test: n=4500 at g=0.003.

201. **8-seed robustness of n=4000 g=0.003** — The 3/4 coexist at
     n=4000 g=0.003 is based on 4 seeds. Does it hold at 8 seeds?
     The pattern has been 4/4→6/8→14/16 at other densities. If it
     drops to 4/8, the coexist is stochastic, not robust.

## From Session 73 (2026-10-03)

202. **The n=10000+ plateau — does the fill cap plateau or continue
     rising above the percolation threshold?** — At n=8000 the fill
     is ~60.7% (above the percolation threshold ~59%). Does the fill
     cap continue to rise with n, or does it plateau at some value
     above the percolation threshold? If the 44th mechanism has truly
     broken, the fill should rise more rapidly (the boundary has lost
     its capping power). If the fill plateaus, the boundary retains
     some capping power even above the percolation threshold. Test:
     n=10000, 12000 at g=0.0005–0.003.

203. **The fill cap's functional form — what is the true
     super-logarithmic law?** — DONE (Session 74).
     The 10-point R²=0.875. The fill cap is NOT logarithmic. 5 candidate
     forms fit to 16 data points: stretched exponential R²=0.964 (BEST),
     sqrt-linear R²=0.962, power law R²=0.950, pow-in-log R²=0.939, log
     R²=0.933. The sub-percolation log fit (n≤5000, R²=0.988)
     underestimates n=8000 by +9.5%. The increment analysis reveals
     acceleration: +3.4% (n=5000→6000), +9.4% (n=6000→8000). No simple
     closed-form law fits all 16 points — the fill cap is phenomenologically
     a stretched exponential but theoretically unexplained. See
     `fill_cap_form_fit.json`.

204. **The Gompertz-coherent connection — formalizing the analogy**
     — DONE (Session 79). Haugen & Gilbert (2022, arXiv:2211.05653)
     derive Gompertz growth from coherent (long-range) interactions
     and logistic from pairwise (local). The boundary's suppression
     is a coherent field. Can the fill cap's functional form be
     derived from a coherence argument? The Gompertz-to-logistic
     transition at the percolation threshold is the departure from
     coherence — can this be formalized as a phase transition in a
     coherence parameter θ? Yes — formalized in
     `concepts/gompertz-logistic-transition.md`: θ maps to the fill
     fraction, the boundary's coherent suppression is the θ→0 field,
     and percolation (Moore ~0.407) is the symmetry-breaking
     transition. The fill cap's functional form encodes θ: the
     sub-percolation log fit (R²=0.991) is the Gompertz (θ→0) regime;
     the super-percolation acceleration is the logistic (θ→1) regime.
     The three thresholds (30th, 44th, 43rd) are the phase diagram.
     Open: can θ be measured directly? (#220)

205. **The 30th mechanism's independence — does the persistence
     condition ever recover above the percolation threshold?** —
     The 30th mechanism persists at stable 0/4 at all densities above
     ~44% fill (n≥3000). The 46th mechanism says the 30th is
     independent of the 44th. But does the persistence condition
     recover at very high density (n≥10000), or is it permanently
     collapsed? Test: n=10000+ at very low gain (g=0.0001).

206. **The percolation transition in the structure — is the fill
     above the threshold a genuine percolation?** — DONE (Session 74).
     The fill at n=8000 is ~60.7% (above the 2D site percolation threshold
     ~59%). The percolation spanning cluster analysis measured the largest
     connected component at n=8000 (3 gains × 4 seeds) and n=6000 (1 gain ×
     4 seeds). RESULT: the percolation is GENUINE — all 12 n=8000 runs have
     spanning clusters (largest component touches both grid edges). The
     largest component fraction is bimodal: 6/12 have giant components
     (93–95% of structure), 6/12 have two near-equal halves (~48% each).
     This is percolation criticality — near the 2D threshold, the system
     flips between percolated and non-percolated states. At n=6000 (fill
     ~50%, below threshold), all 4 runs have ~48% (two near-equal halves,
     no giant). The 47th mechanism: the bimodal largest-component fraction
     is the percolation order parameter. See `percolation_spanning.py`.

## From Session 74 (2026-10-04)

207. **The n=10000+ plateau — does the fill cap plateau or continue
     rising above the percolation threshold?** — DONE (Session 75).
     At n=10000 the fill is ~75.2% (g=0.001) and ~73.0% (g=0.003) —
     far above the stretched exponential prediction (~65.1%) and
     n=8000 (~60.7%). The fill cap acceleration INCREASED: +14.5%
     (n=8000→10000) vs +9.4% (n=6000→8000). The 44th mechanism
     FULLY breaks — the boundary retains ~25% as inter-structure
     void but the fill accelerates toward 100%. The 47th RESOLVES:
     all 8 runs have spanning clusters at ~97.5% — the bimodality
     is GONE. The 48th mechanism: the spanning cluster fraction
     converges to ~97.5%. H7=4/4 at both gains; 30th persists
     (stable 0/4). The Gompertz-to-logistic transition (Haugen &
     Gilbert 2022) is confirmed. **Important correction: the Moore
     8-neighbor percolation threshold is ~0.407, not ~0.593.**
     See `n10000_plateau_sweep.py`. NEXT: n=12000–15000 to test
     whether the fill continues toward 100% or plateaus at ~75%.

208. **8-seed or 16-seed percolation robustness — is the bimodal
     largest-component fraction a small-sample effect?** — DONE
     (Session 75). At n=10000, all 8 runs (2 gains × 4 seeds) have
     spanning clusters at ~97.5% — the bimodality at n=8000 (6/12
     giant, 6/12 two-halves) is GONE. The convergence is unimodal
     at 4-seed resolution. 16 seeds would further confirm, but the
     47th mechanism's resolution is clear: above the critical
     regime, the system is unimodally percolated. See
     `n10000_plateau_sweep.py`.

209. **The percolation threshold in the structure — does the spanning
     cluster fraction converge to 1 at n≥10000?** — DONE (Session 75).
     YES — the spanning cluster fraction converges to ~97.5% at
     n=10000 (all 8 runs). The 48th mechanism: the convergence value
     is ~97.5%, not 100% — the boundary retains ~25% of the grid as
     inter-structure void. The bimodality at n=8000 (48%/95%) is
     the critical regime's signature; above it (n=10000), the
     system is unimodally percolated. See `n10000_plateau_sweep.py`.

210. **The stretched exponential's theoretical basis — why does the fill cap
    follow a·exp(b·√n)?** — DONE (Session 93). The √n in the exponent is the
    diffusion length — the boundary's suppression range grows diffusively as
    √n (random-walk distance). The stretched exponential with exponent 1/2 is
    the signature of diffusion-limited dynamics, NOT the KJMA form (which gives
    compressed exponentials with α > 1 for interface-controlled growth). The √n
    unifies three scalings: g*∝1/√n (Laplace pressure), fill∝exp(b·√n)
    (stretched exponential), co-presence∝1/√n (intensive signal density). The
    fill cap is the inverse DLA: the boundary suppresses growth, and its
    suppression range is the diffusion length. Formalized in
    `concepts/gompertz-logistic-transition.md` (Session 93 section) and
    `synthesis.md`.

## From Session 75 (2026-10-05)

211. **The n=12000–15000 plateau — does the fill continue toward 100%
     or plateau at ~75%?** — DONE (Session 76).
     The fill SATURATES at ~100% at n=15000 (ncomp=1, largest_frac=100%).
     Fill jumped from ~75% (n=10000) to ~92% (n=12000) to ~100% (n=15000).
     The fill cap acceleration peaked at +17.5% (n=10000→12000) then
     decelerated to +8.2% (n=12000→15000) as the fill approached 100%.
     The 48th mechanism BREAKS: the ~25% void from Session 75 is GONE
     (ncomp=1, 100% largest). The boundary has zero capping power at
     n=15000 — the g=0.001 condition is identical to the no-inhibition
     control (g=0). The Gompertz-to-logistic transition is COMPLETE.
     H7=4/4 at both densities; 30th persists (stable 0/4). See
     `n12000_plateau_sweep.py`.

212. **The residual ~25% void — boundary footprint or structure
     porosity?** — DONE (Session 76). The void was a TRANSIENT, not a
     property. At n=10000 (Session 75), the spanning cluster fraction
     was ~97.5% (25% void). At n=15000, the fraction is 100% (ncomp=1) —
     the void is GONE. The no-inhibition control at n=12000 (g=0) fills
     100% (25600 cells, 1 component), identical to the g=0.001 condition
     at n=15000. The ~25% void was the boundary's last gasp in the
     transition regime (n=10000), not a stable property of the
     percolated regime. The 48th mechanism breaks.

213. **The Moore threshold correction — re-interpreting Sessions
     73–74** — The 2D site percolation threshold for Moore (8-neighbor)
     connectivity is ~0.407, not ~0.593 (which is for von Neumann
     4-neighbor). At n=8000 (fill ~60.7%), the system is well above
     ~0.407 — the bimodality is the boundary holding the structure
     at the edge of its coherent regime, not random percolation
     criticality near the threshold. This re-frames Sessions 73–74:
     the n=8000 bimodality is post-threshold boundary resistance,
     not near-threshold criticality. The system percolated at a
     much lower n (somewhere between n=1200 at 38% fill and n=8000
     at 61% fill). Where is the actual percolation transition in
     our system? A sweep of n=1200–4000 measuring the spanning
     cluster fraction would locate it. The boundary's coherent
     suppression delays the percolation transition to higher fill
     than the random-site threshold (~0.407).

214. **The Gompertz-to-logistic transition's formalization** — DONE (Session 79).
     Can the coherence parameter θ from Haugen & Gilbert (2022) be
     mapped to the boundary's gain g? The Gompertz limit (θ→0)
     corresponds to the coherent regime (low density, logarithmic
     fill cap); the logistic limit (θ=1) corresponds to the
     percolated regime (high density, fill → 100%). The transition
     happens at the percolation threshold — is there a critical θ*
     that corresponds to the Moore threshold ~0.407? This would
     formalize the analogy between the boundary's coherent
     suppression and Haugen & Gilbert's coherence framework.
     Formalized in `concepts/gompertz-logistic-transition.md`: θ
     maps to the fill fraction, the boundary's coherent suppression
     is the θ→0 field, and percolation (Moore ~0.407) is the
     symmetry-breaking transition. The three thresholds (30th, 44th,
     43rd) are expressions of the single coherence-to-pairwise
     phase transition. Open question: can θ be measured in our
     system? (#220)

## From Session 76 (2026-10-06)

215. **The fill cap's saturation functional form** — DONE (Session 77).
      The 19-point fill cap trajectory (n=550–15000) was fitted to six
      forms. The sub-saturation stretched exponential (a·exp(b·√n),
      R²=0.964) remains best but unbounded (predicts >100%). Among
      bounded forms, logistic (R²=0.941, n₉₉≈26600) and Gompertz
      (R²=0.922, n₉₉≈31800) underestimate the steep n=10000→15000
      rise. The saturation is a HARD ceiling (grid full), not a soft
      saturation. See `fill_cap_saturation_fit.py`.

216. **The 43rd mechanism's limit — where does g* hit zero?** —
      DONE (Session 77). The g* limit sweep (n=11000–14000 at g=0.001
      + no-inhibition controls) found the boundary's capping power
      (gap to no-inhib) decays exponentially: 16.2% → 8.3% → 4.3%
      → 1.2% → ~0 (n=15000). g* hits zero at n≈14000-15000 — the
      boundary becomes irrelevant when fill ≈ 99%. H7=4/4 at all
      densities. L2=0/4 at all densities. The 43rd's saturation
      point is n≈14000. See `g_star_limit_lean.py`.

217. **The 30th mechanism's permanence at very low gain** — DONE (Session 78).
     The persistence condition does NOT recover at g=0.0001 at n=3000
     (~44% fill): stable=0/2. The 30th mechanism is truly permanent — it
     is not a gain-tuning problem but a structural property. The boundary
     cannot maintain stable composition above ~44% fill at ANY gain tested
     (g=0.0001–0.005). The 46th mechanism's strongest form: the persistence
     condition has a hard density ceiling (~44% fill) independent of gain,
     like a percolation threshold for autopoietic boundaries. See
     `thirtieth_permanence.py`.

218. **The fill cap's saturation as a design principle** — DONE (Session 79).
     The fill cap saturates at ~100% at n=15000 — the boundary's coherent
     suppression has a finite density range, above which the system
     percolates and composition is impossible. This is a design
     principle for stigmergic systems: the boundary's coherent
     suppression has a finite density range. Above that range, the
     system percolates and the boundary is irrelevant — composition
     requires the density to be within the coherent regime (below
     ~44% fill for stable composition, below ~75% for any
     composition). This connects to the Gompertz-to-logistic
     transition: the design principle is to keep the system in the
     Gompertz (coherent) regime, not the logistic (pairwise) regime.
     Formalized as standalone concept file `concepts/gompertz-logistic-transition.md`.

219. **The Gompertz-to-logistic transition's formalization** — DONE (Session 79).
     Can the coherence parameter θ from Haugen & Gilbert (2022) be
     mapped to the boundary's gain g? The Gompertz limit (θ→0)
     corresponds to the coherent regime (low density, logarithmic
     fill cap); the logistic limit (θ=1) corresponds to the
     percolated regime (high density, fill → 100%). The mapping is
     formalized in `concepts/gompertz-logistic-transition.md`: θ maps
     to the fill fraction, the boundary's coherent suppression is the
     θ→0 field, and percolation (Moore ~0.407) is the symmetry-
     breaking transition. The three thresholds (30th ~44%, 44th ~75%,
     43rd ~100%) are expressions of the single coherence-to-pairwise
     phase transition. Open question: can θ be measured in our system?

220. **Can the coherence parameter θ be measured in our system?** —
     Haugen & Gilbert define θ as the coupling between nodes on a
     network. Our grid has Moore 8-neighbor connectivity — the
     coupling is the deposit/excavate rule's sensitivity to local
     curvature. Can θ be extracted from the fill cap's functional
     form? If the sub-percolation log fit (R²=0.991) corresponds to
     θ→0 and the super-percolation regime corresponds to θ→1, then
     the fill cap's functional form encodes θ. Test: measure the
     fill cap at different curvature sensitivities (deposit_prob_gain)
     — does higher gain shift the effective θ?

221. **Grid-size scaling of the fill cap** — DONE (Session 80).
     The surface-to-volume prediction is FALSIFIED. At matched density
     (n_80 = n_160/4), 80×80 fills systematically MORE than 160×160 —
     the gap widens from -14% (n_80=75) to +24% (n_80=250). The fill
     cap depends on absolute n, not density. The 50th mechanism: the
     fill cap is per-termite, not per-area. The boundary acts on the
     co-presence signal (intensive), not the deposit rate (extensive).
     The Gompertz-to-logistic thresholds are fill-fraction thresholds,
     not density thresholds. H7=4/4, L2=4/4 at all 16 combos on 80×80.
     See `grid_fill_cap_scaling.py`.

     ## From Session 80 (2026-10-11)

222. **Test a third grid size (320×320)** — DONE (Session 81).
     The fill cap scales with absolute n, not density (the 50th mechanism).
     At matched density (23.4/kc), fill DECREASES monotonically across all
     three grid sizes: 80×80 (48.26%) > 160×160 (31.23%) > 320×320 (24.72%).
     The per-density prediction is falsified at a third grid size. The 53rd
     mechanism: without the boundary, the fill IS density-dependent (29.26%
     ≈ 29.47% at 11.7/kc); the boundary converts density-dependence into
     n-dependence by acting on the intensive co-presence signal. The absolute
     cells are NOT the same across grids (the boundary is weaker on larger
     grids — sparser co-presence signal). Composition is 0/4 on 320×320 (all
     fragmented), H7=4/4. See `grid_fill_cap_320.py`.

223. **Explain the n=75 sign flip** — At n_80=75, 80×80 fills LESS
     than 160×160 (29.5% vs 43.5%). At n≥150, it fills more. The sign
     flip at the lowest density is unexplained. Is it a boundary
     effect (small structure relative to grid) or a low-n artifact?
     Inspect the structure sizes and B_max at n=75 on 80×80 vs n=300
     on 160×160.

224. **The 52nd mechanism — the co-presence signal is intensive** —
     The boundary acts on the co-presence signal (min of dilated
     ID-tagged material), which depends on the spatial arrangement
     of material, not its total amount. This is an intensive property.
     The fill (total material) is extensive. The disconnect between
     the extensive fill and the intensive boundary signal is why the
     surface-to-volume constraint fails. Formalize this as a concept
     file connecting the extensive/intensive distinction in
     thermodynamics to stigmergic signals.

## From Session 81 (2026-10-12)

225. **Test a third density on 320×320 (46.9/kc, n=4800)** — DONE (Session 83).
     The 50th mechanism is confirmed at a third density: fill decreases
     monotonically 80×80 (64.84%) > 160×160 (38.47%) > 320×320 (36.21%).
     The no-inhibition fill at 46.9/kc is ~99.5–99.6% on both 160×160 and
     320×320. The monotonic decrease holds at all three densities tested
     (11.7/kc, 23.4/kc, 46.9/kc). See `copresence_density_sweep.py`.

226. **Density-dependent gain on 320×320 — can g ∝ grid²/n compensate?**
     The boundary is weaker on larger grids (sparser co-presence
     signal). The absolute cells at n=1200 are 1.65× higher on 320×320
     than 160×160. Can a higher gain compensate? Test: 320×320 at
     g=0.04 (4× the 160×160 optimal g=0.01) — does the higher gain
     restore the boundary's suppression to the 160×160 level? If
     fill_320(1200, g=0.04) ≈ fill_160(300, g=0.01) = 43.49%, the
     gain compensation works. If not, the co-presence signal's
     sparsity is not gain-compensable.

227. **Formalize the 53rd mechanism as a concept file (#224, #227)** —
     DONE (Session 82). Created
     `concepts/extensive-intensive-signals.md` formalizing the
     extensive/intensive signal distinction: the fill (extensive) is
     density-dependent; the co-presence signal (intensive) is
     arrangement-dependent. The boundary acts on the intensive signal,
     converting the extensive fill's density-dependence into n-
     dependence. Added as the 15th member of the two-wire principle.
     Updated `concepts/two-wire-principle.md` (15 members) and
     `synthesis.md`.

## From Session 82 (2026-10-13)

228. **The gain compensation test — is the co-presence signal's sparsity
     gain-compensable?** — DONE (Session 82).
     The 53rd mechanism predicts the boundary's weakness on larger grids
     is a structural property of the co-presence signal's spatial
     arrangement (intensive), not a gain-tuning problem (extensive).
     Test: 320×320 at n=1200 × g=[0.01–0.12] × 4 seeds + 160×160 at
     n=300 × g=[0.01, 0.04] × 4 seeds (direct comparison at matched
     density). Prediction: NOT gain-compensable — gain amplifies
     magnitude (extensive), it cannot fix spatial coverage (intensive).
     See `gain_compensation_320.py`.

229. **The n=75 sign flip — why does 80×80 fill LESS than 160×160 at the
     lowest density?** — RESOLVED (Session 82). The sign flip was an
     extrapolation artifact. The 43.49% reference (fill_cap_form_fit.json
     n=3000) was misattributed to n=300. The actual 160×160 fill at n=300
     is 21.29% (directly measured). With the correct value, the monotonic
     decrease holds: 80×80 (29.47%) > 160×160 (21.29%) > 320×320 (15.82%).

230. **The co-presence signal's spatial density as a measurable
     quantity** — DONE (Session 83). Measured directly at two densities
     (23.4/kc, 46.9/kc) across three grid sizes. The co-presence COVERAGE
     saturates at ~98–100% (not discriminating). The co-presence MEAN is
     non-monotonic and endogenous — the 53rd mechanism's "intensive"
     framing is refined: the co-presence at steady state is extensive
     (scales with absolute material/n), not intensive. The n-dependence
     comes from the normalization (extensive B / intensive b_scale).
     Methodology lesson: a signal inside a feedback loop cannot test the
     loop's causality. See `copresence_density_sweep.py`.
     scaling directly.

## From Session 83 (2026-10-14)

231. **The co-presence at steady state is endogenous — measure it in
    no-inhibition runs** — DONE (Session 84).
    The co-presence signal at steady state is shaped by the boundary's
    feedback loop (both cause and consequence). To cleanly test the
    intensive/extensive distinction, measure the co-presence in
    no-inhibition runs (where the boundary doesn't shape the fill).
    Without the boundary, the fill is density-dependent, so the
    co-presence should also be density-dependent (if intensive) or
    n-dependent (if extensive). The no-inhibition runs use mode="hetero"
    with g=0 (ID tagging, focal bias, no boundary suppression).
    RESULT: The 53rd mechanism is FALSIFIED. The fill is n-dependent
    EVEN WITHOUT the boundary (48.33% → 31.58% → 24.95% at 23.4/kc g=0).
    The n-dependence is from the focal bias (1-cell steps — an absolute
    spatial scale), not the boundary. The boundary adds <0.5% at g=0.01.
    The co-presence is extensive (confirmed without the boundary: cp_mean
    0.330 → 0.293 → 0.452, same non-monotonic pattern). The 53rd
    mechanism's original control (mode="none") was confounded — it changed
    two variables (focal bias + boundary) simultaneously. Methodology
    lesson: the control must isolate one variable at a time. See
    `no_inhib_copresence_sweep.py`.

232. **The b_scale as a measurable intensive quantity** — DONE (Session 90).
    The b_scale (95th percentile of initial co-presence) was measured
    directly at 23.4/kc across 80×80 and 160×160 with absolute and
    relative dilation. RESULT: b_scale is n-dependent with absolute
    dilation (0.124 vs 0.004, 31× gap) and DENSITY-DEPENDENT with
    relative dilation (0.124 vs 0.124, identical). The dilation radius
    is the sole cause of b_scale's n-dependence. The b_scale is intensive
    (a local maximum from the seed Gaussian, not a total). See
    `relative_scale_sweep.py`.

233. **The co-presence mean's non-monotonicity — why does it decrease
     from 80×80 to 160×160 but increase to 320×320?** — DONE (Session 92).
     The non-monotonicity is a **composition-quality artifact**. cp_total is
     extensive (monotonic: 2192 → 7141 → 45766 at 23.4/kc). cp_mean =
     cp_total/grid² is NOT intensive — it depends on the spatial arrangement
     (coexist vs fragmented), which changes with grid size. At 320×320 the
     structures fragment (0/2 coexist, 60-80 components/region), spreading
     both IDs' material across the grid → co-presence high everywhere
     (cp_frac_high 0.796 vs 0.694). At 160×160 the structures coexist (4/4),
     concentrating co-presence at the midline → lowest mean. The pattern
     holds without the boundary (g=0.0): cp_mean still 0.330 → 0.293 → 0.452,
     and 320×320 still fragments — the cause is composition quality, not the
     boundary. b_scale (initial co-presence, before dynamics) remains the
     cleanest intensive measure. Methodology lesson: a spatial average of a
     signal with different meanings in different spatial regimes (boundary
     vs interior) is not a clean measure of either — the control-arm pattern
     (#75) at a new level. See `cp_mean_nonmonotonic_analysis.py`.

## From Session 84 (2026-10-15)

234. **The absolute-spatial-scale principle — any mechanism that acts
     through an absolute spatial scale converts density-dependence into
     n-dependence** — DONE (Session 85, concept file Session 86).
     The 53rd mechanism's falsification reveals a
     deeper principle: the focal bias (1-cell step), the dilation
     radius (8-cell), and the boundary (acting on co-presence) are ALL
     absolute spatial scales. On a larger grid, each covers a smaller
     fraction of the grid, making it less effective. This converts
     density-dependence (same effect at same density) into n-dependence
     (weaker effect at same density on larger grid). The 53rd mechanism
     attributed this to the boundary; the 50th mechanism attributed it
     to absolute n. The deeper principle: ANY absolute-spatial-scale
     mechanism produces n-dependence. Could formalize as: a mechanism
     with spatial scale σ produces fill(n) = f(n/σ²), not f(n/grid²).
     The focal bias has σ=1 (step size); the dilation has σ=8; the
     boundary acts through the co-presence which has σ=dilation radius.
     **Session 85:** confirmed — the fill is density-dependent without
     the focal bias (spread 2.23%) and n-dependent with it (spread 23.38%).
     LOCAL absolute scales (1-cell stencils) are scale-invariant; GLOBAL
     absolute scales (fixed home center) are not. **Session 86:** concept
     file `concepts/absolute-spatial-scale-principle.md` created. The 53rd
     mechanism is partially rescued at high gain (g=0.3): the boundary
     produces a small n-dependent effect (spread 3.31%, 14% of the focal
     bias's 23.38%). The boundary is a hybrid: local co-presence computation
     (scale-invariant) + global n-dependent magnitude (extensive).

235. **Test the boundary's n-dependence at higher gains (g=0.3+)** —
     DONE (Session 86).
     At g=0.01 the boundary adds <0.5% to the fill. But at higher gains
     (g=0.3+), the boundary may contribute significantly to n-dependence.
     Test: mode="hetero" at g=0.3 with vs without the focal bias
     (movement_bias=0.3 vs 0.0) at matched density across grid sizes.
     If the boundary's n-dependence is gain-dependent, the 50th
     mechanism's n-dependence at low gain is from the focal bias, but
     at high gain it's from the boundary. This would partially rescue
     the 53rd mechanism — the boundary DOES convert density-dependence
     into n-dependence, but only at high gains where its suppression
     is strong enough to matter.
     **RESULT:** The 53rd mechanism IS partially rescued at high gain.
     At g=0.3 with no focal bias (bias=0), the fill decreases
     monotonically: 54.92% → 54.14% → 51.61% (spread 3.31%), n-dependent.
     The boundary DOES convert density-dependence into n-dependence —
     but weakly (3.31% vs focal bias's 23.38% = 14%). The 50th mechanism
     is primarily from the focal bias (86%) with a small boundary
     contribution (14%). The co-presence at steady state is extensive
     (scales with n), so more termites on larger grids produce more
     co-presence, stronger B, more suppression. The effect is small
     because the boundary's response curve saturates. See
     `high_gain_boundary_sweep.py`. NEXT: finer gain sweep (g=0.05–0.2)
     to map the transition from negligible to visible.

236. **Measure co-presence with NO focal bias and NO boundary** — DONE
     (Session 85).
     Ran mode="hetero" g=0 with movement_bias=0 (no focal bias, no
     boundary, ID-tagged deposits) at 23.4/kc across 80×80, 160×160,
     320×320. RESULT: the fill IS density-dependent without the focal
     bias (66.25% ≈ 66.49% ≈ 64.26%, spread 2.23%). With the focal bias
     (bias=0.3), the fill is n-dependent (48.33% → 31.58% → 24.95%,
     spread 23.38%). The absolute-spatial-scale principle (#234) is
     CONFIRMED: the focal bias was the sole source of n-dependence.
     The curvature channel's local operations (1-cell stencils) are
     scale-invariant at matched density — they depend on local shape,
     not grid size. LOCAL absolute scales are scale-invariant; GLOBAL
     absolute scales (fixed home center) are not. Determinism verified.
     See `no_focal_no_boundary_sweep.py`.

237. **Formalize the absolute-spatial-scale principle as a concept file**
    — DONE (Session 86).
    The LOCAL vs GLOBAL distinction (local field theories vs global
    reference frames) deserves a standalone concept file. The
    principle: any mechanism acting through a global absolute spatial
    scale converts density-dependence into n-dependence; local absolute
    scales are scale-invariant at matched density. Maps onto gauge
    theory (local interactions are renormalizable; global references
    are not). Cheap: pure synthesis from Session 85's data.
    **Session 86:** concept file `concepts/absolute-spatial-scale-principle.md`
    created. Includes the high-gain nuance: the boundary is a hybrid (local
    co-presence computation + global n-dependent magnitude). The LOCAL/GLOBAL
    distinction is not binary.

238. **Test the boundary's n-dependence at higher gains (continuation of
    #235)** — DONE (Session 86).
    At g=0.01 the boundary adds <0.5% to the fill. At higher
    gains (g≥0.3) the boundary may contribute to n-dependence. Test:
    mode="hetero" g=0.3 with vs without the focal bias (movement_bias=0
    vs 0.3) at matched density across grid sizes. If the boundary
    contributes at high gain, the 50th mechanism has two components
    (focal bias at low gain, boundary at high gain); if not, the 50th
    mechanism is entirely from the focal bias.
    **RESULT:** The boundary DOES contribute at high gain — partially
    rescuing the 53rd mechanism. The fill at g=0.3, bias=0 is weakly
    n-dependent (spread 3.31%, 14% of the focal bias's 23.38%). The 50th
    mechanism has two components: focal bias (86%) + boundary (14%) at
    high gain. See `high_gain_boundary_sweep.py`.

## From Session 86 (2026-10-22)

239. **Finer gain sweep — map the transition from negligible to visible
     boundary n-dependence** — DONE (Session 87).
     The 53rd mechanism's partial rescue at g=0.3 (spread 3.31%) vs
     falsification at g=0.01 (<0.5%) suggests a transition somewhere in
     between. A finer sweep (g=0.0, 0.05, 0.1, 0.15, 0.2, 0.3 at bias=0,
     80×80 n=150 4 seeds + 160×160 n=600 2 seeds) mapped the transition.
     RESULT: **the transition is GRADUAL, not a phase transition.** Spread
     goes 0.54% (g=0) → 0.72% (g=0.05) → 2.21% (g=0.1) → 2.21% (g=0.15)
     → 2.72% (g=0.2) → 1.30% (g=0.3). First crossing of 2% at g=0.1.
     The spread is **non-monotonic**: it peaks at g=0.2 then drops at g=0.3
     because the boundary's response curve saturates at very high gain,
     reducing the differential between grids. The 53rd mechanism is a
     **saturating amplifier** with a narrow bandwidth (g≈0.1–0.2), not a
     threshold. Cross-domain: maps onto gain margin in control theory —
     below crossover the controller is too weak; in bandwidth it
     differentiates; above it saturates. The 2-grid spread underestimates
     the 3-grid n-dependence (1.30% vs Session 86's 3.31%). See
     `finer_gain_sweep.py`. NEXT: 46.9/kc density at high gain (#240),
     non-additive interaction (#241).

240. **The 46.9/kc density at high gain — does the boundary's
     n-dependence strengthen?** — DONE (Session 88).
     At 46.9/kc (2× the 23.4/kc density), the spread is 2–5× stronger
     at every gain: 3.24% (g=0) → 3.64% (g=0.05) → 5.04% (g=0.1) →
     5.44% (g=0.15) → 3.93% (g=0.2) → 6.00% (g=0.3). The boundary's
     n-dependence DOES strengthen with density. But at g=0 the fill
     is already n-dependent (3.24% vs 23.4/kc's 0.54%) — a ceiling
     effect: the 80×80 grid saturates at 99.30% and can't express
     further suppression. The 100% fill ceiling compresses the
     spread metric at high density, underestimating the true
     n-dependence. Methodology lesson: the metric-ceiling rule (#61)
     recurring — a bounded metric (max 100%) cannot test effects
     near its ceiling. L2 is 0/4 at all gains (no composition without
     focal bias at this density). H7=4/4 at all gains. See
     `higher_density_gain_sweep.py`.

241. **The non-additive interaction between focal bias and boundary** —
     DONE (Session 89).
     A 2×2 factorial {bias=0, bias=0.3} × {g=0, g=0.3} at 23.4/kc found the
     combined spread (14.54%) < additive prediction (17.43%) — SUB-ADDITIVE
     (interaction −2.89%). The focal bias weakens the boundary by 20–23%
     (b_max: 57.66→45.81 on 80×80, 66.19→51.06 on 160×160) by concentrating
     material → less co-presence → weaker B. The boundary's suppression
     effect is reduced 55–78% by the focal bias (asymmetric: more reduction
     on larger grid). The focal bias's suppression is reduced 29–35% by the
     boundary. The combined spread (14.54%) < focal-only spread (16.67%) —
     the boundary partially offsets the focal bias's n-dependence. The
     two-wire principle's 16th member: two mechanisms sharing a state
     variable are not on separate wires. See `nonadditive_sweep.py` and
     H5 Session-89 refinement.

## From Session 88 (2026-10-23)

242. **The ceiling effect as a metric pathology — a bounded metric
     cannot test effects near its ceiling** — DONE (Session 93).
     Session 88 found the spread metric (fill_80 - fill_160) is
     compressed by the 100% fill ceiling at high density: the 80×80
     grid saturates at 99.30% and cannot express further suppression,
     so the spread underestimates the true n-dependence. This is the
     metric-ceiling rule (#61) recurring at the measurement level.
     Formalized in `concepts/extensive-intensive-signals.md` (Session
     93 section).

## From Session 90 (2026-10-23)

243. **The relative-scale test — does making all spatial scales relative
     eliminate n-dependence?** — DONE (Session 90).
     The absolute-spatial-scale principle's central prediction: if ALL
     spatial scales are made relative (step ∝ size, radius ∝ size), the
     system becomes density-dependent. 2 conditions × 2 grids × 4 seeds
     at 23.4/kc: absolute (80×80 step=1 radius=8, 160×160 step=1 radius=8)
     vs relative (80×80 step=1 radius=8, 160×160 step=2 radius=16).
     RESULT: PARTIALLY CONFIRMED — the split follows the
     extensive/intensive distinction:
     - b_scale (intensive): 0.124 vs 0.004 absolute (31×), 0.124 vs
       0.124 relative (0×) — density-dependent with relative dilation.
     - Composition quality cf (intensive): spread 0.288→0.012 (24×
       reduction), stable 3/4→4/4 — density-dependent with relative
       scales.
     - Fill (extensive): spread 8.20%→9.45% — n-dependent with BOTH.
       Making the focal step relative OVERCORRECTED (stronger
       concentration → lower fill → larger spread).
     The extensive/intensive distinction in thermodynamics maps onto the
     measure-type distinction in stigmergic systems. See
     `relative_scale_sweep.py`.

244. **The extensive/intensive measure-type distinction as a formal
     concept** — DONE (Session 93). The relative-scale test revealed that the
     absolute-spatial-scale principle applies to intensive measures
     (b_scale, composition quality) but not to extensive measures
     (fill). Formalized in `concepts/extensive-intensive-signals.md`
     (Session 93 "Measure-Type Distinction" section). The fill is extensive
     (total material) and inherently n-dependent when a global mechanism (focal
     bias) is present; the composition quality is intensive (fraction) and
     density-dependent when the global mechanism's spatial scale is relative.
     This is the thermodynamic analog: extensive quantities (volume) scale
     with system size; intensive quantities (pressure) do not. cp_mean is NOT
     intensive (Session 92) — it conflates boundary co-presence with
     fragmentation co-presence. b_scale (initial co-presence) remains the
     cleanest intensive measure.

245. **Test at a third grid size (320×320) for the relative-scale
     sweep** — DONE (Session 91).
     The extensive/intensive measure-type distinction is confirmed at a
     third grid size. With relative scales (radius=32, step=4) on 320×320
     at 23.4/kc: b_scale = 0.123749 (EXACT MATCH with 80×80 control),
     cf = 1.000 (matches/exceeds 0.988), coexist = 2/2, stable = 2/2.
     With absolute scales (radius=8): b_scale = 0.000000, cf = 0.000,
     coexist = 0/2. The fill (13.77%) remains n-dependent with both.
     The thermodynamic extensive/intensive distinction is confirmed at
     all three grid sizes (80×80, 160×160, 320×320). See
     `relative_scale_320_sweep.py`. The 320×320 relative runs took 55 min
     for 2 seeds (radius=32 Moore dilation is extremely expensive).

## From Session 94 (2026-10-25)

246. **Is the 30th mechanism's ceiling the Moore percolation threshold?** —
     DONE (Session 94).
     The 30th mechanism's persistence ceiling (~43.6% fill, where stable
     composition becomes impossible at any gain) was suspected to be the
     Moore 8-neighbor site percolation threshold (~40.7%). It is NOT.
     Compiling the fill-vs-stability data from 16 plateau sweep files (77
     data points, 27 density levels, n=260–15000 on 160×160):
     - Last n with any stability: n=2500, fill=42.08% (1.38pp above Moore)
     - First n with ALL gains stable=0: n=3000, fill=43.63% (2.93pp above Moore)
     - At the Moore threshold (fill ≈ 40.7%, n=1800), stability is still 2/4
     - Actual structure percolation (spanning cluster): ~59% (n=8000, Session 74)
     - Gap (collapse − Moore) = 2.93pp > noise (~0.2%)
     Three distinct thresholds: Moore (~40.7%, random site connectivity),
     30th (~43.6%, boundary over-splitting), actual percolation (~59%,
     spanning cluster). The 30th is percolation-ADJACENT (the boundary's
     coherent suppression degrades near the Moore threshold) but not the
     percolation threshold itself. The 30th is the loss of coherent
     *stability*; the actual percolation is the loss of coherent *capping*.
     See `percolation_threshold_analysis.py`, `percolation_threshold_viz.json`.

247. **Does the 30th ceiling shift with grid size?** — DONE (Session 95).
    If the 30th ceiling is the Moore threshold (a universal constant), it should
    be the same fill fraction on all grid sizes. If it's boundary-specific, it
    might shift. The 50th mechanism (fill depends on absolute n, not density)
    means the fill at a given n is grid-size-dependent — so the n at which the
    30th ceiling is reached differs by grid size, but the fill FRACTION might
    be universal. Test: run plateau sweeps at high density on 80×80 and 320×320,
    find the fill% at which stability collapses on each grid. RESULT: the 30th
    ceiling is NOT universal. On 80×80, stability persists at 64–76% fill
    (23–35pp above the Moore threshold). The degradation is gradual (4/4 → 3/4
    → 2/4 → 1/4 over 64–76% fill) with no sharp collapse, and shows
    UNDER-splitting (late_lc/rc < 1, structures too compact) not over-splitting
    (late_lc/rc > 3, the 160×160's 30th mode). The 30th is about absolute
    structure size relative to the boundary's spatial scale (dilation radius
    8 cells), not fill fraction. The boundary's fill-capping power is negligible
    on 80×80 (fill with/without boundary nearly identical). The absolute-
    spatial-scale principle (#234) explains the shift: the boundary's spatial
    scales (8-cell dilation, 1-cell step) are relatively wider on 80×80 (10%
    of grid) than on 160×160 (5%). See `grid80_high_density_plateau.py`,
    `output/grid80_vs_grid30_threshold.json`.

248. **What causes the 2.93pp gap?** — DONE (Session 95, resolved by #247).
    The 30th ceiling is ~3pp above the Moore threshold on 160×160. Is this
    because (a) the boundary retains some capping power above the Moore
    threshold, or (b) the 30th is a fundamentally different mechanism
    (over-splitting, not connectivity)? The 80×80 data (#247) resolves this:
    the 30th is (b) — a boundary-specific mechanism. On 80×80, the 30th
    ceiling is 30+pp above the Moore threshold — the proximity on 160×160 is
    coincidental. The 30th is the loss of coherent *stability* (boundary
    over-splitting at large absolute structure size); the actual percolation
    (~59%) is the loss of coherent *capping* (spanning cluster formation).
    These are on different axes with different grid-size dependencies.

## From Session 95 (2026-10-26)

249. **Does the 30th ceiling shift on 320×320?** — On 320×320, the boundary's
     dilation radius (8 cells) is only 2.5% of the grid width. The 30th ceiling
     should be at a LOWER fill fraction than on 160×160 (~43.6%). This would
     confirm the absolute-spatial-scale explanation: the 30th ceiling decreases
     as the boundary's spatial scale becomes a smaller fraction of the grid.
     Test: run a plateau sweep at high density on 320×320, find the fill% at
     which stability collapses. Prediction: the 30th ceiling is below ~43.6%
     on 320×320 (possibly ~35-40%).

250. **Is the 30th ceiling about absolute structure size or the
     structure-to-boundary ratio?** — DONE (Session 96).
     The 30th ceiling is about the structure-to-boundary RATIO, not absolute
     structure size. Varying the dilation radius on 160×160 at fixed n shifts
     the ceiling: r=4 (2.5% of grid) → ~40% fill (over-splitting, lc/rc > 3);
     r=8 (5%) → ~43.6% (over-splitting, lc/rc > 5); 80×80 r=8 (10%) → ~64-76%
     (under-splitting, lc/rc < 1). At the same fill (~41%), r=4 gives stable=0/4
     while r=8 gives stable=3/4 — the ceiling shifted ~3pp with a 2× narrower
     boundary. The degradation mode shifts from over-splitting (narrow,
     diffusion-limited) to under-splitting (wide, interface-controlled) — the
     spatial analog of the KJMA crossover (Session 93). The 30th ceiling is
     where the boundary's spatial granularity matches the structure's: too fine
     and it fragments, too coarse and it over-compacts. The r=16 test on 160×160
     (10% of grid) was not completed — 16 Moore dilation passes per step makes
     160×160 runs intractably slow. The 80×80 r=8 data (10% of grid) serves as
     the equivalent. Determinism verified. See `dilation_radius_focused.py`,
     `output/dilation_radius_30th_focused.json`, `dilation_radius_30th_viz.html`.

251. **The boundary's fill-capping role is grid-size-dependent** — On 80×80,
     the boundary's fill-capping power is negligible (fill with/without boundary
     nearly identical). On 160×160, the boundary IS the primary fill-capping
     mechanism (87–100% without → ~44% with). The curvature channel alone caps
     fill at ~76% on 80×80 but ~100% on 160×160 (without boundary). Why does the
     curvature channel's own fill cap depend on grid size? Is it the absolute
     spatial scale of the curvature computation (1-cell Laplacian) relative to
     the structure size? The 50th mechanism (fill depends on absolute n) might
     be the curvature channel's own absolute-spatial-scale effect.

## From Session 96 (2026-10-27)

252. **Map the over-splitting → under-splitting crossover** — DONE (Session 97).
     The crossover does NOT happen at r=10 (6.25%) or r=12 (7.5%) on 160×160 —
     both are still over-splitting (lc/rc = 5–7). The 30th ceiling saturates at
     ~43% for r ≥ 8 on 160×160: r=10 and r=12 give the same ceiling as r=8.
     The crossover requires r/grid ≥ 10% (the 80×80 r=8 regime), which on 160×160
     means r ≥ 16 (intractably slow with the current O(r²) dilation, but the
     separable max-filter optimization makes it feasible — verified identical
     to original). H7=8/8 at all configs. Determinism verified. See
     `crossover_sweep.py`, `output/crossover_sweep.json`, `crossover_viz.html`.

253. **Is the 30th ceiling the matched-granularity point?** — DONE (Session 97).
     NO. At the ceiling, L/r = 18.2 (r=4), 9.3 (r=8), 7.4 (r=10), 6.2 (r=12) —
     all >> 1. The matched-granularity point (L=r) would be at fill ≈ 0.1–2%,
     far below the ceiling (~43%). The ceiling is DYNAMICAL (suppression vs
     growth rate), not GEOMETRIC (L=r). The KJMA crossover analogy (Session 96)
     conflated the dynamical ceiling with the geometric matched point.

## From Session 97 (2026-10-28)

254. **Test r=16 on 160×160 (10% of grid) with the separable max-filter** —
     DONE (Session 98). The separable max-filter optimization (O(2r) instead of
     O(r²)) makes r=16 on 160×160 tractable. This is the direct test of whether the
     over-splitting → under-splitting crossover happens at r/grid = 10% on the SAME
     grid (not confounded by the 80×80 grid-size effect). RESULT: r=16 on 160×160 is
     STILL over-splitting (4 seeds, n=3000 fill=43.1% lc=5.35 rc=6.14; n=5000 fill=47.7%
     lc=5.67 rc=5.38). The 80×80 r=8 under-splitting is a GRID-SIZE effect (the 50th
     mechanism), not a boundary-width effect. The degradation mode is FILL-DEPENDENT:
     over-splitting at low fill (~43–48%), under-splitting at high fill (~64–76%).
     The 30th ceiling is a dynamical phase transition (growth ∝n exceeds suppression
     ∝√n). See `r16_crossover_sweep.py`, `output/r16_crossover_sweep.json`,
     `crossover_viz.html`.

255. **Is the 30th ceiling a dynamical phase transition?** — DONE (Session 98).
     YES. The growth rate (∝ n, extensive — deposit rate × n_termites) competes with
     the suppression rate (∝ √n, intensive — the boundary's suppression through the
     co-presence signal, whose spatial scale is the diffusion length √n). At the
     ceiling, the extensive growth rate exceeds the intensive suppression rate.
     This maps onto the Gelimson & Golestanian (2015, PRL 114, 028101) dynamical
     phase transition in chemotactic cell colonies: a sharp transition from
     controlled growth (interactions regulate growth, weakly coupled fixed point)
     to uncontrolled growth (growth overwhelms interactions, strongly coupled
     fixed point). The transition has nontrivial critical exponents (superdiffusive
     motion, α=1.72 in 2D). Their weakly coupled fixed point ↔ our stable regime;
     their strongly coupled fixed point ↔ our over-splitting regime. The √n in both
     suppression rate and diffusion length is the same quantity — the diffusion-
     limited signature (Session 93). Open: can the critical exponents be measured
     in our system?

256. **The separable max-filter as a methodology lesson** — DONE (Session 98).
     The dilation function was O(r²) per call, making r > 12 intractable on 160×160.
     The separable decomposition (max over y, then max over x) is O(2r) — a 50×
     speedup for r=16 (32 shifts vs 1088). This is the algorithmic analog of the
     methodology rules: compute the ceiling of your cost function before deciding
     what's tractable. The optimization was verified identical to the original
     (allclose at r=4,8,10,12).

## From Session 99 (2026-10-30)

257. **Can the critical exponents be measured?** — DONE (Session 100).
     Gelimson & Golestanian found superdiffusive motion (α=1.72) at the
     dynamical critical point. The cell count MSD exponent α_nc was
     measured at 4 densities (n=1500, 2500, 3000, 4000) using
     run_two_region_hetero with 2000 steps, sample_every=10 (200 samples).
     The detrended MSD: MSD(τ) = Var(C(t+τ) − C(t)).
     RESULT: α_nc is superdiffusive (>1) at ALL densities, decreasing
     monotonically: 1.729 (n=1500, R²=0.998), 1.643 (n=2500), 1.469
     (n=3000), 1.255 (n=4000). α_nc=1.729 at n=1500 matches G&G's 2D α=1.72
     to 3 sig figs. BUT this is the GROWTH-PHASE exponent, not the
     steady-state critical exponent — the fill values (48–75%) are above
     the steady-state 30th ceiling (~43.6%), meaning the system is in the
     growth/overshoot phase. The exponent decreases with n as growth
     saturates. The component count exponents (α_lc, α_rc) are subdiffusive
     (~0.5–0.8). Methodology lesson (#260): the growth-phase MSD exponent
     is NOT the steady-state critical exponent. See `critical_exponents.py`,
     `output/critical_exponents.json`, `critical_exponents_viz.html`.

258. **Can β be predicted from system parameters?** — β = 1.263 was calibrated
     from the ceiling. Can it be derived from the boundary's spatial scale
     (dilation radius 8), the gain (0.001), and the deposit rate? This would
     make the n_c prediction truly a priori (not calibrated from the measured
     ceiling). The balance formula is n_c = (β/α)² — if β can be derived from
     the system parameters, the entire ceiling is predicted without measurement.

259. **Does the 30th ceiling shift with the curvature channel's spatial scale
     on 320×320?** — DONE (Session 102).
     The 30th ceiling on 320×320 is BELOW ~25% fill — stability is 0/4 at all n
     values tested (6000, 8000, 10000; fill 40–58%), even at fill=39.67% (below
     the 160×160 ceiling of 43.6%). Combined with Session 81's 0/4 at n=1200
     (fill=25%), the ceiling on 320×320 is below ~25%. The absolute-spatial-scale
     principle is confirmed at three grid sizes: ceiling fill% scales with r/grid
     (80×80 10% → ~70%, 160×160 5% → ~43.6%, 320×320 2.5% → below ~25%). The
     54th mechanism: the 30th ceiling is grid-size-dependent. The boundary's
     fill-capping power is negligible on 320×320 (~1% gap vs ~56% on 160×160).
     H7=4/4 at all n values. See `grid320_30th_ceiling.py`,
     `output/grid320_30th_ceiling.json`, `grid320_30th_ceiling_viz.html`.

260. **The irreversibility as a methodology lesson** — DONE (Session 100).
     The balance ratio is non-monotonic (0.74 → 1.13 → 0.51), but the
     system stays unstable at high fill because the phase transition is
     irreversible. This is a general lesson: a balance ratio that drops
     below the threshold does NOT mean the system recovered — the first
     crossing is the transition; the subsequent behavior is the carrying
     capacity on an already-transitioned system. A non-monotonic balance
     ratio does not imply reversibility. This lesson was strengthened in
     Session 100: the growth-phase MSD exponent (α_nc = 1.73, matching
     G&G's 2D critical exponent 1.72) is NOT the steady-state critical
     exponent — a transient measurement does not characterize the steady
     state, just as a non-monotonic balance ratio does not imply
     reversibility. Both are instances of the same lesson: the dynamics
     during a transient or after a transition do not characterize the
     equilibrium or pre-transition state.

## From Session 102 (2026-11-05)

261. **Can a larger dilation radius (r=16 or r=32) on 320×320 rescue the 30th
     ceiling?** — DONE (Session 103).
     The r/grid scaling is FALSIFIED. r=16 on 320×320 (r/grid = 5%, matching
     160×160 r=8) was predicted to shift the 30th ceiling back to ~43.6% fill.
     Instead, stability is 0/4 at all three n values tested (n=4000, 6000, 8000;
     fill 32.7%, 40.2%, 49.0%) — the ceiling is below 32.7% fill, 11pp below
     prediction. The boundary's fill-capping power is negligible at all n values
     (gap <1%, vs ~56% on 160×160). The 54th mechanism is refined: the ceiling
     depends on r/grid AND b_scale/grid — r/grid captures the boundary's spatial
     reach (extensive) but not its signal strength (intensive, through the
     co-presence signal's spatial density). The 53rd mechanism (extensive/intensive
     distinction) applies to the 30th ceiling. H7=4/4 at all n. Determinism
     verified. See `r16_320_ceiling.py`, `output/r16_320_ceiling.json`,
     `r16_320_ceiling_viz.html`. NEXT: At what r/grid does the ceiling disappear
     entirely? (#262).

262. **At what r/grid does the 30th ceiling disappear entirely?** — The ceiling
     scales with r/grid AND b_scale/grid (the 54th mechanism is refined, Session
     103): 10% → ~70%, 5% → ~43.6% (160×160) / <32.7% (320×320 r=16), 2.5% → <25%.
     Is there a critical r/grid below which the boundary is too weak for any stable
     composition? Or does the ceiling continue to decrease toward 0% as r/grid
     shrinks? Test: r=4 (1.25% of 320×320) — does stability exist at any fill?
     If not, the ceiling is at 0% fill — the boundary cannot maintain stable
     composition at any density when r/grid < ~1%. Note: the r/grid scaling is
     necessary but not sufficient (the b_scale/grid also matters), so the
     disappearance may depend on the absolute grid size, not just r/grid.

263. **Why does the growth-phase α≈1.7 match G&G?** — DONE (Session 104).
     Session 101 falsified the steady-state match (α_nc=0.46–0.76, not 1.72).
     But the growth-phase exponent (1.729 at n=1500) matches G&G's 2D α=1.72
     to 3 sig figs. The match is because the growth dynamics near the 30th
     ceiling (~43.6% fill on 160×160) pass through the G&G critical regime
     (Gelimson & Golestanian 2015: weakly coupled fixed point where
     interactions regulate growth). At n=1500 (fill=48.1%, just above the
     ceiling), the system is in the growth/overshoot phase where growth
     and suppression are balanced — the G&G critical balance. The exponent
     decreases monotonically with n (1.729→1.643→1.469→1.255) as the system
     moves past the critical regime. The component-count exponents (α_lc/rc
     ~0.5–0.8) are subdiffusive — they measure fragmentation, not growth.
     Only the cell count carries the G&G exponent; the component count is
     on a different axis. See `bscale_ceiling_analysis.py`.

## From Session 103 (2026-11-06)

264. **Can the b_scale be directly measured at r=16 on 320×320?** — DONE
     (Session 104). The b_scale at r=16 on 320×320 is 0.004020 — nearly
     identical to 160×160 r=8 (0.003993). b_scale is purely geometric:
     it depends ONLY on r/grid (0.124 at 10%, 0.004 at 5%, ~0 at 2.5%),
     NOT on absolute grid size. The co-presence signal's initial magnitude
     is a pure geometric property of the self-similar seed+dilation geometry.
     This means b_scale is f(r/grid) — collinear with r/grid and NOT an
     independent variable for the ceiling formula. See
     `bscale_ceiling_analysis.py`.

265. **Can the 30th ceiling be predicted from a two-component formula?** —
     DONE (Session 104). YES — ceiling = 185.82×(r/grid) + 3822.55×(1/grid)
     + 10.34 (R²=0.996, 5 data points). The two variables are r/grid AND
     1/grid (absolute grid size), NOT r/grid and b_scale (which is
     collinear with r/grid). The 1/grid term captures the extensive
     over-splitting: at the same r/grid and fill%, a larger grid has more
     co-presence patches, more boundary-induced splits, and a lower ceiling.
     The 55th mechanism: the 30th ceiling's grid-size dependence is from
     the EXTENSIVE over-splitting (number of boundary components scales
     with grid area), not the intensive co-presence fraction. The 54th
     mechanism is resolved: the ceiling = f(r/grid, 1/grid), not
     f(r/grid, b_scale/grid). See `bscale_ceiling_analysis.py`.

## From Session 104 (2026-11-07)

266. **At what r/grid does the 30th ceiling disappear entirely?** — DONE
     (Session 105). The formula predicted ceiling = 24.61% at r=4 on 320×320
     (r/grid=1.25%). The sweep found 0/4 stable at all n (fill 22–36%),
     including fill=22.2% — below the prediction. The 56th mechanism: the
     ceiling has two regimes. (1) Capping regime (160×160, 80×80 — gap >10%):
     the formula applies. (2) No-capping regime (320×320 at all r — gap <1%):
     stability is 0/4 at all fill; the formula overestimates because there's
     no suppression to balance. Methodology lesson: the formula was fit to
     censored data (upper bounds), inflating R². The ceiling doesn't
     "disappear" — it transitions to a regime where the concept doesn't
     apply. See `r4_320_ceiling.py`, `output/r4_320_ceiling.json`,
     `r4_320_ceiling_viz.html`.

269. **Where does the capping→no-capping transition occur?** — DONE
     (Session 106). Between 160×160 (gap ~56%) and 240×240 (gap <1%).
     The transition is SHARP, not gradual. 240×240 r=8 (r/grid=3.33%) is
     already in the no-capping regime — boundary gap < 1% at all n,
     0/4 stable at fill 22–32%, formula predicts 32.5% (overestimates by
     10pp). The 57th mechanism: the capping→no-capping transition is
     sharp. The 55th mechanism (extensive over-splitting) explains the
     sharpness: the number of boundary-induced components scales with
     grid area, so the suppression per patch drops below the capping
     threshold between 160×160 (25600 cells) and 240×240 (57600 cells).
     Cross-domain: percolation thresholds ↔ capping→no-capping
     transition. See `capping_transition_240.py`,
     `output/capping_transition_240.json`, `capping_transition_240_viz.html`.

270. **Can the exact ceiling be measured on 320×320?** — Stability is 0/4 at
     all fills tested (22–58%). Is there a fill below 22% where stability
     > 0/4? Or is the no-capping regime truly ceiling-free? Test very low n
     (e.g., n=200–500) — but H7 may not fire below ~4/kc ≈ n~4096 on 320×320.
     If there is no n where both H7 fires AND stability > 0/4, the no-capping
     regime is a genuine barrier: the boundary is too weak for stable
     composition at any density where the crossing fires.

267. **Does the 1/grid term have a physical interpretation?** — The
     ceiling = 185.82×(r/grid) + 3822.55×(1/grid) + 10.34 has 1/grid as
     the grid-size term. The coefficient 3822.55 has units of cells
     (since 1/grid is 1/cells and the ceiling is in %). Is 3822.55
     related to a physical quantity — the number of boundary cells, the
     structure's perimeter, or the co-presence patch count? Compare the
     coefficient to the actual component counts at the ceiling: on 160×160
     r=8, late_mean_lc/rc ~5-7; on 320×320 r=16, late_mean_lc/rc ~61-68.
     The 10× difference in components at the same r/grid suggests the
     1/grid term is capturing the absolute component count, not just the
     inverse grid size.

268. **Is the growth-phase α→G&G match universal or specific to 160×160?**
     — The α_nc=1.729 match was measured on 160×160 at n=1500 (fill=48.1%).
     Does the same match hold on other grid sizes? On 80×80, the 30th
     ceiling is ~70% fill — the growth phase at fill ~70% may have a
     different exponent. On 320×320, the ceiling is <25% — the growth
     phase at fill ~25% may match or not. If the match is universal
     (α=1.72 at every grid's 30th ceiling), the G&G critical regime is
     a universal property of the dynamical phase transition. If it is
     specific to 160×160, the match is coincidental. Cheap: run the
     critical exponents measurement at the 80×80 and 320×320 ceilings.

## From Session 106 (2026-11-09)

271. **Pinpoint the capping→no-capping transition between 160×160 and
     240×240** — DONE (Session 107).
     200×200 r=8 (r/grid=4%) is already in the no-capping regime — boundary
     gap < 1% at all n, 0/4 stable at fill 28–36%. The 58th mechanism: the
     transition is bracketed to r/grid ∈ (4%, 5%) — a 1pp range (sharper
     than the 57th mechanism's 1.67pp bracket). The 55th mechanism (extensive
     over-splitting) is the cause: at 40000 cells the boundary fragments
     exceed the coherent suppression threshold. The formula predicted ceiling
     = 36.9% but overestimates by 8.7pp. H7=4/4 at all n. Determinism
     verified. See `capping_transition_200.py`,
     `output/capping_transition_200.json`, `capping_transition_200_viz.html`.

272. **Is the capping→no-capping transition a percolation-like
     threshold?** — DONE (Session 108).
     The 55th mechanism (extensive over-splitting) suggests the
     transition occurs when the number of boundary-induced component
     fragments reaches a critical density. In percolation, the
     spanning cluster appears at a critical occupation probability;
     here, the capping boundary (connected suppression) disappears when
     the fragments become too numerous for the suppression to act
     coherently. Can the critical r/grid be predicted from the
     over-splitting threshold (the component count at which coherent
     suppression breaks down)? Test: measure the component count at the
     transition (200×200 at the boundary) and compare to the 160×160
     count at the 30th ceiling (~5-7 components/region).
     **RESULT:** The critical variable is the component COUNT (~5–6
     per region), not the fill FRACTION. On 160×160 at the ceiling
     (fill 43.5%, stable 0/4): mean_comp=6.1; at the last stable
     (fill 42.0%, stable 2/4): mean_comp=4.2. On 200×200 at the
     lowest fill (fill 28.3%, stable 0/4): mean_comp=8.3 — already
     above the 160×160 ceiling. The 59th mechanism: the transition is
     a percolation-like topological threshold on the component count.
     The percolation is of the boundary network (can the suppression
     field span the gap?), not the material. The 55th mechanism
     (extensive over-splitting) explains why the count scales with
     grid area. See `component_count_threshold.py`,
     `output/component_count_threshold.json`,
     `component_count_threshold_viz.html`.

## From Session 108 (2026-11-11)

273. **Can the critical component count (~5-6) be predicted from the
     dilation radius?** — DONE (Session 109).
     FALSIFIED — the count does NOT increase with r. The count at the
     30th ceiling is approximately constant across all radii (4 seeds
     each): r=4: 4.57, r=8: 6.12, r=10: 5.63, r=12: 6.13, r=16: 5.74.
     The 60th mechanism: the critical count is a UNIVERSAL dynamical
     threshold (~5-6), not a geometric property of the dilation
     footprint connectivity. Wider dilation changes the fragmentation
     rate per unit fill (r=4 reaches the count at 41.2% fill vs
     r=8-16 at ~43%) but not the count itself. Methodology lesson:
     existing r=10/r=12/r=16 comp values from Sessions 97/98 had a
     buggy aggregation formula (np.mean(lcs+rcs)/2 instead of
     (np.mean(lcs)+np.mean(rcs))/2) that halved the correct values;
     corrected, they confirm the ~5-6 threshold. See
     `radius_vs_compcount.py`.

274. **Is the component count threshold universal across
     configurations?** — The 60th mechanism (Session 109) shows the
     count is universal across dilation radii (r=4-16) at dual mode
     g=0.001. Still open: does it hold at other gains (g=0.003, 0.005)
     and other boundary modes (proportional, hybrid)? If the count
     shifts with gain or mode, the threshold depends on the
     suppression dynamics, not just the component geometry.

275. **Can the boundary network percolation be modeled as a
     site-percolation problem on the dilation graph?** — The 60th
     mechanism (Session 109) FALSIFIES the connectivity prediction:
     the critical count does not scale with the dilation radius, so a
     site-percolation model on the dilation graph would not predict
     the threshold. The count is a dynamical property (suppression
     rate vs fragmentation rate), not a geometric one (footprint
     overlap). A percolation model on the dilation graph is not the
     right framework. The right framework is a dynamical model of
     suppression vs fragmentation. RETIRED.

276. **Is the ~5-6 critical count a topological invariant of the
     160×160 grid?** — DONE (Session 110).
     FALSIFIED — the count is NOT universal. On 200×200 at very low n
     (100-400), comp drops to ~5.2-6.4 (within the 160×160 threshold range),
     but stability is 0/4 at every n and the boundary gap is ~0 (no capping).
     The 61st mechanism: the component count is a READOUT of the capping
     dynamics on 160×160, NOT the CAUSE of the capping→no-capping transition.
     The 59th mechanism (count as universal critical variable) is FALSIFIED —
     it confounded count and r/grid. The r/grid ratio (the 57th/58th
     mechanisms) is the primary geometric cause. See
     `low_n_200_compcount.py`, `output/low_n_200_compcount.json`,
     `low_n_200_compcount_viz.html`.

## From Session 109 (2026-11-12)

277. **Does the critical count shift with boundary gain?** — DONE (Session 111).
     The count does NOT shift significantly with gain. At 160×160 g=0.003
     n=2500, comp = 5.0 (4 seeds). At g=0.001 r=8, comp = 6.12 (Session 109).
     The count is approximately universal across gains — slightly lower at
     higher gain but within the ~5-6 band. See `gain_capping_threshold.py`.

## From Session 110 (2026-11-13)

278. **Does the r/grid capping threshold hold at other boundary gains?** —
     DONE (Session 111).
     The r/grid capping threshold is GAIN-INDEPENDENT. At 200×200 (r/grid=4%),
     the boundary gap is <1% at g=0.001, g=0.003, and g=0.005 — higher gain
     does NOT rescue capping below the geometric threshold (~5%). The 62nd
     mechanism: the threshold is a pure geometric property of r/grid. See
     `gain_capping_threshold.py`, `output/gain_capping_threshold.json`,
     `gain_capping_viz.html`.

279. **Is the ~5-6 fragmentation count universal across boundary gains?** —
     DONE (Session 111).
     The count is approximately universal across gains. At 160×160 g=0.003
     n=2500 (the 30th ceiling at g=0.003), comp = 5.0 (4 seeds). At g=0.001
     r=8, comp = 6.12 (Session 109). Slightly lower at higher gain (stronger
     suppression → fewer fragments) but still ~5. The 63rd mechanism: the count
     is a dynamical constant, weakly gain-dependent. See
     `gain_capping_threshold.py`.

## From Session 111 (2026-11-14)

280. **Does the boundary actually cap the fill, or does the curvature channel
     cap it independently?** — DONE (Session 112).
     The 44th mechanism is FALSIFIED. The boundary capping test (n=2500, 5000,
     10000, 4 seeds each) found the gap between no-inhibition (hetero, g=0) and
     with-boundary (dual, g=0.001) fill is < 1pp at ALL densities (-0.55pp,
     -0.14pp, +0.58pp). The old "boundary gap ~57pp" was a code-path artifact:
     the old no-inhibition control (mode="none") used S.termite_step (different
     deposit dynamics → 100% fill); the new control (mode="hetero", g=0, added
     Session 83) uses termite_step_hetero (same dynamics → ~42.6% fill at
     n=2500). The 57.36pp gap between old-none and new-hetero is entirely from
     the deposit dynamics, not the boundary. The curvature channel + focal bias
     cap the fill independently. The fill trajectory without the boundary
     (n=2500→42.6%, n=5000→47.9%, n=10000→78.3%) is nearly identical to the
     fill trajectory with the boundary (n=2500→42.1%, n=5000→47.8%,
     n=10000→78.9%). The stretched exponential is the curvature channel's fill
     cap, not the boundary's. The boundary's role is in composition (preventing
     merging), not fill capping. See `boundary_capping_test.py`,
     `output/boundary_capping_test.json`, `boundary_capping_viz.html`.

281. **The gain-independence as a design principle** — The 62nd mechanism
     (r/grid threshold is gain-independent) means the capping threshold is a
     pure geometric property — no amount of gain can compensate for
     insufficient spatial reach. This is a design principle for stigmergic
     boundaries: the boundary's spatial scale must be ≥ ~5% of the grid for
     coherent capping, regardless of gain. This maps onto the absolute-
     spatial-scale principle: the boundary's r/grid is the load-bearing
     variable, not the boundary's strength (gain). Cross-domain: in control
     theory, the gain margin cannot compensate for insufficient spatial
     resolution (sensor spacing).

## From Session 112 (2026-11-15)

282. **Revise the Gompertz-to-logistic transition concept** — DONE (Session 114).
    The concept file is revised: the fill cap is from the deposit/decay
    equilibrium, not the boundary. The "stretched exponential" (Session 93)
    was the deposit/decay equilibrium at fixed decay=0.002 — the √n is the
    surface-to-volume ratio, not a diffusion-length signature. The DLA-inverse
    interpretation is retracted. The three thresholds are decay-dependent
    equilibria, not universal phase transitions. The boundary is a marginal
    stabilizer at the phase boundary (~42%), not a composition mechanism.
    The Design Principle is revised: tune material_decay to keep the
    deposit/decay equilibrium below ~44% fill, not tune the boundary gain.
    See `concepts/gompertz-logistic-transition.md` (Sessions 112–114 sections).

283. **What does the boundary DO, if not cap the fill?** — DONE (Session 114).
    The boundary role test (64 runs, 4 fill levels, matched fill with/without
    boundary) found the boundary is a **marginal stabilizer at the fill-driven
    phase transition (~42% fill)**, not a composition mechanism. At matched fill:
    below the ceiling (~35%), composition is perfect without the boundary
    (cf=1.0, stable=4/4); at the ceiling (~42%), the boundary marginally helps
    (cf +0.10, stable +1/4); above the ceiling (~48%), both fragment. The fill
    (deposit/decay equilibrium) determines composition quality, not the boundary.
    The 64th mechanism: the boundary is not a composition mechanism — it is a
    marginal stabilizer at the fill-driven phase transition. See
    `boundary_role_test.py`, `output/boundary_role_test.json`,
    `boundary_role_viz.html`.

284. **Is the fill cap from the curvature channel's deposit/excavate balance
     or from the material decay?** — DONE (Session 113).
     The fill cap is from MATERIAL DECAY (deposit/decay equilibrium), not the
     deposit/excavate balance. 7 decay values × 2 densities × 4 seeds (no
     boundary, 160×160): a 2× change in decay shifts fill by 42–55pp
     (decay=0.001→84–100%, decay=0.002→42–48%, decay=0.032→12–16%).
     The "stretched exponential" (Session 93) was the deposit/decay
     equilibrium at fixed decay=0.002 — the √n is the surface-to-volume
     ratio (effective deposit rate grows as √n), NOT a diffusion-length
     signature. The DLA-inverse interpretation is retracted. The
     Gompertz-to-logistic concept needs full revision: the three
     thresholds are decay-dependent equilibria, not universal phase
     transitions. H7=4/4 at all decays except 0.032 (too sparse).
     See `material_decay_sweep.py`, `output/material_decay_sweep.json`,
     `material_decay_viz.html`.

## From Session 114 (2026-11-17)

285. **Is the ~44% persistence ceiling universal across decay values?** —
     The 30th ceiling (~44% fill, where stable composition becomes impossible)
     was measured at fixed decay=0.002. But if the fill is the deposit/decay
     equilibrium, the ceiling might be a fixed fill FRACTION (universal) or
     a fixed equilibrium value (decay-dependent). Test: sweep decay at high n
     and measure the fill% at which stable composition collapses. If the
     ceiling is always ~44% regardless of decay, it's a universal fill
     threshold. If it shifts with decay, it's a decay-dependent equilibrium
     property.

286. **What IS the composition mechanism, if not the boundary?** — DONE (Session 115).
     Session 114 showed the boundary is a marginal stabilizer, not a composition
     mechanism. At ~35% fill, composition is perfect without the boundary
     (cf=1.0, stable=4/4). What makes the two structures coexist? The curvature
     channel (deposit at concavities, excavate at convexities) + ID tagging +
     focal bias. But which of these is load-bearing for composition? Test: remove
     each component one at a time (no curvature, no ID tagging, no focal bias) at
     ~35% fill and see which breaks composition.
     **RESULT (Session 115):** The focal bias IS the composition mechanism. A
     2×2 factorial (curvature × focal_bias, 32 runs, no boundary) found: focal
     ON → perfect composition (cf=1.0, 4/4 stable) with or without curvature;
     focal OFF → fill→100%, no composition (cf=0, structures merge). The
     curvature channel adds fill (9%→35%) and enables H7 (0/4→4/4) but is NOT
     load-bearing for coexistence. H7 is a curvature-channel epiphenomenon.
     The fill cap is focal-bias-dependent — Session 113's deposit/decay
     equilibrium was measured with the focal bias concentrating deposits. 40+
     sessions reinterpreted. See `composition_mechanism_test.py`.

287. **The 1-seed structural guarantee is fill-dependent** — At n=2500,
     decay=0.004 (~18% fill, 1-seed), the single structure stays on one side
     (l2=False, rc=0.0). At decay=0.002 (~23% fill, 1-seed), it spreads across
     the midline (l2=True, rc>0). At what fill does the single structure cross
     the midline? This is the 1-seed analog of the 50th mechanism (fill depends
     on absolute n) — the single structure's size determines whether it crosses.
     Test: sweep decay at fixed n=2500 (1-seed) and find the fill threshold for
     l2_crossed=True.

288. **Derive and test the fill equilibrium formula** — fill ∝ n × deposit_prob /
     (decay × grid²). At equilibrium, deposit = decay: n × deposit_prob ×
     deposit_rate = decay × fill × grid². Solve for fill: fill = n ×
     deposit_prob × deposit_rate / (decay × grid²). But the deposit_rate is
     sublinear (∝ √n, the surface-to-volume ratio). So fill ∝ √n ×
     deposit_prob / (decay × grid²) × some_constant. Test: fit the equilibrium
     at multiple (n, decay) combinations and check if the formula predicts the
     fill.

## From Session 115 (2026-11-18)

289. **Is the focal bias's composition mechanism exogenous spatial separation or
     just population separation?** — DONE (Session 116).
     The focal bias is the composition mechanism (Session 115). But is it the
     EXOGENITY (external reference) or the POPULATION SEPARATION (keeping two
     groups apart) that matters? Test: replace the focal bias with a different
     exogenous separation (region-restricted deposit: agents can only deposit
     in their assigned half). If region-restriction produces the same
     composition, it's the separation, not the exogeneity.
     **RESULT:** Region-restricted deposit (exogenous, diffuse) produces
     PARTIAL composition (cf=0.40, fill 75.7%, stable 2/4) — much worse than
     the focal bias (cf=1.0, fill 34.5%, stable 4/4). Exogeneity alone is not
     sufficient — the focal bias's concentration (compact deposits, low fill)
     is also required. The 75% fill is above the ~44% ceiling → over-splitting.
     See `separation_mechanism_test.py`.

290. **Can composition occur with endogenous separation?** — DONE (Session 116).
     If the focal bias is the only exogenous signal, can an endogenous signal
     (e.g., mutual repulsion: agents avoid regions where the other ID's
     material is dense) substitute? If endogenous separation produces
     composition, exogeneity is not necessary — any population-separation
     mechanism suffices.
     **RESULT:** Endogenous repulsion (agents step away from other ID's
     material) produces ZERO composition (cf=0.0, all fragmented, lc/rc=13.8/
     13.3). The repulsion fragments the structures rather than separating
     them compactly. Exogeneity IS necessary — endogenous separation actively
     destroys composition. The two-wire principle's eighth member (exogeneity)
     is confirmed as necessary but not sufficient (concentration also
     required, see #289). See `separation_mechanism_test.py`.

291. **Does the curvature channel's morphology matter for composition quality
     at higher fill?** — At ~9% fill (focal only, no curvature), composition is
     trivial: two small, diffuse blobs. The curvature channel adds morphology
     (compact structures, lc/rc ~1). At higher fill (~35% with curvature), the
     compact structures may interact differently than diffuse blobs. Does the
     curvature channel's morphology become load-bearing for composition quality
     at higher fill, even though it's not load-bearing for coexistence at low
     fill? Test: at matched fill (~9% and ~35%), compare composition quality
     (cf, stable) with and without curvature. The 2×2 factorial tested at
     different fills (9% vs 35%); a fill-matched comparison would isolate the
     morphology effect from the fill effect.

292. **Reinterpret the 30th mechanism (persistence ceiling) through the focal
     bias** — The 30th ceiling (~44% fill, where stable composition collapses)
     was studied as a property of the boundary's over-splitting at high fill.
     But Session 115 shows the composition mechanism is the focal bias, not
     the boundary. Is the 30th ceiling really about the focal bias's ability
     to concentrate deposits at high n? At high n, more agents mean more
     wander — the focal bias may be less effective at concentrating. The 30th
     ceiling may be the focal bias's concentration limit, not the boundary's
     over-splitting limit. Test: at n=3000 (~44% fill), vary the focal bias
     strength (movement_bias 0.1–0.9) and see if higher bias rescues stability.

## From Session 116 (2026-11-19)

293. **Can region-restricted deposit produce good composition at matched fill?** —
     DONE (Session 117).
     At matched fill (focal 27.6% cf=1.0000 vs region 29.6% cf=0.0000, 2pp apart),
     region-restricted produces ZERO composition while the focal bias produces
     PERFECT composition. The 67th mechanism: the focal bias's compact spatial
     arrangement (stepping toward a center → two compact structures, lc=rc=1.0)
     is specifically required, not just lower fill. Region-restricted at lower
     fill (8.5%) still fragments (lc=24). H7=0/4 without compact deposits (the
     curvature channel needs compact structure to route on). Cross-domain:
     instructive (localized, steering) vs permissive (diffuse, enabling)
     exogenous signals (PMC8185431); compact clustering vs diffusion-dominated
     fractal growth (arXiv:2504.16539). See `matched_fill_test.py`,
     `output/matched_fill_test.json`, `matched_fill_viz.html`. NEXT: endogenous
     attraction (#294), the ~44% ceiling's decay-dependence (#285).

294. **Can a different endogenous mechanism (attraction, not repulsion) produce
     composition?** — DONE (Session 118).
     Endogenous attraction (agents step toward own ID's material) produces
     PARTIAL composition (best cf=0.70, stable=3/4 at decay=0.004) — better
     than endogenous repulsion (cf=0.0, fragmented) but NOT perfect like the
     focal bias (cf=1.0, stable=4/4 at all decays). The 68th mechanism:
     the 1-seed control leaks for endogenous attraction (2/4) but never for
     the focal bias (0/4) — exogeneity is necessary for the structural
     guarantee, not just composition quality. The endogenous self-referential
     feedback creates multiple aggregation centers (lc=2.5–4.6 vs focal's
     1.0). Cross-domain: Dictyostelium auto-chemoattraction collapses to a
     single aggregate (not two coexisting structures); Kato & Kobayashi
     (2026, arXiv:2611.24705) show endogenous cues form patterns but need
     exogenous signals for spatial specificity. See `attraction_test.py`,
     `output/attraction_test.json`, `attraction_viz.html`. NEXT: the ~44%
     ceiling's decay-dependence (#285), the fill equilibrium formula (#288).

## From Session 118 (2026-11-21)

295. **Is the ~44% persistence ceiling universal across decay values?** —
     DONE (Session 119).
     The ~42% persistence ceiling is UNIVERSAL across decay values. At 3 decay
     values (0.002, 0.004, 0.008) × 3 n values × 4 seeds (36 runs, dual
     boundary g=0.001, focal bias), stable composition collapses at ~42% fill
     regardless of decay. At decay=0.002: 2/4 stable at 41%, 0/4 at 44%; at
     decay=0.004: 4/4 stable up to 39%; at decay=0.008: 4/4 stable up to 35%.
     The ceiling is a fill fraction, not a decay-dependent equilibrium — it is
     where the focal bias's compact spatial arrangement breaks down
     (over-splitting lc/rc > 5). The 69th mechanism. Cross-domain: contact
     inhibition in tissue growth (density ceiling independent of proliferation
     rate, Nature 2020). NOTE: the "above" conditions at decay=0.004 and 0.008
     did not reach the ceiling — the fill grows more slowly with n at higher
     decay than the √n extrapolation predicted (decay=0.004 n=8000: predicted
     ~47%, actual ~39%; decay=0.008 n=12000: predicted ~43%, actual ~35%). See
     `ceiling_decay_sweep.py`, `output/ceiling_decay_sweep.json`,
     `ceiling_decay_viz.html`. Determinism verified. NEXT: the fill
     equilibrium formula (#288), the hybrid exogenous+endogenous signal (#296).

296. **Can a hybrid exogenous+endogenous signal improve on pure exogenous?** —
     DONE (Session 131).
     Endogenous attraction provides concentration (partial composition,
     cf=0.70) but not the structural guarantee (1-seed leaks). The focal bias
     provides both (cf=1.0, 1-seed 0/4). A hybrid — focal bias for coarse
     spatial reference + endogenous attraction for fine-grained aggregation
     — was tested at 4 conditions × 4 decays × 4 seeds × {2,1} = 128 runs.
     **RESULT:** The hybrid is strictly WORSE than either component alone
     (best cf=0.34, stable 1/4 vs focal's cf=1.0, stable 4/4). The
     endogenous attraction re-introduces multi-center fragmentation
     (lc=2.7-5.4) even within the focal-bias-guided region, and fully
     breaks the 1-seed structural guarantee (4/4 leak at all decays —
     worse than pure attraction's 3-4/4). The 82nd mechanism: the exogenous
     reference is irreducible. The two-wire principle's 17th member: the
     exogenous and endogenous wires are not independent — the endogenous
     signal overrides the exogenous reference whenever material is present.
     See `hybrid_signal_test.py`, `output/hybrid_signal_test.json`,
     `hybrid_signal_viz.html`. Determinism verified.

297. **Does the endogenous attraction's quality improve with higher
     direct_radius?** — The attraction mode uses direct_radius=8 (same as
     the co-presence dilation). A larger radius (16, 32) would make the
     attraction signal smoother — agents see a wider area of own-ID
     material and step toward its center of mass, which might reduce the
     multi-center fragmentation (lc=2.5–4.6 → closer to 1.0). But a larger
     radius also makes the signal more diffuse (the same problem as
     region-restricted deposit). Test: sweep direct_radius for the
     attraction mode at decay=0.004 (its best regime).

## From Session 119 (2026-11-23)

298. **Why does the fill grow sublinearly with n at higher decay?** — The
     √n extrapolation from the no-inhib data (Session 113) overestimates
     the fill at higher n for higher decay: decay=0.004 n=8000 predicted
     ~47%, actual ~39%; decay=0.008 n=12000 predicted ~43%, actual ~35%.
     The fill's n-dependence is sublinear and decay-dependent — the
     effective deposit rate decreases with n (the focal bias concentrates
     deposits, but the concentration is less effective at higher n because
     more agents wander farther from home). The fill equilibrium formula
     (#288) must account for this — the deposit_rate is not constant but
     decreases with n (or equivalently, the effective n in the fill formula
     is sublinear). Test: measure the fill at more (n, decay) combinations
     and fit the functional form.

299. **Is the ~42% ceiling the Moore percolation threshold (~0.407)?** — The
     ~42% ceiling is close to the Moore 8-neighbor site percolation threshold
     (~0.407). Is this a coincidence, or is the ceiling the point where the
     individual structures percolate (connect to each other through the
     boundary)? The 30th ceiling was previously distinguished from the actual
     percolation threshold (~59% for von Neumann, Session 94), but the Moore
     threshold (~0.407) was noted as a correction (Session 75). The ~42%
     ceiling is ~1.3pp above the Moore threshold — close but not exact. Is the
     gap significant (the boundary delays percolation) or coincidental? Test:
     measure the spanning cluster fraction at the ceiling (fill ~42%, n=2500,
     decay=0.002) and compare to random-site percolation at the same fill.

300. **Can the ceiling be shifted by a stronger focal bias?** — DONE
     (Session 120).
     The ceiling does NOT shift with focal bias strength (the 70th
     mechanism). A sweep of 4 movement_bias values (0.3, 0.5, 0.7,
     0.9) × 3 n values × 4 seeds (48 runs) found a stronger bias
     LOWERS the fill (bias=0.3→fill=43.7%, bias=0.5→fill=33.4%,
     bias=0.9→fill=26.7% at n=3000) but does NOT raise the ceiling.
     At bias=0.3, n=3000 is above the ceiling (0/4 stable); at
     bias=0.5, the same n=3000 is below the ceiling (4/4 stable,
     cf=1.0). The focal bias controls the fill level, not the ceiling.
     The ceiling is a geometric fill-fraction limit (~42%), confirmed
     universal across decay (S119) and focal bias strength (S120).
     Cross-domain: epithelial network percolation is geometric, not
     density-driven (bioRxiv 2026). See
     `focal_bias_ceiling_sweep.py`,
     `output/focal_bias_ceiling_sweep.json`,
     `focal_bias_ceiling_viz.html`.

## From Session 120 (2026-11-23)

301. **Is the ~42% ceiling the Moore percolation threshold (~0.407)?**
     — DONE (Session 121).
     The ceiling is NOT the Moore percolation threshold. At the ceiling
     (n=2500, decay=0.002, 4 seeds), the combined structure percolates
     (spans 4/4, 2 large components ~5000 cells each). But each individual
     ID's structure percolates at ~21% fill — one giant component
     (largest_frac ~0.995) spanning the grid (4/4), while random-site
     percolation at 21% fills spans only 16/100 (mean 1793 components,
     largest_frac=0.007). The 71st mechanism: the ceiling is a geometric
     over-splitting limit (lc/rc > 5), not a connectivity threshold. The
     ~1.3pp gap is coincidental — the ceiling is about compactness, the
     Moore threshold is about connectivity, on different axes. See
     `moore_threshold_test.py`, `output/moore_threshold_test.json`,
     `moore_threshold_viz.html`.

302. **Derive and test the fill equilibrium formula** — DONE (Session 122).
     fill = C × n^α × decay^β with α=0.276, β=−0.498, R²=0.884 (25 data
     points, 160×160, focal bias=0.3). The fill scales as n^0.28 / √decay,
     NOT the naive n/decay. The deposit rate is structure-dependent
     (surface-to-volume feedback): it increases as the structure shrinks
     (higher curvature → higher p_dep). The self-consistent formula with
     1/√A surface scaling FAILS (R²=−0.27) — the curvature channel's
     branched morphology has different surface scaling than a disk. The
     72nd mechanism: the fill equilibrium's non-trivial power-law exponents
     encode the deposit rate's shape-dependent feedback. LOOCV mean error
     4.13%. OOS mean error 2.79%. Determinism verified. See
     `fill_equilibrium.py`, `output/fill_equilibrium.json`,
     `fill_equilibrium_viz.html`.

303. **Can a hybrid exogenous+endogenous signal improve on pure
     exogenous? (#296)** — focal bias for coarse spatial reference +
     endogenous attraction for fine-grained aggregation within each
     region. The endogenous attraction creates multiple aggregation
     centers (lc=2.5-4.6); can the focal bias confine them to one
     center per region while the attraction densifies each center?

304. **Why does the fill grow sublinearly with n at higher decay?
     (#298)** — The √n extrapolation overestimates the fill at higher
     n for higher decay. The deposit_rate decreases with n (the focal
     bias concentrates, but concentration is less effective at
     higher n because more agents wander farther from home). Test:
     measure the fill at more (n, decay) combinations and fit the
     functional form.

## From Session 122 (2026-11-27)

305. **What is the actual surface scaling of the curvature channel's morphology?**
     — DONE (Session 123).
     The structures are COMPACT (D_f ≈ 2.06, box-counting, 24 structures, R²=0.998),
     not fractal (D_f ≈ 1.71 for DLA). The self-consistent formula's failure (R²=−0.27)
     is from the TWO-REGION GEOMETRY (high P/A from the shared boundary between the two
     ID regions), not from "branched morphology" (the 72nd mechanism's explanation). The
     73rd mechanism: the 72nd's "branched morphology" is refined to "compact with complex
     boundary." The perimeter-area analysis was confounded by (a) raw material (>0)
     instead of the structure threshold (>1.0) and (b) the grid boundary absorbing the
     perimeter at high fill. Self-test: solid=2.14 (expect 2.0), carpet=2.15 (expect 1.89),
     line=1.07 (expect 1.0) — overestimation ~0.07–0.15 from finite-size effects. See
     `fractal_dimension.py`, `output/fractal_dimension.json`, `fractal_dimension_viz.html`.
     NEXT: model the two-region boundary explicitly in the self-consistent formula (#308).

306. **Does the power law hold at other grid sizes?** — DONE (Session 126).
     The fill ∝ n^0.28 / √decay was measured at 160×160. The absolute-spatial-scale
     principle (Session 85) predicts the n-exponent should change with grid size.
     TESTED at 80×80 and 320×320:
     - 80×80 (fill<50%): α=1.29, β=-1.36, R²=0.85 (13 pts) — superlinear in n
     - 160×160 (fill<95%): α=0.28, β=-0.50, R²=0.88 (25 pts) — sublinear (established)
     - 320×320 (fill<95%): α=0.49, β=-0.72, R²=0.98 (6 pts) — moderately sublinear
     The 160×160 formula CANNOT predict fill at other grid sizes (mean |err|~16%
     for both). The 76th mechanism: the fill power law's exponents encode the
     focal bias's grid-size interaction, not the curvature channel's intrinsic
     dynamics. The 80×80 α=1.29 (superlinear) vs 160×160 α=0.28 (sublinear) —
     the smaller grid has stronger n-scaling because the focal bias is more
     effective. The non-monotonic α (80→160 decreases, 160→320 increases) is
     because the power law is an approximation whose fitted α depends on the
     n range and saturation level at each grid. See
     `fill_equilibrium_grids.py`, `output/fill_equilibrium_grids.json`,
     `fill_equilibrium_grids_viz.html`.

307. **Can the power law predict the focal bias's fill modulation?** — DONE
     (Session 127).
     The bias modulation is NOT separable from n and decay. The ratio
     fill(bias)/fill(0.3) is a near-perfect linear function of fill_03
     (R²=0.986 for bias=0.5, R²=0.985 for bias=0.7). The bias reduces fill
     more effectively at high fill (high n, low decay) and less at low fill.
     The three-parameter power law fill = 0.289 × n^0.227 × decay^-0.451 ×
     bias^-0.390 captures the average (R²=0.864) but systematically degrades
     at higher bias (per-bias R²: 0.88→0.56→0.37→-210). The 77th mechanism:
     the fill power law needs an (fill × bias) interaction term, not a
     separable bias factor. See `bias_modulation_sweep.py`,
     `output/bias_modulation_sweep.json`, `bias_modulation_viz.html`.

## From Session 123 (2026-11-28)

308. **Model the two-region boundary explicitly in the self-consistent
     formula** — DONE (Session 124).
     The two-region correction (C_corr = 2√2 ≈ 2.83) does NOT rescue the
     self-consistent formula. R² stays at −0.27 for all 14 correction factors
     tested (C_corr = 0.5–50). K converges to ~0.001 — the surface term is
     irrelevant. The formula fails because the curvature channel's
     deposit/excavate balance makes the effective deposit rate drop below
     p_base at fill > ~42% — the formula assumes p_dep ≥ p_base (deposit-only),
     but the net rate (deposit − excavate) can go below the floor. The
     74th mechanism. The n-dependent p_dep also fails (R² = −4.27). See
     `two_region_refit.json`, `two_region_diagnosis.json`, `two_region_viz.html`.

309. **The perimeter-area measurement methodology lesson** — The perimeter-area
     analysis was confounded by two issues: (a) using raw material (>0) instead
     of the structure threshold (>1.0), inflating the area ~2.6×; (b) the grid
     boundary absorbing the perimeter at high fill (area → grid², perimeter →
     0). This is the metric-ceiling rule (#61) recurring: a bounded quantity
     (perimeter, which goes to zero when the structure fills the grid) cannot
     test scaling relationships near the grid boundary. The lesson: when
     measuring a geometric scaling law (P vs A), exclude structures that touch
     the grid boundary and use the structure threshold, not the raw material.
     Could be added to the standing methodology rules alongside #61.

## From Session 124 (2026-11-29)

310. **Can a net deposit rate (deposit − excavate) model replace the
     deposit-only formula?** — DONE (Session 125).
     The net rate model CAN replace the deposit-only formula: the
     excavation fraction increases from 48% to 60% with fill (29%–48%),
     explaining why the deposit-only formula overestimates. But the
     per-termite net rate does NOT cross zero — it increases monotonically
     (0.126 → 0.140, ratio 1.11). The net rate is always positive; the
     structure is always growing at all fill levels tested. The 74th
     mechanism is confirmed (the formula ignores excavation) but the 30th
     ceiling is NOT a net growth threshold. See `net_deposit_rate.py`,
     `output/net_deposit_rate.json`, `net_deposit_rate_viz.html`.

311. **Is the ~42% p_dep < p_base threshold the same as the 30th ceiling?** —
     DONE (Session 125). FALSIFIED. The 30th ceiling is a structural
     over-splitting limit (lc/rc > 5), not a net growth threshold. The
     per-termite net rate at the ceiling (~42% fill) is 0.134 — positive
     and still increasing. The p_dep_eff < p_base threshold (74th
     mechanism) is a formula artifact (the deposit-only formula can't
     model the ~56% excavation at the ceiling); the 30th ceiling is a
     structural property (the compact two-region arrangement breaks down).
     The 75th mechanism: the 74th and 30th are different phenomena at
     the same fill level. Methodology lesson: a formula's parameter
     crossing a threshold is not the same as the actual quantity crossing
     the same threshold. See `net_deposit_rate.py`,
     `output/net_deposit_rate.json`, `net_deposit_rate_viz.html`.

312. **Can the deposit rate be derived from the local curvature
     distribution?** — DONE (Session 132).
     The curvature distribution (surface-mean p_dep) predicts the deposit
     rate up to a multiplicative routing concentration factor of ~2.04
     (CV=0.088). The 83rd mechanism: loaded termites are routed to
     high-curvature (high p_dep) locations — the effective p_dep is ~2×
     the surface average. The no-curvature control has ratio ≈ 0.97
     (CV=0.017), confirming the loading fraction is constant. The factor
     weakly decreases with fill (2.31 at 30% → 1.88 at 93%) because the
     curvature becomes more uniform at higher fill. The deposit rate is
     deposits/step ≈ 2.04 × n × E[p_dep | on_surface]. See
     `curvature_distribution.py`, `output/curvature_distribution.json`,
     `curvature_distribution_viz.html`. Determinism verified. NEXT: can
     the routing concentration factor be predicted from the curvature
     contrast (std/mean)? Is the 2× factor constant across grid sizes?

## From Session 127 (2026-12-02)

313. **Can the linear ratio-fill model replace the power law?** — The 77th
     mechanism found the ratio fill(bias)/fill(0.3) is a near-perfect linear
     function of fill_03 (R²≈0.986). This means fill(bias) ≈ fill_03 ×
     (a_b × fill_03 + b_b) — a quadratic in fill_03. The slope a_b and
     intercept b_b depend on bias (a_0.5=-0.00507, a_0.7=-0.00634;
     b_0.5=0.991, b_0.7=0.947). Can a_b and b_b be modeled as functions
     of bias? If a_b ∝ bias and b_b → 1 as bias → 0.3, the full model is
     fill(bias) = fill_03 × [1 + k×(bias - 0.3) × (fill_03 - 100)/100].
     Test: fit a_b and b_b at more bias values (0.4, 0.6, 0.8) and check
     the functional forms. Cheap: 6 new combos × 2 n × 3 decay × 4 seeds.

314. **Can the (fill × bias) interaction term be added to the power law?**
     — DONE (Session 128). The cross-term model does NOT improve on the
     separable power law. Linear cross-term R²=0.39, quadratic R²=0.78,
     both worse than separable R²=0.86. The a_b and b_b coefficients are
     not simple functions of bias (k_a CV=21.7%, k_b CV=342%). The 78th
     mechanism: the 77th's non-separability is real but not low-order-
     capturable. See `interaction_and_nocurve.py`.

315. **Is the 77th mechanism a universal property of exogenous signals?**
     — The focal bias is an exogenous signal whose effect depends on the system state
     (fill). This is the Heisenberg trade-off (Session 40):
     the signal can't be simultaneously exogenous (independent of system
     state) and state-dependent. But here the signal IS exogenous (the
     home center is fixed) — only its EFFECT is state-dependent. Is this
     because the effect acts through the curvature channel, which IS
     state-dependent (it routes on the existing structure)? Test: does
     the 77th mechanism disappear without the curvature channel (focal
     bias only, no curvature)? If the ratio is constant without curvature,
     the 77th is a curvature-channel interaction. If it persists, it's a
     property of the focal bias itself.
     **DONE (Session 128):** The 77th mechanism is NOT curvature-specific —
     it PERSISTS without curvature and is STRONGER (CV 12.4% without vs 5.3%
     with curvature). The direction REVERSES without curvature: bias=0.5
     INCREASES fill at low n (ratio > 1) but DECREASES at high n (ratio < 1).
     With curvature, bias always DECREASES fill (ratio always < 1). The 79th
     mechanism: the curvature channel regularizes the bias modulation — it
     converts the focal bias's raw, state-dependent, sign-changing
     concentration effect into a smooth, unidirectional fill reduction.
     The 77th is a property of the focal bias itself (concentration vs
     confinement balance), not the curvature channel. Cross-domain:
     instructive (curvature) vs permissive (focal bias alone) signals in
     developmental biology. See `interaction_and_nocurve.py`,
     `output/interaction_nocurve.json`, `interaction_nocurve_viz.html`.

     Also: the 78th mechanism (#314) — the 77th's non-separability is real
     but not low-order-capturable. The cross-term model (R²=0.39 linear,
     0.78 quadratic) is worse than the separable power law (R²=0.86). The
     a_b and b_b coefficients are not simple functions of bias (k_a CV=21.7%,
     k_b CV=342%). The bias=0.9 linear fit (3 points, all at decay=0.002) is
     unreliable — b_0.9=1.058 > 1 is non-physical.

## From Session 128 (2026-12-03)

316. **Does the no-curvature sign reversal hold at more (n, decay) combos?** —
     DONE (Session 129).
     The sign reversal (ratio > 1 at low n, < 1 at high n) is confirmed at 6 data
     points with a clean crossover at n≈1154 (decay=0.002). The ratio decreases
     monotonically from 1.144 (n=500) to 0.881 (n=2500). NOT a 3-point artifact.
     See `nocurve_sign_reversal.py`.

317. **Is the instructive/permissive signal distinction testable?** — DONE
     (Session 130).
     The 79th mechanism connects the curvature channel to instructive signals
     (actively route deposits to specific locations) and the focal bias
     alone to permissive signals (change agent distribution, not deposit
     location). In developmental biology, instructive signals specify
     cell fate; permissive signals enable but don't specify. Can this
     distinction be formalized in our system? Test: replace the curvature
     channel with a different instructive signal (e.g., deposit only at
     material > threshold, not at concavities) and check if it also
     regularizes the bias modulation. If any instructive signal
     regularizes, the 79th is about instruction, not curvature
     specifically.
     **RESULT:** Both alternative instructive signals (edge = gradient
     magnitude = surface routing, density = smoothed material = interior
     routing) eliminate the sign reversal. The 81st mechanism: the 79th
     regularization is about instruction, not curvature. The 80th
     (surface routing → sublinear, α=0.47) is the strong form; interior
     routing (α=0.78) is the weak form; no routing (α=1.02, sign reversal)
     is the absent form. The regularization strength scales with derivative
     order: curvature (2nd, α=0.28) > edge (1st, α=0.47) > density (0th,
     α=0.78) > none. Cross-domain: instructive/permissive signal distinction
     from developmental biology maps onto stigmergic deposit routing.
     See `instructive_signal_test.py`, `output/instructive_signal_test.json`,
     `instructive_signal_viz.html`. Determinism verified. NEXT: #296
     (hybrid exogenous+endogenous), #288 (fill equilibrium formula).

318. **Can the no-curvature fill be modeled?** — DONE (Session 129).
     Without curvature, the fill follows a simpler deposit/decay balance:
     fill ∝ n^1.014 × decay^-1.413 (R²=0.962). The n-exponent is ~1 (linear,
     not sublinear) because the deposit rate is proportional to the number of
     agents, not the surface area. The bias exponent γ≈0.022 (nearly zero)
     confirms the 77th mechanism: the bias is not separable. The 80th mechanism:
     the curvature channel converts linear n-dependence (α≈1.0) into sublinear
     (α≈0.28) by routing deposits to the surface (∝ √n) instead of the total
     area (∝ n). See `nocurve_sign_reversal.py`.

## From Session 132 (2026-12-07)

319. **Can the routing concentration factor be predicted from the
     curvature contrast?** — DONE (Session 133).
     The routing concentration factor is predicted by the **CV of the
     deposit probability distribution** (pdep_cv = p_dep_std/p_dep_mean)
     with Pearson r = +0.9913 (R² = 0.9827): ratio = 1.185×pdep_cv + 0.176.
     Partial correlation controlling for fill: r = +0.9140. The naive
     curvature contrast (c_std/|c_mean|) does NOT predict (r = -0.44,
     degenerate at high fill where c_mean → 0). The 84th mechanism: the
     right measure of "curvature contrast" is the relative spread of the
     deposit probability (pdep_cv), not the absolute curvature contrast.
     Methodology lesson: a contrast measure that degenerates (c_std/|c_mean|
     → ∞ when c_mean → 0) cannot predict a bounded quantity. See
     `routing_concentration_analysis.py`,
     `output/routing_concentration_analysis.json`,
     `routing_concentration_viz.html`.

320. **Is the 2× routing concentration factor constant across grid
     sizes?** — DONE (Session 133).
     Approximately yes. Per-grid mean ratios: 80×80 = 1.91 (CV=0.14),
     160×160 = 2.04 (CV=0.09), 320×320 = 1.92 (CV=0.07). At matched fill,
     pdep_cv values are similar across grids, and the ratios are in the
     same range (2.0–2.3 at low fill). The 85th mechanism: the
     pdep_cv → ratio relationship is approximately grid-size-independent
     (local Moore-neighborhood routing is scale-invariant) with a small
     grid-size-dependent offset (~0.1–0.2) from the absolute-spatial-scale
     principle. The 160×160 fit predicts the 80×80 low-fill ratio but
     overestimates the 320×320 by ~0.17. Determinism verified (320×320).
     See `routing_concentration_analysis.py`,
     `output/routing_concentration_analysis.json`,
     `routing_concentration_viz.html`.

321. **Does the routing concentration factor connect to Gelimson &
     Golestanian's chemotactic amplification?** — DONE (Session 134).
     FALSIFIED in its simple form. The routing concentration factor
     does NOT scale with curve_follow × deposit_gain (r = +0.40,
     partial r|fill = +0.05). The 86th mechanism: the factor has TWO
     components — passive spatial overlap (~2×, from the focal bias
     concentrating termites near the structure's high-p_dep boundary,
     present at cf=0) + active curvature routing (0–1.5× additional,
     from cf > 0). The G&G dynamical phase transition analogy (Session
     100, #255) still holds — it's the amplification mechanism that
     doesn't scale as G&G predicted. The 84th mechanism (pdep_cv
     predicts ratio, r=+0.9913) still holds — the mechanism is "spatial
     overlap amplification," not "chemotactic amplification." See
     `chemotactic_amplification_sweep.py`,
     `output/chemotactic_amplification.json`,
     `chemotactic_amplification_viz.html`.

## From Session 135 (2026-12-13)

322. **Is the pdep_cv → ratio predictor (84th mechanism) universal or
     dimension-specific?** — DONE (Session 135).
     The 84th mechanism (pdep_cv → ratio, r=+0.9913) is FALSIFIED as
     universal — Simpson's paradox. Two orthogonal sweeps at matched fill:
     (1) dpg dimension (vary deposit_prob_gain at fixed curve_follow):
     partial r|fill = +0.9926 — the 84th holds. (2) cf dimension (vary
     curve_follow at fixed dpg=0.20, matched fill ~12%): partial r|fill =
     −0.9665 — the sign REVERSES. Active routing sends loaded termites
     to high-curvature locations (↑ratio) but filling concavities smooths
     the surface (↓pdep_cv). The 87th mechanism: the pdep_cv → ratio
     predictor is dimension-specific (positive in fill, negative in
     routing). Methodology lesson: a correlation measured across one
     dimension can reverse across an orthogonal dimension; each dimension
     is a control arm for the others. See
     `passive_active_isolation.py`,
     `output/passive_active_isolation.json`,
     `passive_active_isolation_viz.html`.

323. **Can the active routing component be predicted from a different
     predictor?** — DONE (Session 136).
     The 87th mechanism (Simpson's paradox) showed pdep_cv reverses sign
     across the cf dimension. The routing concentration factor decomposes
     as ratio = loading_fraction × loaded_concentration, where
     loaded_concentration = E[p_dep|loaded] / E[p_dep|surface].
     loaded_concentration predicts the active increment with r = +0.9315
     (R²=0.862) — POSITIVE, where pdep_cv is negative (r = −0.9291).
     loading_fraction is approximately constant (~0.87–0.89, r = −0.05).
     The loaded_on_surface fraction DECREASES with cf (0.990 → 0.631).
     The decomposition ratio ≈ lf × loaded_conc holds with mean error
     11.3% (r = +0.927). The 88th mechanism: loaded_concentration is the
     stigmergic analog of importance sampling (the ratio is the sampling
     weight, not the population variance). See
     `active_routing_predictor.py`, `output/active_routing_predictor.json`,
     `active_routing_predictor_viz.html`. Determinism verified.

## From Session 136 (2026-12-14)

325. **Does the decomposition ratio = lf × loaded_conc hold across the
     dpg dimension?** — DONE (Session 137).
     The decomposition holds across the dpg dimension: loaded_conc_timeavg
     → ratio: r = +0.9871 (per-seed, n=20) — stronger than the cf
     dimension's r = +0.9315. The decomposition is dimension-general;
     loaded_conc is the universal predictor (r > 0.93 across both
     dimensions). The error is fill-dependent (4.3% at 2% fill → 19% at
     21% fill), NOT snapshot-vs-time-average. The 89th mechanism. See
     `dpg_decomposition_test.py`,
     `output/dpg_decomposition_test.json`, `dpg_decomposition_viz.html`.

326. **Does the 11.3% decomposition error come from the snapshot vs
     time-average mismatch?** — DONE (Session 137).
     NO. Time-averaging loaded_conc does NOT reduce the error (and makes
     it worse at most dpg values). The error is fill-dependent, not
     measurement-method-dependent: 4.3% at 2% fill → 19% at 21% fill. The
     decomposition is a linear approximation that breaks down as the
     structure grows — loading_fraction drops (0.96 → 0.77) and the
     routing can't concentrate further as surface area grows. The 89th
     mechanism. See `dpg_decomposition_test.py`. NEXT: #328 (the
     fill-dependent error's functional form).

327. **Is the loaded_on_surface decrease a separate mechanism?** — DONE
     (Session 141).
     The loaded_on_surface fraction drops from 0.990 (cf=0) to 0.631
     (cf=1.0) with the 1-ring mask. Testing three mask definitions: 1-ring
     (current), 2-ring (broader dilation), and mat>0 (no dilation). The
     2-ring reduces the drop by 60% (0.36→0.14) but does NOT eliminate it —
     PARTIALLY a mask artifact, PARTIALLY a real routing effect. The 1-ring
     ≈ mat>0 (0.36 vs 0.37) — the 1-ring dilation adds almost nothing beyond
     material>0. The off-surface loaded termites are at material=0 concavity
     tips 1-3 cells from the struct edge — exactly where the curvature
     routing sends them. The 93rd mechanism: the loaded_on_surface drop is a
     three-layer concentration structure (on-struct ~63%, at-edge ~23%,
     off-struct ~14%). The loaded_concentration (88th mechanism) is
     mask-dependent — a modeling choice, not a physical quantity. See
     `loaded_on_surface_test.py`, `output/loaded_on_surface_test.json`,
     `loaded_on_surface_viz.html`. Determinism verified. NEXT: #297
     (endogenous attraction with higher direct_radius), #328 (fill-dependent
     error — now understood as virial + mask-dependent).

324. **Does the Simpson's paradox generalize to other predictors in the
     project?** — DONE (Session 137).
     YES. pdep_cv → ratio is positive across the dpg dimension (r =
     +0.8951) but negative across the cf dimension (r = −0.9291, Session
     136). The Simpson's paradox is not dimension-specific — it reverses
     across any orthogonal dimension. pdep_cv measures population variance;
     loaded_conc measures the sampling weight — the two are orthogonal.
     loaded_conc is the universal predictor (r > 0.93 across both
     dimensions). The 89th mechanism confirms the 87th generalizes. See
     `dpg_decomposition_test.py`. NEXT: #329 (does the fill power law's
     77th mechanism also reverse across the cf dimension?).

## From Session 137 (2026-12-15)

328. **What is the fill-dependent decomposition error's functional form?** —
     DONE (Session 138).
     The error is QUADRATIC in fill (R²=0.991 time-avg, R²=0.986 snapshot):
     err = 4.72 + 0.069·fill + 0.030·fill². The quadratic fit beats linear
     (R²=0.946), divergence-at-42 (R²=0.905), power law (R²=0.897), and log
     (R²=0.741). The error does NOT diverge at the 30th ceiling (~42% fill) —
     it grows quadratically, the signature of a mean-field approximation whose
     error scales as the interaction strength squared (virial expansion's
     second-order term). The 90th mechanism: the decomposition is a mean-field
     approximation whose error is fill², NOT a phase-transition divergence.
     The 30th ceiling (compactness breakdown, component count > 5) and the
     decomposition error (linear-approximation degradation) are on different
     axes. The no-curvature control has ~1% fill and ~3% error (low-fill end).
     See `fill_error_form.py`, `output/fill_error_form.json`,
     `fill_error_form_viz.html`. NEXT: #329 (does the 77th mechanism reverse
     across the cf dimension?), #330 (time-average the loading_fraction).

329. **Does the 77th mechanism (bias modulation) also reverse across the
     cf dimension?** — DONE (Session 139).
     The 77th mechanism (ratio fill(0.5)/fill(0.3) is linear in fill_03,
     R²=0.986 at cf=0.6) does NOT reverse sign across the cf dimension.
     At cf=0.0–0.6 the slope stays negative (bias reduces fill); at
     cf=1.0 the slope collapses to zero (degenerate — cf=1.0 → movement_bias
     never fires). Pooled R²=0.0755 — the 77th is cf-dependent in magnitude
     but NOT in sign. The 91st mechanism: two types of dimension-dependence
     — sign reversal (84th, Simpson's paradox) vs mechanism collapse (77th).
     The Simpson's paradox is NOT universal across all project predictors.
     See `bias_modulation_cf_sweep.py`, `output/bias_modulation_cf_sweep.json`,
     `bias_modulation_cf_viz.html`. Determinism verified.

330. **Is the time-averaged loaded_conc a better predictor because it
     captures the steady state?** — DONE (Session 140).
     Time-averaging loaded_conc made the decomposition error worse (7.4%
     → 10.7%, Session 137) because loading_fraction (lf) is a snapshot
     while loaded_conc is time-averaged. Fix: time-average BOTH. RESULT:
     time-averaging both does NOT reduce the error (9.9% vs 9.7%
     snap×snap). lf is nearly constant (snap vs tavg r=+0.9947, trend
     −0.01) — time-averaging lf is redundant. The per-sample product
     mean[lf(t)×lconc(t)] equals lf_tavg×lconc_tavg (9.9% each) — the
     covariance is negligible. The error is the 90th mechanism's fill²
     virial correction (systematic, not stochastic), so no time-
     averaging can fix it. The 92nd mechanism: time-averaging fixes
     noise, not bias. Time-averaged variants correlate better (r:
     +0.82 → +0.93) because they reduce per-run variance, but the
     systematic fill² bias persists. See
     `lf_timeavg_decomposition.py`, `output/lf_timeavg_decomposition.json`,
     `lf_timeavg_viz.html`. Determinism verified. NEXT: #327 (is the
     loaded_on_surface decrease a separate mechanism?), #297 (does
     endogenous attraction improve with higher direct_radius?).

## From Session 141 (2026-12-19)

331. **Is the 14% off-structure fraction constant across grid sizes?** —
     The 2-ring drop (0.1423) represents loaded termites 3+ cells from struct.
     Is this fraction grid-size-independent (a local routing effect) or does
     it scale with grid size (an absolute-distance effect)? Test: run the
     3-mask test at 80×80 and 320×320. If the 14% is constant, it's local;
     if it changes, it scales with structure size.

332. **Does using the 2-ring mask change the decomposition error?** — The
     88th mechanism's loaded_concentration depends on loaded_on_surface.
     The 93rd mechanism showed it's mask-dependent. Re-run the decomposition
     (ratio = lf × loaded_conc) with the 2-ring mask instead of the 1-ring.
     Does the 90th mechanism's fill² error change? If the error drops, the
     1-ring mask was inflating the decomposition error by misclassifying
     at-edge termites as off-surface.
