# Left to Solve research notes | December 8, 2026

Reproducible partial results, prepared with AI assistance. These are research notes, not official Left to Solve submissions, credited solves, or peer-reviewed priority claims.

- [Random-cluster connectivity](#partial-results-on-random-cluster-connectivity): exact coefficient check for all theta blocks and for every simple graph through six vertices, with arbitrary positive edge weights. The general correlation conjecture remains open.
- [OEIS A245569](#a245569-verified-finite-range-and-a-density-bound): exact sieve through one million and a density-zero theorem for the squarefree values of C(2^n−1,n). The finiteness conjecture remains open.
- [9D simplex reproduction](#independent-check-of-the-9d-simplex-obstruction): independent exact-arithmetic check of the same obstruction as the Lean disproof linked in upstream PR #226041, using independently generated weights. This is not a competing proof submission.

Each folder gives the scope, primary sources, and a local replay command. No machine or account access is needed beyond running those scripts locally.

---

# Partial results on random-cluster connectivity

[Problem](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation) · [Çiçeksiz and Ravichandran, Conjecture 6.3](https://arxiv.org/html/2610.00549v1#S6)

For two terminal-pair events, let W_ij be the four unnormalized masses. The covariance numerator is W_11 W_00 - W_10 W_01. In base odds x_e=z_e/q each subgraph has weight, up to the same constant, q^(cycle rank) times the product of its open-edge odds.

**All theta blocks.** A theta block consists of three internally disjoint paths between two vertices. Retain those two and all distinct terminals; suppress every other degree-two vertex in a path. Each suppressed series arc has effective odds equal to the product of the original odds divided by the weight of all not-fully-open states. Partial arcs contain no cycle and cannot join their endpoints; replacing full arcs by edges preserves cycle rank. Thus there are at most six vertices and seven edges, including parallel paths. Permutations of the paths allow their lengths to be sorted. Every degree-two vertex is a terminal. Identical events give a nonnegative variance; terminal coincidence inside one pair makes it certain. Remaining distinct unordered pair combinations, including shared endpoints and arbitrary nonadjacent positions, number 60 across 11 possible length tuples (one tuple has no distinct event pairs).

The checker forms the determinant coefficient-by-coefficient in q and independent arc odds. A term from subgraphs S and T has exponent of each odds determined by S∪T and S∩T, and exponent of q equal to their summed cycle ranks. The determinant has nonnegative integer coefficients for all 60 cases. Two ways of organizing the enumeration, direct cell products and the occurrence-vector/submask method, agreed. This proves the inequality for all positive odds and all q>0 on arbitrary theta subdivisions. It extends through cut vertices to graphs whose blocks are bridges, cycles, or thetas: the block factors are independent, and pair connectivity is the conjunction of the required endpoints being connected in each block. For a cycle with disjoint crossing terminal pairs, the four consecutive arc odds a,b,c,d give W11=e3+q*e4, W10=ab+cd, W01=bc+da, W00=1+e1+ac+bd, where e_i are elementary symmetric polynomials. All four monomials of W10*W01 occur in e3*e1. For noncrossing terminal pairs (or a shared endpoint), the events are A=a OR (b AND g) and B=b OR (a AND g), with g a gap path (or both gap paths). Write x,z,w for their independent all-open probabilities before the factor q on the all-open state. The unnormalized determinant is w(1-x)(1-z)[x+z-xz+(q-w)xz], nonnegative because x+z-xz >= xz and q-w > -1. For two coincident events the covariance is their variance; a certain event gives zero.

Run `python lts_theta_covariance.py`: 14,088 touched odds-exponent groups, of which 10,200 are nonzero polynomials in q; no negative q coefficients. The included negative control uses edge-open (not connectivity) events on a triangle and obtains the anticipated determinant -2+2q at unit base odds.

**Every simple graph on at most six vertices.** Analyze K6 for the two terminal orbit types (disjoint pairs or one shared endpoint). For any chosen odds-exponent vector, fix doubly occurring edges in both configurations and enumerate all splits of singly occurring edges. Add [11,00] and subtract [10,01] at the correct q power. Every coefficient of K6 is nonnegative (disjoint: 1,980,499 touched and 1,565,936 nonzero exponent groups; shared: 2,776,119 touched and 2,625,402 nonzero). Set missing-edge odds to zero and pad with isolated vertices to get every smaller simple graph. This is stronger than a finite parameter scan. Run `cc -O3 lts_k_complete.c -o lts_k_complete && ./lts_k_complete 6`. Counts are per odds-exponent group, not total q coefficients.

This is not the general theorem, a Lean verification, or a priority claim. The paper mentions other coefficient examples; do an exact literature and GitHub check before reporting any originality. Next structural step: contract edges common to both subgraphs in a coefficient. This factors out the square of the common cycle-rank power, reduces the remaining edges to red/blue splits of a single multigraph, and can identify terminals. Seek an injection preserving the sum of red and blue cycle ranks between negative and positive cells. No public submission.

---

# A245569: verified finite range and a density bound

[OEIS entry](https://oeis.org/A245569) · [LTS conjecture](https://lefttosolve.com/p/oeis-a245569) · [Existing reduction PR and reported 50,000-term kernel check](https://github.com/lefttosolve2/open-math-agents/pull/163089)

The conjecture asks whether only finitely many n give a squarefree binomial coefficient C(2^n - 1,n). The exact independent modular sieve for 0 <= n <= 1,000,000 found exactly the 16 known values, all <= 57. Each rejection has two exact p-adic borrow indices for the same prime; the remaining 16 are checked by factoring each numerator and denominator factor separately. Runtime was approximately four seconds in the recorded check. This does not settle finiteness and is not Lean-checked. The open upstream reduction has related Kummer/LTE lemmas we should reuse with credit if appropriate, not duplicate.

Run: `python lts_a245569_sieve.py 1000000` (SymPy for the short positive-case factor checks; sieve uses only the Python standard library).

### Partial analytic result: density zero, not finiteness

Kummer gives one unit of the 3-adic valuation whenever n mod 3^j exceeds (2^n - 1) mod 3^j. Fix a residue r in [0, 2*3^s), controlling n's parity and its first s ternary digits. The nine child residues mod 2*3^(s+2) are n = r + 2*3^s (u+3v), with u,v = 0,1,2. Cubing induction, starting at 4, gives 4^(3^s) = 1 + 3^(s+1) modulo 3^(s+2). Therefore 2^n - 1 = 2^r - 1 + 2^r*u*3^(s+1) modulo 3^(s+2); the upper digit of 2^n - 1 cycles over 0,1,2 with u and is unchanged by v. For each fixed u, varying v cycles the upper digit of n. Exactly three of the nine choices have strictly larger upper digit for n (two, one, zero according to the upper digit of 2^n - 1). Mark those; they give a borrow at j=s+2. Other choices can give additional borrows, which we ignore.

Iterating for s=0,2,...,2K-2, a surviving n can have at most one marked branch, hence at most 2*(6^K + 3K*6^(K-1)) residues mod 2*9^K. For 9^K <= X < 9^(K+1), each residue occurs at most five times on [0,X]. The number of admissible n up to X is O(log X * X^(log_9 6)), with exponent about 0.8155. A sparse infinite set could still satisfy this bound. No priority claim is made.

### Sharper one-digit accounting

At a node fixing n modulo 2*3^j, the current digit m_j of m=2^n-1 is fixed. Choosing one of the three next digits of n permutes the next m digit, by the same congruence. Give state m_j a weight of 20, 36, or 45 for digits 0, 1, 2 respectively. A child is marked if the chosen current n digit is strictly larger than m_j. The unmarked children number 1, 2, or 3, with total next-state weight at most 45, 81, or 101, each at most 9/4 times the parent's weight. The marked children have weight at most 81, 45, or 0, uniformly at most 81/20 times the parent's weight. Both parity roots have total weight 56 and every leaf weight is at least 20. Following k single-digit steps with at most one mark gives at most (56/20)*(9/4)^k*(1+9k/5) admissible residues modulo 2*3^k, by summing the zero-mark path and one choice of marked step. Consequently the density bound improves to O(log X * X^(log_3(9/4))), with exponent about 0.7381. The exponent is below one, not a proof of finiteness. [Related primary literature on a different binomial sequence](https://arxiv.org/abs/2601.09510).

A real limitation: for n=3^a, all 3-adic borrows vanish. The congruence above gives 4^(3^a)≡1 mod 3^(a+1), and 2^(3^a)≡−1 mod 3 implies 2^(3^a)≡−1 mod 3^(a+1) by factoring the difference of squares. Then m mod 3^(a+1)=3^(a+1)−2≥n, also valid at a=0. Earlier n remainders are zero and later m remainders are nondecreasing. Any finiteness argument must use more than this one prime.

### Optimized weights and arbitrary valuation cap

For the same base-3 state, use weights (1/lambda, 1/(lambda-1), 1), where lambda is the largest root of lambda^3 - 2lambda^2 - lambda + 1 = 0 (~2.24698). Unmarked children have total weight at most lambda times their parent; marked children at most C=lambda^2/(lambda-1). The former follows since their next m-digits are distinct, and take at most one, two, or all three of the largest weights. Thus the count of n<=X with 3-adic valuation at most a fixed r is O(X^(log_3 lambda)*(log X)^r). The exponent is about 0.736918. Integer weights [445,802,1000] and factor 200/89 (89 times sum of child weights <= 200 times parent weight for unmarked) give a Lean-friendly variant. No finite-set conclusion. A state-only analysis is sharp for arbitrary affine digit maps: slope 1 and intercepts +1/2 in state 0 and -1/2 in states 1 or 2 preserve the extremal child matrix, so improving it requires the actual exponentiation residues.

---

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
