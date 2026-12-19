# Five inequalities for simultaneous maximal coupling on the four-cycle

**Attention Mathematics Research Institute (AMI) · AMI-011**

## Abstract

Given four probability laws on a common finite alphabet, when can all adjacent pairs of a joint law be maximally coupled? We give five necessary and sufficient inequalities for the four-cycle. They take a number of arithmetic operations linear in the alphabet size, and none of the five can be deleted from this system. The constructive proof preserves a common denominator of the input probabilities. We also give two exactly solvable four-cycle families and an explicit instance where the maximum-gap lower bound 6/5 is below the exact common multiplier 11/9.

## 1. Criterion

Let $p_{vi}$ be the probability of label $i$ at vertex $v\in\mathbb Z/4\mathbb Z$. A pair is maximal exactly when its agreement mass on every label is the smaller of the two unary masses for that label. We impose this only on the four cycle edges, not on either diagonal.

Set $[x]_+=\max(x,0)$, $f_i=\min_v p_{vi}$, $b_{vi}=p_{vi}-f_i$, and $W=1-\sum_i f_i$. In the notation below, capitals denote sums over all labels:
$$
e_{vi}=\min(b_{vi},b_{v+1,i}),\quad
\ell_{vi}=[e_{v-1,i}+e_{vi}-b_{vi}]_+,
$$
$$
u_{vi}=\min(e_{v-1,i},e_{vi}),\qquad
s_{vi}=[b_{vi}-\max(b_{v-1,i},b_{v+1,i})]_+.
$$
**Theorem.** A simultaneous maximal coupling exists if and only if
$$
\sum_v E_v\le 2W,\qquad L_v\le S_{v+2}\quad (v\in\mathbb Z/4\mathbb Z).
$$

## 2. Necessity

Take a feasible joint law and remove its actual constant words, with masses $h_i\le f_i$. Temporarily compute the quantities above after removing $h_i$ rather than $f_i$. Edge agreement still attains each residual label minimum, and no remaining outcome agrees on more than two edges, since three matching edges would force a constant word. Consequently $\sum_v E_v\le 2W$ in these residual quantities.

At vertex $v$, the two incident agreements with label $i$ overlap in mass at least $\ell_{vi}$ by the union bound. Such an overlap is a triple centered at $v$, with all three vertices taking label $i$. Because the outcome is not constant, the opposite vertex disagrees with both of its neighbors. At any vertex the mass of this isolated event with a given label is at most $s_{vi}$: the union of its two incident agreement events has mass at least the larger of their masses. Summing gives $L_v\le S_{v+2}$.

Replace $h_i$ by $f_i$ in the residual quantities. If $z=\sum_i(f_i-h_i)$, this subtracts $z$ from $W$ and each $E_v$. It leaves $S_v$ unchanged and weakly decreases $L_v$, because the argument of each positive part decreases by $f_i-h_i$. Thus the five inequalities remain valid. This argument does not assume the original coupling contained the full common mass $f_i$.

## 3. Constructive sufficiency

The quantities now use $f_i$. If $W=0$, use only constant words. Otherwise choose triple masses $T_v\in[L_v,U_v]$ such that $T_v-T_{v+2}\ge a_v$, where $a_v=E_{v-1}+E_v-W$. For each opposite pair, allowable differences form the intersection
$$
[L_v-U_{v+2},U_v-L_{v+2}]\cap[a_v,-a_{v+2}].
$$
Indeed $\ell_{vi}\le u_{vi}$, $a_v=U_v-S_v$ (subtract the larger incident minimum from each $b_{vi}$), and $a_v+a_{v+2}\le0$. The remaining endpoint comparisons are exactly the two opposite inequalities in the theorem. Thus both intersections are nonempty.

Split $T_v$ into label masses $t_{vi}\in[\ell_{vi},u_{vi}]$. For an edge $v,v+1$, at least one of the two triple upper bounds is zero for each label, since every label has a zero residual mass somewhere. Each bound is at most $e_{vi}$; hence the residual edge reservation $P_{vi}=e_{vi}-t_{vi}-t_{v+1,i}$ is nonnegative. Write $P_v=\sum_i P_{vi}$.

