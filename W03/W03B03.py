import itertools
import sympy
from sympy.functions.combinatorial.numbers import stirling

# Chú ý cách vét cạn hoán vị vô trật tự.
for n in range (1, 9):
    bruteForceDearrangement = sum(1 for perms in itertools.permutations(range(n)) if all(perms[i] != i for i in range(n)))
    # subfactorial(n): tính số hoán vị không có điểm bất động (derangement, hay hoán vị vô trật tự) của n phần tử.
    formulaDearrangement = sympy.subfactorial(n)
    print("Dearrangement: Vét cạn:", bruteForceDearrangement, "| Công thức:", formulaDearrangement)

m = 6
n = 3
print("Stirling type 2:", stirling(m, n, kind = 2))