# Bài tập A09:
from itertools import product
from sympy import symbols, Function, rsolve

n = symbols('n', integer = True)
a = Function('a')

# Hàm đệ quy.
def a09_recursion(k: int):
    if (k == 1): return 2
    if (k == 2): return 3
    return a09_recursion(k - 1) + a09_recursion(k - 2)

# Giải hệ thức đệ quy bằng rsolve.
solutionA09 = rsolve(a(n) - a(n - 1) - a(n - 2), a(n), {a(1): 2, a(2): 3})

# Đếm vét cạn bằng itertools.product
def a09_bruteforce(k: int):
    count = 0
    for sequence in product("01", repeat = k):
        s = ''.join(sequence)
        if "00" not in s:
            count += 1
    return count

# In bảng so sánh.
for i in range(1, 9):
    print(f"n = {i}: a09_recursion({i}) = {a09_recursion(i)} | solutionA09({i}) = {solutionA09.subs(n, i)} | a09_bruteforce({i}) = {a09_bruteforce(i)}.")
