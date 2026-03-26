def hanoi(n, source="A", target="C", auxiliary="B"):
    if n == 1:
        print(f"원판 {n}: {source} -> {target}")
        return
    hanoi(n - 1, source, auxiliary, target)
    print(f"원판 {n}: {source} -> {target}")
    hanoi(n - 1, auxiliary, target, source)


if __name__ == "__main__":
    n = int(input("원판 개수를 입력하세요: "))
    print(f"\n총 이동 횟수: {2**n - 1}\n")
    hanoi(n)
