/- The order-theoretic certificate used for every nondistributivity witness. -/
namespace LatinCuts
variable {α : Type} (le : α → α → Prop)
def Upper (A : α → Prop) (u : α) := ∀ x, A x → le x u
def ClosedHull (A : α → Prop) (x : α) := ∀ u, Upper le A u → le x u
def Meet (A B : α → Prop) (x : α) := A x ∧ B x
def Join (A B : α → Prop) := ClosedHull le (fun x => A x ∨ B x)

/-- A common upper bound w of the two intersections separates the right side
    from a point of the left side and therefore refutes distributivity. -/
theorem witness (A B C : α → Prop) (x w : α)
    (hx : A x) (hjoin : Join le B C x) (hsep : ¬ le x w)
    (hu : ∀ t, Meet A B t ∨ Meet A C t → le t w) :
    Meet A (Join le B C) ≠ Join le (Meet A B) (Meet A C) := by
  intro eq
  have left : Meet A (Join le B C) x := ⟨hx, hjoin⟩
  rw [eq] at left
  exact hsep (left w hu)
#print axioms witness
end LatinCuts
