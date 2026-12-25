#!/usr/bin/env python3
"""Compute every result of data/*.txt again.

Each problem has lines `cFORMULA ~ VALUE`. The formula must give the value, to the digits written, and
the value must stand in the problem's answer or solution. Exit 1 if anything is wrong.
"""
import math
import re
import sys
from pathlib import Path

FILES = ["meccanica", "onde", "elettricita", "moderna"]
rad = math.radians
ENV = {
    "g": 9.81, "G": 6.67e-11, "c": 3.00e8, "k": 8.99e9, "e": 1.60e-19, "h": 6.63e-34, "R": 8.31,
    "kB": 1.38e-23, "me": 9.11e-31, "mp": 1.67e-27, "eps0": 8.85e-12, "mu0": 4e-7 * math.pi,
    "pi": math.pi, "sqrt": math.sqrt, "log": math.log, "log10": math.log10, "exp": math.exp,
    "sind": lambda a: math.sin(rad(a)), "cosd": lambda a: math.cos(rad(a)), "tand": lambda a: math.tan(rad(a)),
    "asind": lambda x: math.degrees(math.asin(x)), "atand": lambda x: math.degrees(math.atan(x)),
    "__builtins__": {},
}


def half_digit(value: str) -> float:
    """Half a unit of the last digit written."""
    mantissa, _, exponent = value.partition("e")
    decimals = len(mantissa.partition(".")[2])
    return 0.5 * 10.0 ** (int(exponent or 0) - decimals)


def main() -> int:
    wrong, checks, seen = [], 0, set()
    for name in FILES:
        text = (Path(__file__).resolve().parent.parent / "data" / f"{name}.txt").read_text(encoding="utf-8")
        for block in re.split(r"^#", text, flags=re.M)[1:]:
            pid, *lines = block.split("\n@")[0].strip().split("\n")
            if pid in seen:
                wrong.append(f"{pid}: id twice")
            seen.add(pid)
            shown = " ".join(l[1:] for l in lines if l[0] in "as")
            shown = re.sub(r"\\e\{(-?\d+)\}", r"e\1", shown)
            numbers = set(re.findall(r"\d+(?:\.\d+)?(?:e-?\d+)?", shown))
            formulas = [l[1:] for l in lines if l[0] == "c"]
            if not formulas:
                wrong.append(f"{pid}: no check")
            for f in formulas:
                checks += 1
                expr, _, value = f.partition(" ~ ")
                got = eval(expr, ENV)  # our own data file
                if abs(got - float(value)) > half_digit(value) * 1.001:
                    wrong.append(f"{pid}: {expr} = {got:.5g}, not {value}")
                if value not in numbers:
                    wrong.append(f"{pid}: {value} is not in the answer or solution")
    print(f"{len(seen)} problems, {checks} checks, {len(wrong)} wrong")
    print("\n".join(wrong))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
