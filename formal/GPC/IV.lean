import GPC.Base

open Set Filter
open scoped Topology
noncomputable section
namespace GPC.IV

-- A strict positive zero-pulse margin is the correct comparison set.
theorem pulse_limit {M : ℝ → ℝ → ℝ} {θ x : ℝ} {sale : ℝ → ℝ}
    (glb : IsGLB {y | y ∈ Icc 0 θ ∧ 0 < M 0 y} x)
    (cont : ∀ y ∈ Icc 0 θ, ContinuousAt (fun e => M e y) 0)
    (worse : ∀ᶠ e in 𝓝[>] (0:ℝ), ∀ y ∈ Icc 0 θ, M e y < M 0 y)
    (first : ∀ᶠ e in 𝓝[>] (0:ℝ), ∀ y ∈ Icc 0 θ, 0 ≤ M e y →
      sale e ∈ Icc 0 θ ∧ 0 ≤ M e (sale e) ∧ sale e ≤ y) :
    Tendsto sale (𝓝[>] 0) (𝓝 x) := by
  have bound : ∀ b > x, ∀ᶠ e in 𝓝[>] (0:ℝ), x ≤ sale e ∧ sale e < b := by
    intro b hb
    obtain ⟨y, ⟨hy, hm⟩, _, hyb⟩ := glb.exists_between hb
    have pos := ((cont y hy).continuousWithinAt (s := Ioi 0)).eventually (lt_mem_nhds hm)
    filter_upwards [worse, first, pos] with e he hf hp
    obtain ⟨h1,h2,h3⟩ := hf y hy (le_of_lt hp)
    exact ⟨glb.1 (show sale e ∈ {y | y ∈ Icc 0 θ ∧ 0 < M 0 y} from
      ⟨h1, h2.trans_lt (he _ h1)⟩), h3.trans_lt hyb⟩
  exact tendsto_order.2 ⟨fun _ ha => (bound (x+1) (by linarith)).mono
    (fun _ h => ha.trans_le h.1), fun b hb => (bound b hb).mono (fun _ h => h.2)⟩

def margin (L p g θ e x : ℝ) :=
  L * (-(L-1)*p*θ/L + x*(p-g*e-g*x/2)) + (L-1)*(θ-x)*(p-g*(e+x))

theorem quadratic {L : ℝ} (h : 0 < L) (p g θ e x : ℝ) :
    margin L p g θ e x =
      -(L-1)*g*θ*e + (p-g*e-(L-1)*g*θ)*x + (L-2)*g/2*x^2 := by
  unfold margin
  field_simp
  ring

