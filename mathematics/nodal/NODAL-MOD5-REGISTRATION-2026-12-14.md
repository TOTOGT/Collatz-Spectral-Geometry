# Collatz track direction 9: nodal geometry modulo 5 (registered 2026-12-14)

Status: registered research direction. The elementary gateway identities below are verified; their usefulness for Collatz is open. Nothing here bears on convergence. No novelty claim: these are elementary facts about 3n+1 modulo a prime, and nothing was searched in the literature.

## Verified (mod5_gateway_check.py, exact, log alongside)
- For odd n and S(n) = (3n+1)/2^v2(3n+1): n = 3 (mod 5) iff 5 | S(n), because 2^v is a unit mod 5. Also checked: n not = 3 (mod 5) implies S(n) not = 0 (mod 5), so a node-0 value cannot return to node 0 in one step.
- Nested gateways: 5^k | S(n) iff n = -3^{-1} (mod 5^k), residues 3, 8, 83, 208, 2083 for k=1..5 (checked on odd n up to 200,000).
- Reported transition table reproduced exactly on the 78,495 primes in [7, 10^6]: row 1 = [0,5191,10515,2625,1286], row 2 = [0,10456,1304,5266,2595], row 3 = [19664,0,0,0,0], row 4 = [0,2617,5181,1305,10490]. Row 0 is empty because 5 is outside the sample (primes start at 7). All 19,664 node-3 primes map into node 0.
- Trajectories 13->5->1, 53->5->1, 23->35->53->5->1, 83->125->47->71->107 reproduce.

## Honest limits
- Nothing special about 5: for every prime p >= 5 the class n = -3^{-1} (mod p) is the gateway into p | S(n). The structure is the generic modular shape of 3n+1.
- The proposed state space Z/2^a x Z/5^b is not a closed finite-state system: v2(3n+1) is unbounded, so the successor class depends on information beyond n mod 2^a. This is the same kind of obstruction as the recorded modulo-12 finding (the residue does not determine the successor). Any use must carry the valuation as part of the state, or work 2-adically.
- Modular connectivity alone gives no descent; the missing ingredient is the same as in the parity-word work: a bound on magnitude. A possible route is to ask whether the 5-adic gateway classes interact with the shortcut parity-word survivors counted in the exclusion certificates (for example, how the survivor set distributes mod 5), but this has not been tested.
- "Topographical Orthogenetics" mapping (nodes = residue classes, linkages = odd-step transitions, confluence = merging trajectories) is a vocabulary proposal, not a theorem.

## Proposed next tests (not started)
1. Distribution of the certificate survivors z mod 5 and mod 25: does the exclusion argument interact with the gateway class?
2. Exact transition structure on Z/5^b with the valuation carried: which transitions are forced, which free?
3. Whether any gateway-based argument can bound exceptional trajectories independently of the slope test.
