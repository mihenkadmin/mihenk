### Statement 1

Text A:
$\forall s\in\mathbb C:\ \zeta(s)=0,\ s\notin\{-2,-4,-6,\dots\},\ s\ne1\ \Rightarrow\ \mathrm{Re}\,s=\tfrac12$. Here $\zeta$ (riemannZeta) is a function on all of $\mathbb C$: holomorphic on $\mathbb C\setminus\{1\}$, equal to $\sum_{n\ge1}n^{-s}$ for $\mathrm{Re}\,s>1$, with $\zeta(-2(n+1))=0$, and with the value $\zeta(1)=(\gamma-\log4\pi)/2$.

Text B:
T1 — Riemann Hypothesis (Riemann Hipotezi)
Mathematical statement:

The Riemann zeta function has the property that every zero, except for its trivial zeros and the exceptional point \(s=1\), has real part equal to \(1/2\).

More precisely:

Conditions and quantifiers, one by one:
1. For every complex number \(s\).
2. Assume that the Riemann zeta function vanishes at \(s\):
   \[
   \zeta(s)=0.
   \]
3. Assume that there is no natural number \(n\) such that
   \[
   s=-2(n+1).
   \]
   In other words, \(s\) is not one of the negative even integers \(-2,-4,-6,\ldots\).
4. Assume that
   \[
   s\neq 1.
   \]
5. Then the real part of \(s\) must be
   \[
   \operatorname{Re}(s)=\frac12.
   \]
Uncertainties:
- None about the logical structure.
- The definition explicitly uses the function riemannZeta, defined as the even Hurwitz zeta function with parameter zero.

### Statement 2

Text A:
$\forall s\in\mathbb C:\ \zeta(s)=0,\ s\notin\{-2,-4,-6,\dots\},\ s\ne1\ \Rightarrow\ \mathrm{Re}\,s=\tfrac12$. Here $\zeta$ (riemannZeta) is a function on all of $\mathbb C$: holomorphic on $\mathbb C\setminus\{1\}$, equal to $\sum_{n\ge1}n^{-s}$ for $\mathrm{Re}\,s>1$, with $\zeta(-2(n+1))=0$, and with the value $\zeta(1)=(\gamma-\log4\pi)/2$.

Text B:
T2 — Statement S2
Mathematical statement:

Every zero of the Riemann zeta function that is neither a trivial zero nor located at \(s=1\) has real part equal to \(1/2\).

Conditions and quantifiers, one by one:
1. For every complex number \(s\).
2. Assume:
   \[
   \operatorname{riemannZeta}(s)=0.
   \]
3. Assume there does not exist a natural number \(n\) such that:
   \[
   s=-2(n+1).
   \]
4. Assume:
   \[
   s\neq 1.
   \]
5. Then:
   \[
   \operatorname{Re}(s)=\frac12.
   \]
Uncertainties:
- None about the logical meaning.
- S2 is logically identical to the Riemann Hypothesis definition supplied for T1.

### Statement 3

Text A:
For every $N\ge1$ and every Dirichlet character $\chi$ mod $N$ (a multiplicative map $\mathbb Z/N\to\mathbb C$ that is $0$ on non-units): $L(s,\chi)\ne0$ for $\mathrm{Re}\,s>\tfrac12$, unless $\chi=1$ and $s=1$. Here $L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$ for $\mathrm{Re}\,s>1$, continued holomorphically to $\mathbb C$ (except $s=1$ for $\chi=1$).

Text B:
T3 — Statement S3
Mathematical statement:

For every positive integer level \(N\), every complex-valued Dirichlet character \(\chi\) of level \(N\), and every complex number \(s\), if the real part of \(s\) is greater than \(1/2\), and either the character is not the principal character or \(s\) is not equal to \(1\), then the Dirichlet \(L\)-function associated with \(\chi\) does not vanish at \(s\).

Conditions and quantifiers, one by one:
1. For every natural number \(N\).
2. \(N\) is required to be nonzero (the [NeZero N] assumption).
3. For every Dirichlet character
   \[
   \chi:(\mathbb Z/N\mathbb Z)\longrightarrow\mathbb C.
   \]
4. For every complex number \(s\).
5. Assume:
   \[
   \operatorname{Re}(s)>\frac12.
   \]
