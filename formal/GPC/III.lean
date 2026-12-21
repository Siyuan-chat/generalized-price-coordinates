import GPC.Base

open Set MeasureTheory
namespace GPC.III

-- Strict ordering follows from injectivity and positivity, not a derivative assumption.
theorem contact_order {a b : ℝ} {K : ℝ → ℝ} (hc : ContinuousOn K (Icc a b))
    (hi : InjOn K (Icc a b)) (hz : K a = 0) (hp : ∀ x ∈ Ioc a b, 0 < K x) :
    StrictMonoOn K (Icc a b) := by
  intro x hx y hy hxy
  by_contra! h
  obtain ⟨z,hz',he⟩ := intermediate_value_Icc hx.1
    (hc.mono (Icc_subset_Icc_right hx.2)) (show K y ∈ Icc (K a) (K x) from
      ⟨hz ▸ (hp y ⟨hx.1.trans_lt hxy,hy.2⟩).le,h⟩)
  have hzy := hi ⟨hz'.1,hz'.2.trans hx.2⟩ hy he
  exact (not_le.mpr hxy) (hzy ▸ hz'.2)

theorem capacity {a b : ℝ} {K : ℝ → ℝ} (hab : a < b)
    (hc : ContinuousOn K (Icc a b)) (hi : InjOn K (Icc a b))
    (hz : K a = 0) (hp : ∀ x ∈ Ioc a b, 0 < K x) (k : ℝ) :
    (∃! x, x ∈ Ioc a b ∧ K x = k) ↔ 0 < k ∧ k ≤ K b := by
  constructor
  · rintro ⟨x,⟨hx,rfl⟩,_⟩
    exact ⟨hp x hx, (contact_order hc hi hz hp).monotoneOn
      (Ioc_subset_Icc_self hx) (right_mem_Icc.mpr hab.le) hx.2⟩
  · rintro ⟨hk,hu⟩
    obtain ⟨x,hx,e⟩ := intermediate_value_Icc hab.le hc
      (show k ∈ Icc (K a) (K b) by rw [hz]; exact ⟨hk.le,hu⟩)
    have ax : a < x := hx.1.lt_of_ne (by intro eq; rw [← eq,hz] at e; exact hk.ne e)
    exact ⟨x,⟨⟨ax,hx.2⟩,e⟩,fun y hy => hi (Ioc_subset_Icc_self hy.1) hx (hy.2.trans e.symm)⟩

theorem upper_face {δ Y gap q K T X : ℝ} (hd : 0 < δ) (hy : 0 ≤ Y)
    (hq : 0 < q) (hk : 0 < K) (ht : 0 < T) (hT : T ≤ δ+2*Y)
    (hX : δ*gap/(2*(δ+Y)) < X)
    (cap : K/q ≤ δ*gap/(2*(δ+Y)*(δ+2*Y))) : 0 < X/T-K/q := by
  rw [sub_pos,lt_div_iff₀ ht]
  have h := mul_le_mul_of_nonneg_left hT (div_pos hk hq).le
  rw [← div_div] at cap
  exact h.trans_lt (((le_div_iff₀ (by positivity : 0 < δ+2*Y)).mp cap).trans_lt hX)

theorem projected_contacts {ι : Type} (lo hi x : ι → ℝ) (F : (ι → ℝ) → ι → ℝ)
    {Y : ℝ} (hy : 0 < Y) (width : ∀ i, lo i < hi i)
    (lower : ∀ i, x i = lo i → F x i < 0) (upper : ∀ i, x i = hi i → 0 < F x i)
    (fixed : ∀ i, x i = max (lo i) (min (hi i) (x i-Y*F x i))) :
    ∀ i, x i ∈ Ioo (lo i) (hi i) ∧ F x i = 0 := by
  intro i
  have e := fixed i
  have w := width i
  have l : lo i < x i := by
    by_contra! h
    have a := lower i (le_antisymm h (e.symm ▸ le_max_left _ _))
    have b := mul_neg_of_pos_of_neg hy a
    have c : lo i ≤ x i := (le_max_left _ _).trans_eq e.symm
    exact (not_lt.mpr h) ((lt_min w (by linarith)).trans_le ((le_max_right _ _).trans_eq e.symm))
  have u : x i < hi i := by
    by_contra! h
    have a := upper i (le_antisymm (e.trans_le (max_le w.le (min_le_left _ _))) h)
    have b := mul_pos hy a
    exact lt_irrefl _ (e.trans_lt (max_lt l (lt_of_le_of_lt (min_le_right _ _) (by linarith))))
  have hmin : lo i < min (hi i) (x i-Y*F x i) := by
    by_contra! h
    exact (not_le.mpr l) (e.trans_le (max_le le_rfl h))
  rw [max_eq_right hmin.le] at e
  have hsub : x i-Y*F x i < hi i := by
    apply lt_of_not_ge; intro h
    rw [min_eq_left h] at e
    exact u.ne e
  rw [min_eq_right hsub.le] at e
  exact ⟨⟨l,u⟩,(mul_eq_zero.mp (show Y*F x i = 0 by linarith)).resolve_left hy.ne'⟩

-- Smooth common-time energy estimate, without assuming the terminal inequality.
theorem anchor {T B : ℝ} (ht : 0 ≤ T) (hb : 0 < B)
    (D N E d loss : ℝ → ℝ) (initial : E 0 = 0)
    (energy : ∀ t, E t = (D t ^ 2 - N t)/2)
    (der : ∀ t ∈ Icc 0 T, HasDerivAt E (d t) t)
    (growth : ∀ t ∈ Icc 0 T, loss t ≤ B*d t)
    (id : IntervalIntegrable d volume 0 T) (il : IntervalIntegrable loss volume 0 T) :
    N T + 2/B * (∫ t in (0:ℝ)..T, loss t) ≤ D T ^ 2 := by
  have m := intervalIntegral.integral_mono_on ht il (id.const_mul B) growth
  have k := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t h => der t (by rwa [uIcc_of_le ht] at h)) id
  rw [intervalIntegral.integral_const_mul,k,initial,energy] at m
  rw [← mul_le_mul_iff_of_pos_left hb]
  field_simp
  linarith

