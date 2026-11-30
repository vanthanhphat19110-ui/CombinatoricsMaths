# Bài tập B02a:
count = 0
def fib(n: int):
    global count
    count += 1

    if (n == 0): return 0
    if (n == 1): return 1
    return fib(n - 1) + fib(n - 2)

for i in [10, 20, 25]:
    count = 0
    print(f"F({i}) = {fib(i)}, count = {count}.")

# Result:
# F(10) = 55, count = 177.
# F(20) = 6765, count = 21891.
# F(25) = 75025, count = 242785.