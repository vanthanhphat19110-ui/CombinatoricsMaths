# Bài tập A05b: Giải hệ thức đệ quy bằng sympy.rsolve, in 06 số hạng đầu tiên.
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - 2 * a(n - 1) - 3, a(n), {a(0): 1})

print(f"Solution: {solution}")
for i in range(6):
    print(f"n = {i}: a({i}) = {solution.subs(n, i)}.")

# Result:
# Solution: 4*2**n - 3
# n = 0: a(0) = 1.
# n = 1: a(1) = 5.
# n = 2: a(2) = 13.
# n = 3: a(3) = 29.
# n = 4: a(4) = 61.
# n = 5: a(5) = 125.