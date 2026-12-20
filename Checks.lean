import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- Deterministic steps only. Coefficients in the algebraic identities are rational. -/
namespace BinaryAudit

-- Two cuts with every edge directed from the first part to the second are nested.
theorem cuts_nested {α : Type} (arc : α → α → Prop)
    (asym : ∀ x y, arc x y → ¬ arc y x)
    (s t : α → Prop) (hs : ∀ x y, s x → ¬ s y → arc x y)
    (ht : ∀ x y, t x → ¬ t y → arc x y) :
    (∀ x, s x → t x) ∨ (∀ x, t x → s x) := by
  classical
  by_cases h : ∀ x, s x → t x
  · exact Or.inl h
  right
  intro y hy
  by_contra hys
  apply h
  intro x hx
  by_contra hxt
  exact asym x y (hs x y hx hys) (ht y x hy hxt)

-- A is the product of target-colour probabilities on an overlap.
theorem cancel_tilt (A p : ℚ) (m : ℕ) (hA : A ≠ 0) (hp : p ≠ 0) :
    4^m * (A / (4*p)^m) / A = 1 / p^m := by
  rw [mul_pow]
  field_simp

theorem orbit_exponent (d l u v : ℚ) :
    (2*d-1)*l - d^2 + (d-l+u)*(d-l+v) =
      l*(l-1) + (d-l)*(u+v) + u*v := by ring

theorem near_full (k j : ℚ) :
    (k-j)*(k-j-1)/2 - k*(k-1)/2 + j*(k-1)/2 = -j*(k-j)/2 := by ring

#print axioms cuts_nested
#print axioms cancel_tilt
#print axioms orbit_exponent
#print axioms near_full
end BinaryAudit
