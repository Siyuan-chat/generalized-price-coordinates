# Research instructions for collaborating agents

## Project scope and priority

GPC is a mathematical-finance methods project, not a trading strategy or software-first product. Keep it independent of the no-news-crash manuscript. The research sequence is foundation -> classical theorem simplification -> nontrivial pricing result. Work on the currently authorized phase rather than prematurely drafting the entire paper.

## Fixed conceptual baseline

- Credit the least-resistance intuition associated with Livermore via Lefèvre (1923), then motivate the overdamped price-impact approximation using the generalized-coordinate viewpoint of analytical mechanics.
- Derive the coordinates independently from the requirement that pure transaction flow act as additive displacement; subsequently establish correspondence with AFS (2010).
- Treat the analogy as phenomenological. Do not assume least action, physical energy, automatic choice of price direction, or equivalence of impact resistance and resilience.
- The initial deterministic model uses S > 0, a fixed reference S_*, signed shares Q, signed notional X, and continuous positive response g(S). For continuous finite-variation pure-impact paths, dS = g(S)dQ and dX = S dQ.
- Maintain separate share (Psi) and notional (Phi) coordinates. Explicitly distinguish Phi as a function of S from the composite convex potential C = Phi composed with Psi inverse.
- AFS depth and cost identities are established prior art. Distinguish local pure-impact correspondence from equivalence of full dynamic models.

## Mathematical rigor

- Specify state domains, units, normalization, regularity, path class, boundary conditions and transaction/execution conventions.
- Establish existence, uniqueness and invertibility under explicit hypotheses. Distinguish local from global results, and continuous paths from finite jumps.
- Label each claim: established literature, verified elementary identity, candidate proposition, proved result, or open question. A formal algebraic identity is not by itself a verified financial pricing theorem.
- Do not change assumptions silently. In stochastic models distinguish Ito and Stratonovich conventions, exogenous moves and self-impact, and mark-to-market versus liquidation wealth.
- Check self-financing, admissibility, arbitrage, hedging feasibility, terminal conditions, and solution existence before making derivative-pricing claims.
- For classical theorem benchmarks, reproduce the original assumptions and result exactly; compare proofs and identify whether any simplification or generalization is actually new.
- Search primary literature before claiming originality; record precise theorem/section/page references and unresolved equivalences.
- Prefer analytic derivation and counterexamples. Use deterministic scripts or symbolic/numerical tests as support; they do not replace proof.

## Workflow

- Use Chinese for exploratory discussions and English for manuscript drafts unless the author requests otherwise.
- Keep research notes, literature evidence, candidate proofs and manuscript claims distinguishable.
- Record decisions and unresolved questions in ROADMAP.md or later dedicated notes. Do not freeze hypotheses without author agreement.
- Do not add speculative material to the main manuscript, modify unrelated repositories, publish the repository, choose a license, submit a preprint, or claim validation without authorization.
- Keep commits focused and reviewable. Do not add placeholder-heavy scaffolding without a substantive need.
