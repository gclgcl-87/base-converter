#!/usr/bin/env python3
import argparse
from base_converter import convert

def main():
    parser = argparse.ArgumentParser(description="多进制转换工具 (2~36)")
    parser.add_argument("value", help="要转换的数值（字符串）")
    parser.add_argument("-f", "--from", dest="from_base", type=int, default=10,
                        help="原进制 (默认 10)")
    parser.add_argument("-t", "--to", dest="to_base", type=int, default=10,
                        help="目标进制 (默认 10)")
    
    args = parser.parse_args()
    
    try:
        result = convert(args.value, args.from_base, args.to_base)
        print(f"{args.value} (base {args.from_base}) → {result} (base {args.to_base})")
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    main()
