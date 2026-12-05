### V1-01 (FIND)

Outline 1.5.7, Step 7, the period.

Ω = exp(γ − Re (L'/L)(1, χ_d)) · 2π / rd_E, where rd_E = |disc(E)|^{1/[E:Q]} is the root discriminant of E.

### V1-02 (FIND)

Outline 1.5.7, Step 6, "In the proof"; Step 12, "Divisibility".

At a prime p inert in K, the divisibility guaranteed at a residue τ for derivatives of order y is the sum, over odd h ≥ 1, of the ramps (y/p^h − κ(−p^h τ))₊, where κ(σ) is the order assigned to the residue σ.

### V1-03 (PAIR)

Outline 1.5.7, Step 8, "Single lifts, Hecke operators and L-values".

For the auxiliary one-step lift, Z_j(η)·Δ_j(η) = C_j·(Γ_j(η)/Γ_j(1))^D, with C_j ≠ 0 independent of η and Γ_j an explicit product of squared absolute values of partial Hecke L-values of E together with powers of the cardinalities of residue fields.

Given declaration: `Data.heckeValueProd` — `src/New/Rows/Separation.lean`, line 63.

### V1-04 (FIND)

Outline 1.5.7, Step 9, inequality (M).

m · rem ≤ f · a · (log b)^5.

### V1-05 (PAIR)

Outline 1.5.7, Step 12, Theorem A.

(a) The integral ramified source forms φ with ‖Θ₁(g𝔭φ)‖²_σ ≤ exp(h_main − m·rem + fa(log b)^4) for all g ∈ G and all σ span S. (b) For a finite T ⊂ G, every family of target forms taken from ⋃_{g∈T} g𝔭(S_Z) has index at most |T|·dim S·2fa(log b)³.

Given declaration: `Data.short_forms` — `src/New/Endgame/ShortAndEnough.lean`, line 138.

### V1-06 (FIND)

Outline 1.5.7, Step 8, "The vectors v_i", inner product.

The positive definite integral matrix C that gives the squared length of a coefficient vector, and the matrix F of Gaussian pairings of the basis polynomials, satisfy C·F = h_hook · I for a hook number h_hook.

### V1-07 (FIND)

Outline 1.5.7, Step 8, "How large D and n are".

D ≤ |G| · deg · mass(E, r), where D is the dimension of the space of target forms, deg the dimension of the representation at the infinite places, and mass(E, r) the mass of the genus of O_E^r.

### V1-08 (PAIR)

Outline 1.5.7, Step 13, Theorem B.

D > 0, and there is T ⊂ G with |T|·dim S ≤ 5D log(1 + 2b²) such that the images g𝔭(S), g ∈ T, together span a subspace of dimension at least (1 − 4/b²)D.

Given declaration: `exists_few_translates` — `src/New/Heights/OneDeterminant.lean`, line 97.

### V1-09 (PAIR)

Outline 1.5.7, Step 8, end of "Stage three".

The chain of theta lifts commutes with the action of the finite group G.

Given declaration: `Data.iota_principalRep` — `src/New/Seesaw/GradingsOfY.lean`, line 154.

### V1-10 (FIND)

Outline 1.5.7, Step 12, the choice of N.

The auxiliary prime N is chosen in a one-sided window of width about √(log b) above λ = m·log κ̄ + (m − 1)G₀ − (15/2)·log b, where log κ̄ is the mean of log κ(σ) over all residues σ and G₀ = log(M·rd_E/2π).

### V1-11 (PAIR)

Outline 1.5.7, Step 8, "Exchange identities".

For each comparison space W_j, 1 ≤ j ≤ m, which differs from Y₀ only in its signs, the space of good forms on W_j has the same dimension D as the space of target forms.

Given declaration: `finrank_rows_eq_finrank_goodForms` — `src/New/Trace/GoodFormTransfer.lean`, line 116.

### V1-12 (PAIR)

Outline 1.5.7, Step 14, "Completing to a basis".

The target space is spanned by forms whose untwisted lifts have squared length at most exp(2x₁²b²) at every conjugate and whose twisted lifts become integral after multiplication by a controlled nonzero number γ(ξ).

Given declaration: `Data.crude_rows` — `src/New/Exchange/CrudeRows.lean`, line 191.

### V1-13 (FIND)

Outline 1.5.7, Step 14, "The choice of twists".

For each prime ℓ and each embedding ι into an algebraic closure of Q_ℓ there is a family of m-fold twists of conductor prime to ℓ whose denominators are small and whose ratios of L-values have height at most x₁; the twist may depend on ι.

### V1-14 (FIND)

Outline 1.5.7, Step 6, same paragraph.

The modulus has the form q = Q·3^c·2^s with c ≥ 5 and s large, where Q is the base modulus.

### V1-15 (FIND)

Outline 1.5.7, Step 6, "What is required of q and d".

Every prime that divides the modulus q splits in the imaginary quadratic field K = Q(√−d).

### V1-16 (FIND)

Outline 1.5.7, Step 9, Theorem (C).

If n ≥ (1 − 4/b²)D independent target forms have index at most δ and covolume at most c, then D(h − 3fa(log b)^4) ≤ c + 2δ.

### V1-17 (PAIR)

Outline 1.5.7, Step 6, normal form.

At each inert prime p, θ(ϖz) = W(z)·exp((ϖ^{p+1}/p)·Ξ(z)), with W and Ξ power series with p-integral coefficients and ϖ a rescaling number.

Given declaration: `CMLattice.exists_formal_parameter` — `src/New/Curve/FormalParameter.lean`, line 132.

### V1-18 (FIND)

Outline 1.5.7, Step 6, the theta function.

√−d · θ''(0) is an algebraic integer, where θ is the normalized CM theta function of Step 6.

### V1-19 (FIND)

Outline 1.5.7, Step 11, the seesaw identity.

For every twist ξ and every source form φ that is ramified at N, Θ_ξ(𝒫φ) = c_ss · ℒ_ξ φ, with a constant c_ss ≠ 0 that depends neither on ξ nor on φ.

### V1-20 (FIND)

Outline 1.5.7, Step 12, "Short source forms".

There are integral source forms that span S and whose values have squared length at most e^{E₀} at every conjugate, where E₀ = fa(log b)³.

### V1-21 (FIND)

Outline 1.5.7, Step 6, the theta function.

The lattice Λ and the point t₀ are scaled together so that ℘''_Λ(t₀) = 2; here t₀ is a half-period of Λ such that neither ω₀t₀ nor ω̄₀t₀ lies in Λ, where ω₀ = (1 + √−d)/2.

### V1-22 (PAIR)

Outline 1.5.7, Step 8, "Why a Gram determinant".

The chain of lifts is injective on the target forms, for the untwisted chain and for every twist used.

Given declaration: `Data.auxLift_injective` — `src/New/Exchange/CharacterLiftNorm.lean`, line 147.

### V1-23 (PAIR)

Outline 1.5.7, Step 8, "Every conjugate".

An automorphism of C fixing K carries the Taylor series at 0 of the normalized CM theta function, and of its torsion translates, to the corresponding series on the conjugate CM lattice.

Given declaration: `exists_taylorVia_twistedTranslate_theta` — `src/Lib/CM/MainTheorem/ConjugateCurve.lean`, line 77.

### V1-24 (PAIR)

Outline 1.5.7, Step 12, the statement.

A derivative of order j is charged the size s_∞(j) = log j! + j·log(M/Ω).

Given declaration: `Data.mainAsk` — `src/New/Endgame/ShortAndEnough.lean`, line 36.

### V1-25 (PAIR)

Outline 1.5.7, Step 6, the theta function.

a₁² = 12℘_Λ(t₀) is an algebraic integer.

Given declaration: `CMLattice.naiveHeight_spec` — `src/Lib/CM/LocalHeight/IntegralParameter.lean`, line 160.

### V1-26 (FIND)

Outline 1.5.7, Step 8, "Stage three".

For 0 ≤ j < m the hermitian space Y_j, of rank r + jt, has exactly ⌊(m − j)/2⌋ negative squares: up to a change of basis its form is a positive identity matrix, plus ⌊(m − 1 − j)/2⌋ hyperbolic planes, plus one line of length −N when m − 1 − j is odd.

### V1-27 (FIND)

Outline 1.5.7, Step 8, "Stage three".

The last space Y_m of the chain of hermitian spaces is positive definite.
