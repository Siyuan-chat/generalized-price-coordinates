import GPC.Base

open Set Filter
open scoped Topology
namespace GPC.II

-- The two-parameter remainder after a cubic credit.
theorem minimax {c : ℝ} (hc : 0 ≤ c) :
    IsLeast {m : ℝ | ∃ a b : ℝ, 3*a-b = c ∧ m = max |a| |b|} (c/4) := by
  constructor
  · refine ⟨c/4,-(c/4),by ring,?_⟩
    rw [abs_neg,abs_of_nonneg (by positivity : 0 ≤ c/4),max_self]
  · rintro m ⟨a,b,h,rfl⟩
    linarith [le_abs_self a,neg_le_abs b,le_max_left |a| |b|,le_max_right |a| |b|]

theorem remainder (x y u v V : ℝ) (h : u^2+v^2 ≤ V^2) (hv : 0 ≤ V) :
    |(-2*x*y)*u+(x^2-y^2)*v| ≤ (x^2+y^2)*V := by
  have hid : ((-2*x*y)*u+(x^2-y^2)*v)^2 + ((-2*x*y)*v-(x^2-y^2)*u)^2 =
      (x^2+y^2)^2*(u^2+v^2) := by ring
  apply le_of_sq_le_sq _ (by positivity)
  rw [sq_abs, mul_pow]
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg (x^2+y^2)),
    sq_nonneg ((-2*x*y)*v-(x^2-y^2)*u)]

theorem credit {x y u v V c ρ : ℝ} (cap : u^2+v^2 ≤ V^2)
    (hv : 0 ≤ V) (hc : 0 ≤ c) (rate : V*c/4 ≤ ρ) :
    0 ≤ ρ*(x^2+y^2)+c/4*((-2*x*y)*u+(x^2-y^2)*v) := by
  have h := (neg_le_abs _).trans (remainder x y u v V cap hv)
  linarith [mul_le_mul_of_nonneg_left h hc,
    mul_le_mul_of_nonneg_right rate (add_nonneg (sq_nonneg x) (sq_nonneg y))]

-- The endpoints do not require a decision on local safety at equality.
theorem local_infimum {safe : Set ℝ} {V c : ℝ}
    (above : ∀ ρ, V*c/4 < ρ → ρ ∈ safe) (below : ∀ ρ, ρ < V*c/4 → ρ ∉ safe) :
    IsGLB safe (V*c/4) := by
  refine ⟨fun ρ h => le_of_not_gt (fun hlt => below ρ hlt h), ?_⟩
  intro b hb
  by_contra! h
  obtain ⟨ρ, h1,h2⟩ := exists_between h
  exact (not_le.mpr h2) (hb (above ρ h1))

