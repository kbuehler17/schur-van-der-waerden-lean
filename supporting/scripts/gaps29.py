# Gap table L(d) in the proof of Theorem 3 (same code as printed in Appendix A).
A = {2, 5, 6, 14, 15, 23, 24, 27}
assert A.isdisjoint((x + y) % 29 for x in A for y in A)
for d in range(1, 15):
    B = sorted((x * pow(d, -1, 29)) % 29 for x in A)
    C = B[1:] + [B[0] + 29]
    print(d, max(v - u - 1 for u, v in zip(B, C)))
