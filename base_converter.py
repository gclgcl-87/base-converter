def to_base(number: int, base: int) -> str:
    """将十进制整数转换为指定进制（2~36）的字符串"""
    if not (2 <= base <= 36):
        raise ValueError("进制必须在 2~36 之间")
    if number == 0:
        return "0"
    
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []
    neg = number < 0
    number = abs(number)
    
    while number:
        result.append(digits[number % base])
        number //= base
    
    if neg:
        result.append("-")
    return "".join(reversed(result))


def from_base(s: str, base: int) -> int:
    """将指定进制的字符串转换为十进制整数"""
    if not (2 <= base <= 36):
        raise ValueError("进制必须在 2~36 之间")
    
    s = s.strip().upper()
    if not s:
        raise ValueError("输入不能为空")
    
    return int(s, base)


def convert(value: str, from_base: int, to_base: int) -> str:
    """通用转换：任意进制 → 任意进制"""
    decimal = from_base(value, from_base)
    return to_base(decimal, to_base)


if __name__ == "__main__":
    print(convert("FF", 16, 2))      # 11111111
    print(convert("1010", 2, 10))    # 10
    print(convert("42", 10, 16))     # 2A
    print(convert("-1A", 16, 10))    # -26
