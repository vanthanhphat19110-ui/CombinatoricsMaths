# Bài tập A07b: Giải hệ thức đệ quy bằng sympy.rsolve, in 06 số hạng đầu.
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - 2 * a(n - 1) - 6 * n, a(n), {a(0): 2})

print(f"Solution: {solution}")
for i in range(6):
    print(f"n = {i}: a({i}) = {solution.subs(n, i)}.")

# Result:
# Solution: 14*2**n - 6*n - 12
# n = 0: a(0) = 2.
# n = 1: a(1) = 10.
# n = 2: a(2) = 32.
# n = 3: a(3) = 82.
# n = 4: a(4) = 188.
# n = 5: a(5) = 406.