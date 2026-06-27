def main():
    h = get_height()
    c = 1

    for y in range(h):

        print(" "*(h-y-1), end="")

        print("#"*(c), end="")

        print("  ", end="")

        print("#"*(c), end="")

        print()

        c += 1


def get_height():
    while True:
        try:
            n = int(input("Height: "))
            if 1 <= n <= 8:
                return n
        except:
            pass


main()