Use disjoint blocks of time for the four types of triples, totaling $\sum_v T_v$. On a separate block of size $\max(P_0,P_2)$, schedule opposite edges 0 and 2, overlapping them as far as possible and using their respective reservations by label. Repeat for edges 1 and 3. Opposite edges have disjoint endpoints. The total length is
$$
\sum_v T_v+\max(P_0,P_2)+\max(P_1,P_3)
=\max_v(E_{v-1}+E_v-T_v+T_{v+2})\le W.
$$
The equality follows by choosing one edge from each maximum: each possible selection is an adjacent pair, so substitution of the definition of $P_v$ gives the displayed four terms.

At each vertex $v$ and label $i$, the reserved mass is $e_{v-1,i}+e_{vi}-t_{vi}\le b_{vi}$ by the lower endpoint for $t_{vi}$. Fill the free slots at each vertex separately, with any partition having the prescribed residual label masses. Each edge-label match has already been scheduled to its unary upper bound, so the fills cannot increase it on any set of positive measure. Add constant words with masses $f_i$. The resulting law is maximal on every cycle edge.

## 4. Irredundancy, integrality, and complexity

The following arrays are in cycle order; each column has a zero so $f_i=0$. For rows $(3,2,0,2)$, $(2,3,2,0)$, $(0,2,3,2)$, $(2,0,2,3)$ divided by $7$, we have $E=(4,4,4,4)/7$ and $L=S=(1,1,1,1)/7$. Exactly the total-edge test fails.

For rows $(0,0,1,1)$, $(0,1,0,1)$, $(1,1,0,0)$, $(1,0,0,1)$ divided by $2$, we have $E=(1,1,1,1)/2$ and $L=S=(1,0,0,0)/2$. Exactly $L_0\le S_2$ fails. Cyclic rotation isolates each remaining inequality. This proves irredundancy of this system, not a lower bound for other formulations.

If the input masses are multiples of $1/N$, scale by $N$. Both opposite-difference intervals have integer endpoints, and for any chosen integer difference in the intersection the two compatible $T$ values can be chosen as integers. Split each $T_v$ greedily from the integer lower bounds using integer capacities. All time blocks and label reservations then use integer numbers of slots. Fill each vertex's unused slots with its integer residual label counts and add the constant-word slots. This constructs a joint distribution on $N$ equally weighted slots, allowing repetitions; no claim is made about the smallest possible denominator.

With $q$ labels, computing the tests requires $O(q)$ arithmetic operations, not counting bit complexity. Explicitly emitting the $N$ slots requires $O(q+N)$ elementary operations and is distinct from deciding feasibility. The local verification scripts check the five irredundancy examples and materialize every feasible instance on the three-label half-grid.


## 5. Quantitative obstructions and two exact families

For a joint law let $d_v$ be its disagreement on edge $(v,v+1)$, let $\tau_v$ be the total variation there, and write $\delta_v=d_v-\tau_v$. Define the raw total gap $G=\sum_v E_v-2W$ and local gaps $K_v=L_v-S_{v+2}$. Each is at most $\sum_v\delta_v$. Indeed, removing actual constant words leaves the match deficits unchanged; actual total agreement is at most twice the residual mass. The same incident-edge union bounds as in Section 2 lower-bound centered triple mass by $L_v-\delta_{v-1}-\delta_v$ and upper-bound opposite isolation by $S_{v+2}+\delta_{v+1}+\delta_{v+2}$. These statements first use the actual stripped masses. Replacing those masses by the labelwise minima only decreases $G$ and $K_v$, as in Section 2. If $\sum_v\tau_v>0$, the best common multiplier is therefore at least
$$
1+\frac{\max(0,G,K_0,K_1,K_2,K_3)}{\sum_v\tau_v}.
$$
The common multiplier minimizes $C\ge0$ subject to $d_v\le C\tau_v$ simultaneously. It differs from minimizing $\sum_v(d_v-\tau_v)$; zero-distance edges are handled as absolute constraints.

