def add(a: int, b: int) -> int:
    """2つの整数を足し算して返す。

    Args:
        a: 1つ目の整数
        b: 2つ目の整数

    Returns:
        a と b の合計値
    """
    return a + b

if __name__ == "__main__":
    ans = add(3, 4)
    print(ans)
