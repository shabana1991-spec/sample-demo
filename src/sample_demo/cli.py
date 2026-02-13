import argparse
from .math_utils import add


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sample demo CLI")
    parser.add_argument("a", type=float, help="first number")
    parser.add_argument("b", type=float, help="second number")
    args = parser.parse_args(argv)
    result = add(args.a, args.b)
    print(result)


if __name__ == "__main__":
    main()
