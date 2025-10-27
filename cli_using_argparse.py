import argparse

parser = argparse.ArgumentParser()

parser.add_argument("first_name")
parser.add_argument("last_name")

parser.add_argument("--age", type=int, help="Your age (optional)")
parser.add_argument("--city", help="You city")

args = parser.parse_args()

print(f"Hello, {args.first_name} {args.last_name}!")

if args.age:
    print(f"You are {args.age} years old!")
if args.city:
    print(f"You live in {args.city}")