end GPC.III

namespace GPC.III

-- Compare the complementary-slackness inequalities at a positive allocation gap.
theorem rival_gap {x y gx gy W U h B : ℝ} (hx : y < x)
    (slope : gx < gy) (active : 0 ≤ gx) (cap : gx ≤ B) (hb : 0 < B)
    (time : 0 ≤ h) (hw : 0 ≤ W) (hu : 0 ≤ U)
    (buy : h*x ≤ W*gx) (sell : U*gy ≤ h*y) :
    h*(x-y)/B ≤ W-U := by
  have gap : U ≤ W := by
    by_contra! bad
    have inc := mul_lt_mul_of_pos_left slope (hw.trans_lt bad)
    linarith [mul_le_mul_of_nonneg_right bad.le active,mul_nonneg time (sub_pos.mpr hx).le]
  rw [div_le_iff₀ hb]
  linarith [mul_nonneg (sub_nonneg.mpr gap) (sub_nonneg.mpr cap),
    mul_le_mul_of_nonneg_left slope.le hu]

-- The integrating factor in Theorem 9.1, locally away from entry singularities.
theorem quadrature {P B : ℝ → ℝ} {a x L : ℝ} (dp : HasDerivAt P (L*P x) x)
    (nz : P x ≠ 0)
    (int : IntervalIntegrable (fun t => B t / P t) volume a x)
    (meas : StronglyMeasurableAtFilter (fun t => B t / P t) (nhds x) volume)
    (cont : ContinuousAt (fun t => B t / P t) x) :
    let W := fun y => P y * ∫ t in a..y, B t / P t
    HasDerivAt W (L*W x + B x) x := by
  intro W
  have diff := dp.mul (intervalIntegral.integral_hasDerivAt_right int meas cont)
  convert diff using 1
  unfold W
  field_simp
  ring

end GPC.III