-- A5. Reach is the outward speed barrier, in units of the trading cap.
theorem radial_threshold {R V ρ C : ℝ} (hv : 0 < V) (b reach : ℝ → ℝ)
    (sup : IsLUB ((fun r => min (|b r| / r) (reach r)) '' Ioo 0 R) C) :
    V*C ≤ ρ ↔ ∀ r ∈ Ioo 0 R, ρ < V*reach r →
      ∀ v : ℝ, |v| ≤ V → 0 ≤ ρ*r - b r*v := by
  constructor
  · intro h r hr access v cap
    have hmin : min (|b r|/r) (reach r) ≤ C := sup.1 ⟨r,hr,rfl⟩
    have ha : |b r|/r ≤ C := (min_le_iff.mp hmin).resolve_right
      (fun bad => (not_le.mpr access) ((mul_le_mul_of_nonneg_left bad hv.le).trans h))
    have hbr := (div_le_iff₀ hr.1).mp ha
    have t : b r*v ≤ |b r| * V := (le_abs_self _).trans (by
      rw [abs_mul]; exact mul_le_mul_of_nonneg_left cap (abs_nonneg _))
    linarith [mul_le_mul_of_nonneg_right hbr hv.le,mul_le_mul_of_nonneg_right h hr.1.le]
  · intro test
    apply (le_div_iff₀' hv).mp
    apply sup.2
    rintro _ ⟨r,hr,rfl⟩
    by_cases access : ρ < V*reach r
    · apply min_le_of_left_le
      rw [div_le_div_iff₀ hr.1 hv]
      rcases le_total 0 (b r) with h|h
      · rw [abs_of_nonneg h]
        linarith [test r hr access V (abs_of_pos hv).le]
      · rw [abs_of_nonpos h]
        linarith [test r hr access (-V) (by simp [abs_of_pos hv])]
    · exact min_le_of_right_le ((le_div_iff₀' hv).mpr (not_lt.mp access))

-- Strict slack allows a feasible tangential velocity with negative radial cash rate.
theorem circular_witness {a b r ρ V : ℝ} (hr : 0 < r)
    (hρ : 0 ≤ ρ) (slack : ρ*r < V*|b|) :
    ∃ u v : ℝ, a*u+b*v=ρ*r ∧ u^2+v^2 < V^2 ∧ r*u < 0 := by
  have hb : b ≠ 0 := by
    intro h
    rw [h,abs_zero,mul_zero] at slack
    exact (not_lt_of_ge (mul_nonneg hρ hr.le)) slack
  let f := fun t : ℝ => t^2+((ρ*r+a*t)/b)^2
  have h : f 0 < V^2 := by
    have hlt : |ρ*r/b| < V := by
      rw [abs_div, abs_of_nonneg (mul_nonneg hρ hr.le)]
      exact (div_lt_iff₀ (abs_pos.mpr hb)).mpr slack
    simpa [f] using (sq_lt_sq.mpr (hlt.trans_le (le_abs_self V)))
  have ct : Continuous f := by unfold f; fun_prop
  obtain ⟨t,ht,ht'⟩ := ((eventually_mem_nhdsWithin : ∀ᶠ t : ℝ in 𝓝[>] 0, t ∈ Ioi 0).and
    ((ct.continuousWithinAt (s := Ioi 0) (x := 0)).eventually (gt_mem_nhds h))).exists
  refine ⟨-t,(ρ*r+a*t)/b,?_,?_,mul_neg_of_pos_of_neg hr (neg_neg_of_pos ht)⟩
  · field_simp
  · rw [neg_sq]; exact ht'

end GPC.II

namespace GPC.II

-- Explicit optimum in the smooth example following Theorem 4.4.
theorem smooth_rate {R V ρ k l : ℝ} (hv : 0 < V) (hk : 0 < k) (hl : 0 < l) (hr : l < R)
    (reach : ℝ → ℝ) (access : k/(2*l) ≤ reach l) :
    V*(k/(2*l)) ≤ ρ ↔ ∀ r ∈ Ioo 0 R, ρ < V*reach r →
      ∀ v : ℝ, |v| ≤ V → 0 ≤ ρ*r - (k*r^2/(l^2+r^2))*v := by
  apply radial_threshold hv (fun r => k*r^2/(l^2+r^2)) reach
  constructor
  · rintro _ ⟨r,h,rfl⟩
    apply min_le_of_left_le
    have hp := h.1
    rw [abs_of_pos (by positivity : 0 < k*r^2/(l^2+r^2))]
    rw [div_le_div_iff₀ hp (by positivity), div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    linarith [mul_nonneg (mul_pos hk hp).le (sq_nonneg (l-r))]
  · intro u hu
    have h1 : |k*l^2/(l^2+l^2)| / l = k/(2*l) := by
      rw [abs_of_pos (by positivity : 0 < k*l^2/(l^2+l^2))]
      field_simp
      ring
    have h2 : min (|k*l^2/(l^2+l^2)| / l) (reach l) ≤ u := hu ⟨l,⟨hl,hr⟩,rfl⟩
    rwa [h1,min_eq_left access] at h2

-- Costs compose additively. Reflection cancels the inventory vector.
theorem repeated_loss {ι : Type} (inventory : ℕ → ι → ℝ)
    {cost : ℝ} (hc : cost < 0) (access : ℝ) :
    ∃ n : ℕ, (∀ i, inventory n i + -inventory n i = 0) ∧ 2*(access+n*cost) < 0 := by
  obtain ⟨n,hn⟩ := exists_nat_gt (access/(-cost))
  rw [div_lt_iff₀ (neg_pos.mpr hc)] at hn
  exact ⟨n,fun _ => add_neg_cancel _,by linarith⟩

end GPC.II
