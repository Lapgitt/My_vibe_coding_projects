from fibonacci import fibonacci

if __name__ == "__main__":
    # 打印前 15 个斐波那契数（第 0 项到第 14 项）
    for i in range(15):
        print(f"F({i}) = {fibonacci(i)}")
