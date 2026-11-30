# Bài tập A12:
from itertools import product
from sympy import symbols, Function, rsolve

n = symbols('n', integer = True)
a = Function('a')

# Hàm đệ quy.
def a12_recursion(k: int):
    if (k == 1): return 2
    return a12_recursion(k - 1) + 3**(k - 1)

# Giải hệ thức đệ quy bằng rsolve.
solutionA12 = rsolve(a(n) - a(n - 1) - 3**(n - 1), a(n), {a(1): 2})

# Đếm vét cạn.
def a12_bruteforce(k: int):
    count = 0
    for sequence in product("012", repeat = k):
        if (sequence.count('0') % 2 == 0): count += 1
    return count

# In bảng so sánh.
for i in range(1, 9):
    print(f"n = {i}: a12_recursion({i}) = {a12_recursion(i)} | solutionA12({i}) = {solutionA12.subs(n, i)} | a12_bruteforce({i}) = {a12_bruteforce(i)}.")