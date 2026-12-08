# Independent check of the 9D simplex obstruction

[Problem](https://lefttosolve.com/physics/p/monostable-homogeneous-simplex-dimension-nine) · [Verification contract](https://lefttosolve.com/physics/verify) · [Foundational rooted-tree approach](https://www.cccg.ca/proceedings/1999/c09.pdf) · [Competing Lean disproof, not yet accepted](https://github.com/lefttosolve2/open-math-agents/pull/226041)

Separate solvers independently reached a no-go conclusion. This packet is our independent exact-arithmetic check, not the first solution, an accepted LTS result, or a Lean proof. The other author reported a compiled Lean disproof on December 8; LTS still needs to accept a formal statement before it can accept the proof under its contract. Do not submit a duplicate.

Center the simplex. The affine barycentric coordinates have gradients g_i and constant term 1/10, with sum g_i = 0. For facet i the projection has barycentric coordinate (1 - (g_i · g_j)/(g_i · g_i))/10 in position j. Thus if facet i isn't stable under the strict interior definition, there is a witness j with g_i · g_j >= g_i · g_i. The gradients at different vertices' coordinates cannot be equal (evaluate the corresponding affine coordinates at those vertices). Cauchy–Schwarz then gives strictly increasing norms along every witness edge, even for a projection on the boundary. If the simplex had one stable facet, each other facet could choose a parent, and all parent paths would end at that unique root.

For each of the 719 unlabeled rooted trees on ten vertices, center the gradients by writing g = T X, where T is the 10-by-9 matrix whose first nine rows are the identity and whose last row is all minus ones. The parent-edge matrix
B_i = T^T (2 e_i e_i^T - e_i e_p^T - e_p e_i^T) T
has tr(X^T B_i X) <= 0 for a valid witness. Nonnegative integer weights yield a positive definite sum B for each shape. Then tr(X^T B X) > 0 because X is not zero, a contradiction. Tree permutations preserve dot products and the centering condition.

`lts_simplex_d9.json` holds the weights. We independently generated the weights with an optimizer and verified them using exact integer elimination. The independent standard-library checker builds the rooted shapes by leaf addition, instead of grouping subtrees by size, eliminates the root coordinate instead of the last vertex, and validates exact Fraction Schur complements. A second run reproduced 719/719. An adversarial run rejected a missing tree, a duplicate tree, malformed roots, and zero, negative and boolean weights. Controls: d=8 checked 286/286; d=10 did not exclude 110 of 1,842 shapes, and an exact centered witness Gram matrix for the published double-spiral type gave one stable root and ten strict witness edges. [Dimension-ten primary reference](https://arxiv.org/abs/2103.13727).

Run: `python lts_verify_simplex.py 9 lts_simplex_d9.json` (standard library only).

The [December 3 preprint](https://arxiv.org/abs/2612.06550) models 3D monostable Platonic solids and doesn't settle the 9D homogeneous simplex. The rooted-tree decision method is not novel by itself.
