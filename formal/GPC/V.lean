import GPC.Base

open Set Filter MeasureTheory
open scoped Topology
noncomputable section
namespace GPC.V

def depth (H : ℝ → ℝ) (p : ℝ) := ∫ u in (0:ℝ)..p, H u

theorem linear_depth (a p : ℝ) :
    depth (fun t => a*t) p = a*p^2/2 := by
  have der : ∀ x ∈ uIcc 0 p, HasDerivAt (fun t => a*t^2/2) (a*x) x := by
    intro x _
    simp only [sq]
    convert (((hasDerivAt_id' x).mul (hasDerivAt_id' x)).const_mul a).div_const (2:ℝ) using 1
    ring
  unfold depth
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt der
    ((continuous_const.mul continuous_id).intervalIntegrable _ _)]
  ring

theorem depth_limit {H : ℝ → ℝ} {K : ℝ}
    (int : ∀ᶠ p in 𝓝[>] (0:ℝ), IntervalIntegrable H volume 0 p)
    (h : Tendsto (fun p => H p / p) (𝓝[>] 0) (𝓝 K)) :
    Tendsto (fun p => depth H p / p^2) (𝓝[>] 0) (𝓝 (K/2)) := by
  apply Metric.tendsto_nhds.mpr
  intro ε he
  obtain ⟨δ,hd,small⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp (Metric.tendsto_nhds.mp h ε he)
  filter_upwards [Ioo_mem_nhdsGT hd,int] with p hp hi
  have hp0 := hp.1
  have est : ∀ t ∈ Ioo 0 p, (K-ε)*t ≤ H t ∧ H t ≤ (K+ε)*t := by
    intro t ht
    have hh : dist (H t / t) K < ε := small ⟨ht.1,ht.2.trans hp.2⟩
    rw [Real.dist_eq,abs_lt] at hh
    exact ⟨(le_div_iff₀ ht.1).mp (by linarith), (div_le_iff₀ ht.1).mp (by linarith)⟩
  have ci : ∀ a : ℝ, IntervalIntegrable (fun t => a*t) volume 0 p :=
    fun a => (continuous_const.mul continuous_id).intervalIntegrable _ _
  have lo : depth (fun t => (K-ε)*t) p ≤ depth H p :=
    intervalIntegral.integral_mono_on_of_le_Ioo hp0.le (ci _) hi (fun t ht => (est t ht).1)
  have up : depth H p ≤ depth (fun t => (K+ε)*t) p :=
    intervalIntegral.integral_mono_on_of_le_Ioo hp0.le hi (ci _) (fun t ht => (est t ht).2)
  rw [linear_depth] at lo up
  have ps := pow_pos hp0 2
  rw [Real.dist_eq,abs_lt, lt_sub_iff_add_lt, sub_lt_iff_lt_add,
    lt_div_iff₀ ps, div_lt_iff₀ ps]
  constructor <;> linarith [mul_pos he ps]

