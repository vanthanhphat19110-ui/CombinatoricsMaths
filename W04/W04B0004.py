# Cách 04: Giải hệ thức đệ quy bằng sympy.rsolve
from sympy import symbols, Function, rsolve, simplify

n = symbols('n', integer = True)
a = Function('a')
solution = rsolve(a(n) - a(n - 1) - 6 * a(n - 2), a(n), {a(0): 1, a(1): 8})
print(f"Solution: {solution}")