import GPC.Base

open Set Filter MeasureTheory
open scoped Topology
noncomputable section
namespace GPC.I

def coord (w : ℝ → ℝ) (a x : ℝ) := ∫ u in a..x, w u

variable {D : Set ℝ} {a : ℝ} {w g : ℝ → ℝ}

theorem primitive (op : IsOpen D) (cv : Convex ℝ D) (ha : a ∈ D)
    (hw : ContinuousOn w D) {x : ℝ} (hx : x ∈ D) :
    HasDerivAt (coord w a) (w x) x :=
  intervalIntegral.integral_hasDerivAt_right
    (hw.mono (cv.ordConnected.uIcc_subset ha hx)).intervalIntegrable
    (hw.stronglyMeasurableAtFilter op x hx) (hw.continuousAt (op.mem_nhds hx))

theorem normalized (op : IsOpen D) (cv : Convex ℝ D) (ha : a ∈ D)
    (hw : ContinuousOn w D) (pos : ∀ x ∈ D, 0 < w x) :
    coord w a a = 0 ∧ StrictMonoOn (coord w a) D ∧
    ∀ F : ℝ → ℝ, F a = 0 → (∀ x ∈ D, HasDerivAt F (w x) x) → EqOn F (coord w a) D := by
  have h := fun x hx => primitive op cv ha hw (x := x) hx
  have h0 : coord w a a = 0 := by simp [coord]
  refine ⟨h0, strictMonoOn_of_deriv_pos cv
    (fun x hx => (h x hx).continuousAt.continuousWithinAt) ?_, ?_⟩
  · intro x hx
    rw [(h x (interior_subset hx)).deriv]
    exact pos x (interior_subset hx)
  · intro F hf hd
    exact op.eqOn_of_deriv_eq cv.isPreconnected
      (fun x hx => (hd x hx).differentiableAt.differentiableWithinAt)
      (fun x hx => (h x hx).differentiableAt.differentiableWithinAt)
      (fun x hx => (hd x hx).deriv.trans (h x hx).deriv.symm) ha (hf.trans h0.symm)

theorem increments (op : IsOpen D) (cv : Convex ℝ D) (ha : a ∈ D)
    (hw : ContinuousOn w D) {S Q v : ℝ → ℝ} {T : Set ℝ}
    (ot : IsOpen T) (ct : Convex ℝ T) (inside : MapsTo S T D)
    (hs : ∀ t ∈ T, HasDerivAt S (v t) t)
    (hq : ∀ t ∈ T, HasDerivAt Q (w (S t) * v t) t) {s t : ℝ} (u : s ∈ T) (z : t ∈ T) :
    coord w a (S t) - coord w a (S s) = Q t - Q s := by
  have hd : ∀ r ∈ T, HasDerivAt (fun y => coord w a (S y) - Q y) 0 r := by
    intro r hr
    simpa only [Function.comp_def, sub_self] using
      (((primitive op cv ha hw (inside hr)).comp r (hs r hr)).sub (hq r hr))
  have e := ot.eqOn_of_deriv_eq (g := fun _ => coord w a (S s) - Q s) ct.isPreconnected
    (fun r hr => (hd r hr).differentiableAt.differentiableWithinAt)
    (fun _ _ => differentiableAt_const _ |>.differentiableWithinAt)
    (fun r hr => (hd r hr).deriv.trans (hasDerivAt_const r _).deriv.symm) u rfl z
  change coord w a (S t) - Q t = coord w a (S s) - Q s at e
  linarith

theorem marginal (op : IsOpen D) (cv : Convex ℝ D) (ha : a ∈ D)
    (hg : ContinuousOn g D) (pg : ∀ x ∈ D, 0 < g x)
    {P : ℝ → ℝ} {e : ℝ} (pe : P e ∈ D) (hp : ContinuousAt P e)
    (inv : ∀ᶠ y in 𝓝 e, coord (fun x => 1 / g x) a (P y) = y) :
    HasDerivAt P (g (P e)) e ∧
    HasDerivAt (coord (fun x => x / g x) a ∘ P) (P e) e := by
  have hn := fun x hx => (pg x hx).ne'
  have d := primitive op cv ha ((continuousOn_const (c := (1 : ℝ))).div hg hn) pe
  have p : HasDerivAt P (g (P e)) e := by
    simpa using HasDerivAt.of_local_left_inverse hp d (one_div_ne_zero (hn _ pe)) inv
  refine ⟨p, ?_⟩
  simpa [div_mul_cancel₀ _ (hn _ pe)] using
    (primitive op cv ha (continuousOn_id.div hg hn) pe).comp e p

end GPC.I

namespace GPC.I
open Finset