-- Invert the integrated order book along any local inverse P.
theorem power_transfer {D B P : ℝ → ℝ} {d l A b : ℝ}
    (hd : 0 < d) (hA : 0 < A)
    (depth_asym : Tendsto (fun p => D p / p^d) (𝓝[>] 0) (𝓝 A))
    (cost_asym : Tendsto (fun p => B p / p^l) (𝓝[>] 0) (𝓝 b))
    (pin : Tendsto P (𝓝[>] 0) (𝓝[>] 0))
    (inv : ∀ᶠ q in 𝓝[>] (0:ℝ), D (P q) = q) :
    Tendsto (fun q => B (P q) / q^(l/d)) (𝓝[>] 0) (𝓝 (b/A^(l/d))) := by
  have e := (cost_asym.comp pin).div
    ((depth_asym.comp pin).rpow_const (p := l/d) (Or.inl hA.ne')) (Real.rpow_pos_of_pos hA _).ne'
  apply e.congr'
  filter_upwards [inv, pin.eventually self_mem_nhdsWithin,self_mem_nhdsWithin] with q hq hp pos
  have hpos : 0 < P q := hp
  simp only [Pi.div_apply,Function.comp_apply,hq]
  rw [Real.div_rpow (show 0 ≤ q from (show 0 < q from pos).le)
    (Real.rpow_pos_of_pos hpos d).le, ← Real.rpow_mul hpos.le,
    mul_div_cancel₀ l hd.ne', div_div_div_cancel_right₀ (Real.rpow_pos_of_pos hpos l).ne']

theorem square_root {H B P : ℝ → ℝ} {K b : ℝ} (hk : 0 < K)
    (int : ∀ᶠ p in 𝓝[>] (0:ℝ), IntervalIntegrable H volume 0 p)
    (h : Tendsto (fun p => H p / p) (𝓝[>] 0) (𝓝 K))
    (cost : Tendsto (fun p => B p / p) (𝓝[>] 0) (𝓝 b))
    (pin : Tendsto P (𝓝[>] 0) (𝓝[>] 0))
    (inv : ∀ᶠ q in 𝓝[>] (0:ℝ), depth H (P q) = q) :
    Tendsto (fun q => B (P q) / Real.sqrt q) (𝓝[>] 0) (𝓝 (b/Real.sqrt (K/2))) := by
  simp only [Real.sqrt_eq_rpow]
  apply power_transfer (D := depth H) (by norm_num : (0:ℝ)<2) (by positivity) _ _ pin inv
  · simpa only [Real.rpow_two] using depth_limit int h
  · simpa only [Real.rpow_one] using cost

def exponent (l ν α σ : ℝ) := l/(1+ν+α*min 1 (l/σ))

theorem classification {l ν α σ : ℝ} (hl : 0 < l) (hn : 0 ≤ ν) (ha : 0 < α) (hs : 0 < σ) :
    (exponent l ν α σ = 1/2 ↔ 2*l = 1+ν+α*min 1 (l/σ)) := by
  unfold exponent
  rw [div_eq_div_iff (by positivity) (by norm_num : (2:ℝ) ≠ 0)]
  ring_nf

theorem regimes :
    exponent 1 0 1 1 = 1/2 ∧ exponent 1 1 1 1 = 1/3 ∧ exponent 1 0 1 2 = 2/3 := by
  norm_num [exponent,min_def]

theorem stable_unique {X : Type} [TopologicalSpace X] (power : X → ℝ)
    (hd : Dense {x | power x = 1/2}) {x : X} {e : ℝ}
    (stable : ∀ᶠ y in 𝓝 x, power y = e) : e = 1/2 := by
  obtain ⟨s,hs,ho,hx⟩ := mem_nhds_iff.mp stable
  obtain ⟨y,hy,hys⟩ := hd.exists_mem_open ho ⟨x,hx⟩
  exact (show power y = e from hs hys).symm.trans hy

end GPC.V

namespace GPC.V

-- A positive power law with nonzero finite coefficient has just one exponent.
theorem exponent_order {I : ℝ → ℝ} {a b u v : ℝ}
    (hu : u ≠ 0) (ha : Tendsto (fun q => I q / q^a) (𝓝[>] 0) (𝓝 u))
    (hb : Tendsto (fun q => I q / q^b) (𝓝[>] 0) (𝓝 v)) : b ≤ a := by
  by_contra! h
  have d := sub_pos.mpr h
  have t : Tendsto (fun q : ℝ => q^(b-a)) (𝓝[>] 0) (𝓝 0) := by
    simpa [Real.zero_rpow d.ne'] using
      (tendsto_nhdsWithin_of_tendsto_nhds (s := Ioi (0:ℝ)) (show Tendsto (fun x : ℝ => x) (𝓝 0) (𝓝 0) from tendsto_id)).rpow_const
        (p := b-a) (Or.inr d.le)
  have z : Tendsto (fun q => I q / q^a) (𝓝[>] 0) (𝓝 (v*0)) := by
    apply (hb.mul t).congr'
    filter_upwards [self_mem_nhdsWithin] with q hq
    have hp : 0 < q := hq
    rw [Real.rpow_sub hp]
    have hp' := (Real.rpow_pos_of_pos hp b).ne'
    field_simp
  exact hu ((tendsto_nhds_unique ha z).trans (mul_zero _))

theorem stable_square {X : Type} [TopologicalSpace X] (I : X → ℝ → ℝ)
    (hd : Dense {x | ∃ u : ℝ, 0 < u ∧
      Tendsto (fun q => I x q / Real.sqrt q) (𝓝[>] 0) (𝓝 u)})
    {x : X} {e : ℝ}
    (stable : ∀ᶠ y in 𝓝 x, ∃ v : ℝ, 0 < v ∧
      Tendsto (fun q => I y q / q^e) (𝓝[>] 0) (𝓝 v)) : e = 1/2 := by
  obtain ⟨s,hs,ho,hx⟩ := mem_nhds_iff.mp stable
  obtain ⟨y,⟨u,hu,lim⟩,hys⟩ := hd.exists_mem_open ho ⟨x,hx⟩
  obtain ⟨v,hv,lim'⟩ := hs hys
  simp only [Real.sqrt_eq_rpow] at lim
  exact le_antisymm (exponent_order hu.ne' lim lim') (exponent_order hv.ne' lim' lim)

end GPC.V