theorem finite_cure {L p g θ e : ℝ} (hl : 2 < L) (hg : 0 < g)
    (ht : 0 < θ) (he : 0 < e) :
    (∃ x ∈ Icc 0 θ, 0 ≤ margin L p g θ e x) ↔ e ≤ p/(L*g)-θ/2 := by
  have hl' : 0 < L := by linarith
  have endpt : 0 ≤ margin L p g θ e θ ↔ e ≤ p/(L*g)-θ/2 := by
    rw [quadratic hl', le_sub_iff_add_le, le_div_iff₀ (by positivity : 0 < L*g)]
    conv_rhs => rw [← mul_le_mul_iff_of_pos_right ht]
    constructor <;> intro h <;> linarith
  refine ⟨?_, fun h => ⟨θ, ⟨ht.le,le_rfl⟩, endpt.mpr h⟩⟩
  rintro ⟨x,⟨hx,hxt⟩,hm⟩
  apply endpt.mp
  rw [quadratic hl'] at hm ⊢
  have pos : 0 < (L-1)*g*θ*e := mul_pos (mul_pos (mul_pos (by linarith) hg) ht) he
  have hx' : 0 < x := hx.lt_of_ne (by rintro rfl; nlinarith)
  apply nonneg_of_mul_nonneg_right _ hx'
  have hc : 0 ≤ (L-2)*g/2*x*θ*(θ-x) :=
    mul_nonneg (mul_nonneg (mul_nonneg (div_nonneg (mul_nonneg (by linarith) hg.le) (by norm_num)) hx) ht.le) (sub_nonneg.mpr hxt)
  linarith [mul_nonneg ht.le hm, mul_nonneg pos.le (sub_nonneg.mpr hxt)]

-- Interior regime. x* is the first strictly positive-margin boundary.
theorem jump {L p g θ : ℝ} (hl : 2 < L) (hg : 0 < g)
    (lo : p < (L-1)*g*θ) (hi : L*g*θ < 2*p) :
    let x := 2*((L-1)*g*θ-p)/((L-2)*g)
    x ∈ Ioo 0 θ ∧ IsGLB {y | y ∈ Icc 0 θ ∧ 0 < margin L p g θ 0 y} x := by
  intro x
  have hd : 0 < (L-2)*g := mul_pos (by linarith) hg
  have hx : 0 < x := div_pos (mul_pos (by norm_num) (sub_pos.mpr lo)) hd
  have hxt : x < θ := (div_lt_iff₀ hd).mpr (by linarith)
  have eq : ∀ y, margin L p g θ 0 y = ((L-2)*g)*y*(y-x)/2 := by
    intro y
    rw [quadratic (by linarith : 0 < L)]
    unfold x
    have : 0 < L-2 := by linarith
    field_simp
    ring
  refine ⟨⟨hx,hxt⟩, ?_, ?_⟩
  · rintro y ⟨hy,h⟩
    rw [eq] at h
    by_contra! hlt
    exact (not_lt_of_ge (div_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (mul_nonneg hd.le hy.1) (sub_nonpos.mpr hlt.le))
      (by norm_num))) h
  · intro b hb
    by_contra! h
    obtain ⟨y,h1,h2⟩ := exists_between (lt_min h hxt)
    have hy := hx.trans h1
    have hpos : 0 < margin L p g θ 0 y := by
      rw [eq]
      exact div_pos (mul_pos (mul_pos hd hy) (sub_pos.mpr h1)) (by norm_num)
    exact (not_le.mpr (lt_min_iff.mp h2).1) (hb (show y ∈ {z | z ∈ Icc 0 θ ∧
      0 < margin L p g θ 0 z} from ⟨⟨hy.le,(lt_min_iff.mp h2).2.le⟩,hpos⟩))

end GPC.IV

namespace GPC.IV

theorem forced_limit {L p g θ : ℝ} (hl : 2 < L) (hg : 0 < g) (ht : 0 < θ)
    (lo : p < (L-1)*g*θ) (hi : L*g*θ < 2*p) {sale : ℝ → ℝ}
    (first : ∀ᶠ e in 𝓝[>] (0:ℝ), ∀ y ∈ Icc 0 θ, 0 ≤ margin L p g θ e y →
      sale e ∈ Icc 0 θ ∧ 0 ≤ margin L p g θ e (sale e) ∧ sale e ≤ y) :
    Tendsto sale (𝓝[>] 0) (𝓝 (2*((L-1)*g*θ-p)/((L-2)*g))) := by
  apply pulse_limit (jump hl hg lo hi).2 _ _ first
  · intro y _
    unfold margin
    fun_prop
  · filter_upwards [self_mem_nhdsWithin] with e he
    intro y hy
    have hep : 0 < e := he
    have h1 : 0 < L-1 := by linarith
    have h2 := mul_pos (mul_pos (mul_pos h1 hg) ht) hep
    rw [quadratic (by linarith : 0 < L), quadratic (by linarith : 0 < L)]
    linarith [mul_nonneg (mul_pos hg hep).le hy.1]

end GPC.IV

namespace GPC.IV

def cures (L p g θ e : ℝ) := {x | x ∈ Icc 0 θ ∧ 0 ≤ margin L p g θ e x}

theorem first_sale (L p g θ e : ℝ) (h : (cures L p g θ e).Nonempty) :
    IsLeast (cures L p g θ e) (sInf (cures L p g θ e)) := by
  have hc : Continuous (margin L p g θ e) := by unfold margin; fun_prop
  exact (isCompact_Icc.inter_right (isClosed_le continuous_const hc)).isLeast_sInf h

theorem discontinuity {L p g θ : ℝ} (hl : 2 < L) (hg : 0 < g) (ht : 0 < θ)
    (lo : p < (L-1)*g*θ) (hi : L*g*θ < 2*p) :
    let x := 2*((L-1)*g*θ-p)/((L-2)*g)
    x ∈ Ioo 0 θ ∧
    (∀ᶠ e in 𝓝[>] (0:ℝ), (cures L p g θ e).Nonempty) ∧
    Tendsto (fun e => sInf (cures L p g θ e)) (𝓝[>] 0) (𝓝 x) := by
  have bound : 0 < p/(L*g)-θ/2 := by
    have hL : 0 < L := by linarith
    rw [sub_pos,lt_div_iff₀ (by positivity : 0 < L*g)]
    linarith
  refine ⟨(jump hl hg lo hi).1,?_,forced_limit hl hg ht lo hi ?_⟩
  · filter_upwards [Ioc_mem_nhdsGT bound] with e he
    exact (finite_cure hl hg ht he.1).mpr he.2
  · apply Eventually.of_forall
    intro e y hy hm
    have least := first_sale L p g θ e ⟨y,hy,hm⟩
    exact ⟨least.1.1,least.1.2,least.2 (show y ∈ cures L p g θ e from ⟨hy,hm⟩)⟩

theorem no_cure {L p g θ e : ℝ} (hl : 2 < L) (hg : 0 < g) (ht : 0 < θ)
    (he : 0 < e) (hi : 2*p ≤ L*g*θ) : ¬ (cures L p g θ e).Nonempty := by
  intro h
  have hL : 0 < L := by linarith
  have h1 := (finite_cure hl hg ht he).mp h
  rw [le_sub_iff_add_le,le_div_iff₀ (by positivity : 0 < L*g)] at h1
  linarith [mul_pos he (mul_pos hL hg)]

end GPC.IV
