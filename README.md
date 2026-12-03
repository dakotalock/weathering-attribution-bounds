# When can rock-weathering measurements identify carbon removal?

**Research note | 3 December 2026 | Mathematical diagnostic; synthetic examples only**

Crushed silicate can generate bicarbonate alkalinity when weathered by carbonic acid. It can also dissolve under stronger acids without equivalent bicarbonate generation. Meanwhile unrelated reactions can generate carbonate alkalinity. A cation-tracer result and an alkalinity result can therefore both be correct without proving that they came from the same reactions.

**Result:** For a simplified, independently closed accounting pool, two measurements constrain but do not generally identify their overlap. Separating independent experiments before adding their results can materially narrow the range. Two synthetic cases have exactly the same pooled measurements, yet separate accounting bounds their attributed charge at **75–95** equivalents in one case and **5–25** in the other. Pooled data admit **0–100** in both. This is not a new chemical mechanism or an estimate of tonnes removed.

## Accounting model

Use molar charge equivalents, not mass or number of ions. Work in a control volume and interval for which a nonnegative charge-generation budget closes under a declared, validated reaction model. Every modeled equivalent belongs to one source class (target applied silicate vs. all other admitted sources) and one reaction route (the independently attributable carbonate-alkalinity-generating route vs. all other routes). Let T be total charge, S the charge sourced from the input silicate, A the charge attributed to the carbonate-alkalinity route (both source classes), and X their overlap, the target. "Carbonate" here describes the alkalinity route, not a carbonate-rock source.

This allocation is on the reaction ledger; it does not assert that ions have persistent physical partners in solution. In particular, a titration is not directly A. One must exclude or separately bound organic and other noncarbonate alkalinity and correct for inlet/outlet budgets, storage/exchange, counterions, secondary reactions and blank/control contributions. Do not apply this model directly to signed treatment-minus-control values, or to cations measured from one pool and alkalinity measured from another. An unresolved closure is an experimental result, not permission to force closure.

| Source | Carbonate-alkalinity route | Other routes |
| --- | ---: | ---: |
| Target silicate | X | S − X |
| All others | A − X | T − S − A + X |

Nonnegativity of the four cells implies:

    max(0, S + A − T) ≤ X ≤ min(S, A).

The bound is sharp for these assumptions: every X in the interval constructs the displayed table with the given margins. These are the standard two-margin Fréchet bounds applied as a weathering measurement diagnostic, not a claim of discovery or geochemical priority.

### What sampling changes

For independently closed, disjoint pools, sum the lower bounds and sum the upper bounds. These are sharp if there are no additional cross-pool constraints. Since sum(max(0, zᵢ)) ≥ max(0, sum(zᵢ)), and sum(min(Sᵢ,Aᵢ)) ≤ min(sum(Sᵢ),sum(Aᵢ)), the bounds can never get wider in that idealized comparison. In real experiments, the additional measurements can introduce uncertainty and closure problems, so the improvement must be demonstrated. Adjacent storm windows, permeable soil layers or neighboring field plots are not independent accounting pools merely because they have labels. Transfers, changes in inventory and delayed drainage must be measured or modeled jointly first.

| Synthetic case | Pool 1 (T,S,A) | Pool 2 (T,S,A) | Pool first | Bound separately |
| --- | --- | --- | --- | --- |
| High source overlaps high route | 100, 90, 85 | 100, 10, 15 | 0–100 | 75–95 |
| High source overlaps low route | 100, 90, 15 | 100, 10, 85 | 0–100 | 5–25 |

If T is known and S and A each have independent feasible ranges, use the two lower endpoints for the lower bound and the two upper endpoints for the upper. Joint uncertainty can give tighter results; a statistical confidence level must come from the measurement design, not from the formula. If a separately validated process measurement caps the silicate charge going to all other routes at U, then X ≥ S − U as well. Such a constraint is valuable only if it improves the uncertainty-aware bound and is mutually consistent with the other data.

## Falsifiable measurement plan

1. Start with independently drained, blank-corrected laboratory columns: matched applied silicate, carbonate/background material mixtures, and no-amendment controls. Use separately known carbonate vs. strong-acid contributions in validation runs, including regimes where silicate release is large but carbonate alkalinity generation is small. Blind the analyst to the assigned validation conditions. This is a laboratory design, not a recommendation to add acid, rock or tracers to open land.
2. Measure inflow/outflow and changes in inventory. Cross-check source attribution using independent solids and dissolved tracers calibrated on endmembers. Quantify strong-acid anions, dissolved inorganic carbon, noncarbonate alkalinity and retained/secondary phases. Require overlap of measured budgets within bench-validated uncertainty before running the allocation. Keep the reaction-model check separate from the measurement precision estimate.
3. Report pooled and separately closed intervals, including uncertainty and missing pathways. Predefine success as containment of independent validation references and material interval narrowing in runs where independent accounting is warranted. If closure fails, the independently measured overlap falls outside the interval, or the result remains compatible with zero target overlap, report that limitation. Do not turn ambiguous charge into credited carbon removal.

**Atmospheric accounting comes after attribution.** Positive X is not proof of net atmospheric CO₂ removal. Carbon source, alkalinity fate and downstream losses/degassing, soil-carbon changes and life-cycle emissions still need their own measurements or defensible bounds. Weighting equivalents by a universal conversion factor is not supplied here.

## Primary context

- [Reershemius et al., initial experimental validation of a soil-based weathering mass balance](https://pubmed.ncbi.nlm.nih.gov/37961896/).
- [Midwestern field trial contrasting base-cation release and alkalinity in basalt and steel slag treatments](https://www.frontiersin.org/journals/climate/articles/10.3389/fclim.2025.1657058/full).
- [Granular basalt hillslope mass-balance experiment](https://doi.org/10.1016/j.epsl.2025.119662), comparing bicarbonate and ionic charge balances.
- [Noncarbonate alkalinity and dissolved organic carbon in experimental weathering leachate](https://doi.org/10.1016/j.apgeochem.2026.106685).
- [Field evidence of critical-zone limitations on alkalinity export](https://www.nature.com/articles/s41586-026-10936-3).

## Reproduce

Python 3.10+; standard library only.

    python3 bounds.py
    python3 -m unittest -v

[examples.csv](examples.csv) contains only synthetic scenarios. The tests enumerate integer allocation tables, check interval endpoints and explicit witnesses, and regenerate the CSV byte-for-byte.
