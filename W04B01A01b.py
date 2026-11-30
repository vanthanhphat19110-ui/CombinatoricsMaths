# Bài tập A01: Giải hệ thức đệ quy bằng sympy.rsolve, in 06 số hạng đầu.
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - 5 * a(n - 1) + 6 * a(n - 2), a(n), {a(0): 1, a(1): 0})

print(f"Solution: {solution}")
for i in range(7):
    print(f"n = {i}: a({i}) = {solution.subs(n, i)}.")

# Result:
# Solution: 3*2**n - 2*3**n
# n = 0: a(0) = 1.
# n = 1: a(1) = 0.
# n = 2: a(2) = -6.
# n = 3: a(3) = -30.
# n = 4: a(4) = -114.
# n = 5: a(5) = -390.
# n = 6: a(6) = -1266.