For the first family, the distributions are cyclic shifts of $(a,b,0,c)$, with $a,b,c\ge0$ and $a+b+c=1$. Write $E=\min(a,b)+\min(a,c)$. Every edge has TV $1-E$ and the common mass is zero. The optimal largest edge disagreement is $\max(1-E,1/2)$. The lower bound is immediate from pairwise maximality and the fact that each supported word has at most two agreeing edges. If $E>1/2$, then $1/4<a<1/2$ and $b,c<1/2$: use $E\le2a$, $E\le1-a$ and, if $b\ge1/2$, $E\le a+c\le1/2$ (and symmetrically for $c$). The resulting polygon has vertices $(1,1,2)/4,(1,2,1)/4,(2,0,2)/4,(2,2,0)/4$ in $(a,b,c)$ coordinates. For these vertices respectively take words $(3,2,2,2),(3,2,3,3),(3,1,1,3),(1,1,3,3)$, each averaged over the four simultaneous shifts of positions and labels modulo four. The relative offsets have the requisite frequencies, and each word has exactly two agreeing edges. Convex mixtures give disagreement $1/2$ throughout the polygon. If $E\le1/2$, the total gap is $4E-2\le0$. Every local gap equals $L-S$ with $L=[E-a]_+$ and $S=[a-\max(b,c)]_++[b-a]_++[c-a]_+$. When $a$ lies below both or between $b,c$, the difference is $2E-1$. When $a$ is greatest, $E=1-a$ gives $a\ge1/2$ and $L=0$. Apply the theorem. The point $(2/5,3/10,3/10)$ has $G=2/5$ and $K_v=1/10$ but minimum total excess $2/5$, so these positive gaps cannot simply be added as a universal lower bound.

For the second family the support pairs at $t=0$ are $(2,3),(1,3),(1,0),(0,3)$, each with half mass. Scale by $1-t$ and add mass $t$ on private label $4+v$ at vertex $v$. For $0\le t\le1/3$ each TV is $(1+t)/2$, the raw total gap is $-2t$, and the only possibly positive local gap is $K_0=(1-3t)/2$, obtained by substitution. The lower bound gives optimal multiplier at least $1+(1-3t)/(4(1+t))$. At $t=0$ take eight equal slots; vertex $v$ selects its first support label on set bits of mask $(15,23,51,77)_v$ (bits numbered from zero), and its second elsewhere. Each edge agrees on three slots. At $t=1/3$ use three equally weighted words $(3,3,6,3),(2,1,1,7),(4,5,0,0)$, having agreement $1/3$ per edge. Mix those endpoint laws with weights $1-3t$ and $3t$. The mismatch is $(5+t)/8$ on every edge, attaining the claimed multiplier.

## 6. The maximum-gap multiplier bound can be strict

Take marginal rows $(1,1,1,2)$, $(1,1,2,1)$, $(1,1,0,3)$, $(1,0,1,3)$ divided by five. The edge TVs are $(1,2,1,1)/5$; the total gap and maximum local gap are both $1/5$. The bound of Section 5 is only $6/5$, while the exact common multiplier is $11/9$.

For the lower certificate assign edge weights $(1,2,2,2)$ and unary potentials $(0,2,1,0)$ at vertex 0, $(0,2,3,0)$ at vertex 1, and zero elsewhere. On all 144 supported words the weighted disagreement is at least the sum of unary potentials. This finite integer inequality can be checked directly using the accompanying script. Its expectation gives weighted disagreement at least $11/5$, whereas the weighted TV sum is $9/5$. For the upper certificate, in word order
$$
0000,\ 1112,\ 1113,\ 1133,\ 1233,\ 2112,\ 2212,\ 2232,\ 2233,\ 3233,\ 3333,
$$
assign integer weights $(9,2,2,4,1,1,4,2,2,9,9)$ divided by 45. The marginal counts and all four mismatch counts certify equality; the script checks them without an LP solver. This disproves sharpness of the maximum-gap formula for the common multiplier, not for the minimum total excess. We do not determine a general optimal multiplier formula.

## 7. Related work and research disclosure

Dzhafarov and Kujala study cyclic context-content compatibility for dichotomous variables in [arXiv:1511.03516](https://arxiv.org/abs/1511.03516), Section 5.1. Angel and Spinka study simultaneous comparison bounds over all pairs in [arXiv:1903.00632v2](https://arxiv.org/abs/1903.00632v2). Makur and Singh study the Doeblin coefficient and the extremal all-equal coupling in [arXiv:2309.08475](https://arxiv.org/abs/2309.08475). The common mass $\sum_i f_i$ is not claimed new. The issue here is preserving all four adjacent maximality requirements while attaining that common mass. These comparisons do not establish publication priority.

AMI is an independent research project. Zhang Xun is the project initiator and maintainer, not identified as a mathematical author for this work. The mathematical exploration, derivation, drafting, and internal computational checks were AI-assisted, including OpenAI ChatGPT and Astra research sessions. The manuscript has not been externally peer reviewed or formally verified. This report is designated AMI-011.
