def fibonacci(n: int) -> int:
    """计算斐波那契数列的第 n 项（n >= 0）。

    斐波那契数列：0, 1, 1, 2, 3, 5, 8, 13, ...
    F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)
    """
    if n < 0:
        raise ValueError("n 不能为负数")
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    for i in range(10):
        print(f"F({i}) = {fibonacci(i)}")
