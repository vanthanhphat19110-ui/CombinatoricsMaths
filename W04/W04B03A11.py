# Bài tập A11:
from itertools import product
from sympy import symbols, Function, rsolve

n = symbols('n', integer = True)
a = Function('a')

# Hàm đệ quy.
def a11_recursion(k: int):
    if (k == 1): return 3
    if (k == 2): return 8
    return 2 * a11_recursion(k - 1) + 2 * a11_recursion(k - 2)

# Giải hệ thức đệ quy bằng hàm rsolve.
solutionA11 = rsolve(a(n) - 2 * a(n - 1) - 2 * a(n - 2), a(n), {a(1): 3, a(2): 8})

# Đếm vét cạn.
def a11_bruteforce(k: int):
    count = 0
    for sequence in product("012", repeat = k):
        s = ''.join(sequence)
        if "22" not in s:
            count += 1
    return count

# In bảng so sánh:
for i in range(1, 9):
    print(f"n = {i}: a11_recursion({i}) = {a11_recursion(i)} | solutionA11({i}) = {solutionA11.subs(n, i)} | a11_bruteforce({i}) = {a11_bruteforce(i)}.")