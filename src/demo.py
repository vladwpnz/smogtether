from src.strings import print_line, case_info, smogtether_upper_list
from src.generator import parity_words


def main():
    print("Частина 1")
    print_line("hello world")
    print_line(123)  # специально не рядок

    print("\nЧастина 2")
    for s in ["HELLO", "world", "SmOg", "123!!!"]:
        print(f"{s!r}: {case_info(s)}")

    print("\nЧастина 3")
    print(smogtether_upper_list())

    print("\nЧастина 4")
    g = parity_words()
    for _ in range(6):
        print(next(g), end=" ")
    print()

if __name__ == "__main__":
    main()
    