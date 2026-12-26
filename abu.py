import sys
import re

def run_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        code = file.read()

    match = re.fullmatch(r'\s*print\("([^"]*)"\)\s*', code)

    if match:
        print(match.group(1))
    else:
        print("Abu error: I don't understand this code yet.")

if len(sys.argv) != 2:
    print("Usage: python abu.py hello.abu")
else:
    run_file(sys.argv[1])