-- Both transaction coordinates are covered, with w = 1/g or w = id/g.
theorem share_cash {D : Set ℝ} {a : ℝ} {g : ℝ → ℝ}
    (op : IsOpen D) (cv : Convex ℝ D) (ha : a ∈ D) (hp : ∀ x ∈ D, 0 < x)
    (hg : ContinuousOn g D) (pg : ∀ x ∈ D, 0 < g x) :
    ∀ w ∈ ({fun x => 1 / g x, fun x => x / g x} : Set (ℝ → ℝ)),
      coord w a a = 0 ∧ StrictMonoOn (coord w a) D ∧
      ∀ F : ℝ → ℝ, F a = 0 → (∀ x ∈ D, HasDerivAt F (w x) x) → EqOn F (coord w a) D := by
  intro w hw
  have hn := fun x hx => (pg x hx).ne'
  rcases hw with rfl | h
  · exact normalized op cv ha ((continuousOn_const (c := (1:ℝ))).div hg hn)
      (fun x hx => one_div_pos.mpr (pg x hx))
  · have e : w = fun x => x/g x := h
    rw [e]
    exact normalized op cv ha (continuousOn_id.div hg hn) (fun x hx => div_pos (hp x hx) (pg x hx))

-- Uniform error estimate on a single move, including reverse trades.
theorem step_error {D : Set ℝ} {a x y ε : ℝ} {w : ℝ → ℝ} (cv : Convex ℝ D)
    (ha : a ∈ D) (hx : x ∈ D) (hy : y ∈ D) (hw : ContinuousOn w D)
    (osc : ∀ t ∈ uIcc x y, |w t-w x| ≤ ε) :
    |(coord w a y - coord w a x) - w x*(y-x)| ≤ ε*|y-x| := by
  have i : IntervalIntegrable w volume x y := (hw.mono (cv.ordConnected.uIcc_subset hx hy)).intervalIntegrable
  have j : IntervalIntegrable w volume a x := (hw.mono (cv.ordConnected.uIcc_subset ha hx)).intervalIntegrable
  have h := intervalIntegral.norm_integral_le_of_norm_le_const
    (a := x) (b := y) (f := fun t => w t-w x) (C := ε) (fun t ht => by
      rw [Real.norm_eq_abs]; exact osc t (Ioc_subset_Icc_self ht))
  rw [intervalIntegral.integral_sub i intervalIntegrable_const,intervalIntegral.integral_const,
    smul_eq_mul, Real.norm_eq_abs] at h
  unfold coord
  rw [← intervalIntegral.integral_add_adjacent_intervals j i,add_sub_cancel_left,mul_comm (w x)]
  exact h

-- Mesh representation of a continuous bounded-variation path. No time derivative is assumed.
theorem bv_sweep {D : Set ℝ} {a s t B : ℝ} {w : ℝ → ℝ}
    (cv : Convex ℝ D) (ha : a ∈ D) (hw : ContinuousOn w D)
    (uc : UniformContinuousOn w D) (P : ℕ → ℕ → ℝ) (size : ℕ → ℕ)
    (start : ∀ n, P n 0 = s) (finish : ∀ n, P n (size n) = t)
    (inside : ∀ n i, P n i ∈ D)
    (variation : ∀ n, ∑ i ∈ range (size n), |P n (i+1)-P n i| ≤ B)
    (fine : ∀ δ > 0, ∀ᶠ n in atTop, ∀ i ∈ range (size n), |P n (i+1)-P n i| < δ) :
    Tendsto (fun n => ∑ i ∈ range (size n), w (P n i)*(P n (i+1)-P n i))
      atTop (𝓝 (coord w a t-coord w a s)) := by
  have hb : 0 ≤ B := (sum_nonneg (fun i _ => abs_nonneg _)).trans (variation 0)
  apply Metric.tendsto_nhds.mpr
  intro ε he
  let η := ε/(B+1)
  have hp : 0 < η := by unfold η; positivity
  obtain ⟨δ,hd,ctrl⟩ := Metric.uniformContinuousOn_iff.mp uc η hp
  filter_upwards [fine δ hd] with n hn
  let A := fun i => coord w a (P n i)
  have telesc : (∑ i ∈ range (size n), (A (i+1) - A i)) = coord w a t-coord w a s := by
    rw [sum_range_sub]; simp [A,start,finish]
  rw [dist_comm,Real.dist_eq,← telesc,← sum_sub_distrib]
  apply lt_of_le_of_lt (abs_sum_le_sum_abs _ _)
  have small : η*B < ε := by
    have hh : η*(B+1) = ε := div_mul_cancel₀ _ (by positivity : 0 < B+1).ne'
    linarith
  refine lt_of_le_of_lt ?_ small
  apply le_trans _ (mul_le_mul_of_nonneg_left (variation n) hp.le)
  rw [mul_sum]
  refine sum_le_sum (fun i hi => step_error cv ha (inside n i) (inside n (i+1)) hw ?_)
  intro u hu
  have du : dist u (P n i) < δ := by
    rw [Real.dist_eq]
    rcases mem_uIcc.mp hu with h|h
    · rw [abs_of_nonneg (sub_nonneg.mpr h.1)]
      exact lt_of_le_of_lt ((sub_le_sub_right h.2 _).trans (le_abs_self _)) (hn i hi)
    · rw [abs_of_nonpos (sub_nonpos.mpr h.2)]
      exact lt_of_le_of_lt ((neg_le_neg (sub_le_sub_right h.1 _)).trans (neg_le_abs _)) (hn i hi)
  have hd' := ctrl u (cv.ordConnected.uIcc_subset (inside n i) (inside n (i+1)) hu) (P n i) (inside n i) du
  rw [Real.dist_eq] at hd'; exact hd'.le

end GPC.I