6. Assume at least one of the following is true:
   - \(\chi\neq 1\): the character is not the character denoted by \(1\).
   - \(s\neq 1\): the complex number is not equal to \(1\).
7. Then:
   \[
   L(\chi,s)\neq 0.
   \]
Uncertainties:
- The symbol \(1\) in the character comparison denotes the multiplicative identity character, conventionally the principal or trivial Dirichlet character.
- The condition is an inclusive logical OR: either condition may hold, or both may hold.
- The statement does not require \(\chi\) to be primitive.
- The supplied definitions identify the Dirichlet \(L\)-function as a meromorphic continuation of the corresponding Dirichlet series.

### Statement 4

Text A:
For every $N\ge1$ and every Dirichlet character $\chi$ mod $N$ (a multiplicative map $\mathbb Z/N\to\mathbb C$ that is $0$ on non-units): every zero of $L(s,\chi)$ with $0<\mathrm{Re}\,s<1$ has $\mathrm{Re}\,s=\tfrac12$. Here $L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$ for $\mathrm{Re}\,s>1$, continued holomorphically to $\mathbb C$ (except $s=1$ for $\chi=1$).

Text B:
T4 — Statement S4
Mathematical statement:

For every positive integer level \(N\), every complex-valued Dirichlet character \(\chi\) of level \(N\), and every complex number \(s\), if the real part of \(s\) lies strictly between \(0\) and \(1\), and the associated Dirichlet \(L\)-function vanishes at \(s\), then the real part of \(s\) must equal \(1/2\).

Conditions and quantifiers, one by one:
1. For every natural number \(N\).
2. \(N\) must be nonzero.
3. For every Dirichlet character
   \[
   \chi:(\mathbb Z/N\mathbb Z)\longrightarrow\mathbb C.
   \]
4. For every complex number \(s\).
5. Assume:
   \[
   \operatorname{Re}(s)>0.
   \]
6. Assume:
   \[
   \operatorname{Re}(s)<1.
   \]
7. Assume:
   \[
   L(\chi,s)=0.
   \]
8. Then:
   \[
   \operatorname{Re}(s)=\frac12.
   \]
Uncertainties:
- No uncertainty about the logical structure.
- There is no primitivity condition on \(\chi\).
- The statement concerns zeros strictly inside the critical strip, meaning \(0<\operatorname{Re}(s)<1\).

### Statement 5

Text A:
For every $N\ge1$ and every Dirichlet character $\chi$ mod $N$ (a multiplicative map $\mathbb Z/N\to\mathbb C$ that is $0$ on non-units): for primitive $\chi$ (conductor $=N$), every zero of $L(s,\chi)$ with $0<\mathrm{Re}\,s<1$ has $\mathrm{Re}\,s=\tfrac12$. Here $L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$ for $\mathrm{Re}\,s>1$, continued holomorphically to $\mathbb C$ (except $s=1$ for $\chi=1$).

Text B:
T5 — Statement S5
Mathematical statement:

For every positive integer level \(N\), every primitive complex-valued Dirichlet character \(\chi\) of level \(N\), and every complex number \(s\), if the real part of \(s\) lies strictly between \(0\) and \(1\), and the associated Dirichlet \(L\)-function vanishes at \(s\), then the real part of \(s\) must equal \(1/2\).

Conditions and quantifiers, one by one:
1. For every natural number \(N\).
2. \(N\) must be nonzero.
3. For every Dirichlet character
   \[
   \chi:(\mathbb Z/N\mathbb Z)\longrightarrow\mathbb C.
   \]
4. Assume that \(\chi\) is primitive:
   \[
   \operatorname{conductor}(\chi)=N.
   \]
5. For every complex number \(s\).
6. Assume:
   \[
   \operatorname{Re}(s)>0.
   \]
7. Assume:
   \[
   \operatorname{Re}(s)<1.
   \]
8. Assume:
   \[
   L(\chi,s)=0.
   \]
9. Then:
   \[
   \operatorname{Re}(s)=\frac12.
   \]
Uncertainties:
- The supplied definition says that a character is primitive precisely when its level equals its conductor.
- The conductor is defined as the infimum of the set of levels through which the character factors.
- The supplied excerpt does not establish additional properties of the conductor, such as whether that infimum is always attained. The formal condition itself is unambiguous.
