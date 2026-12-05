import utils.readfile as rf
from collections import Counter
import argparse
from enum import Enum, auto

class Color(Enum):
    Unknown = 0
    R = auto()
    O = auto()
    Y = auto()
    G= auto()
    B = auto()
    V = auto()
    def __str__(self):
        if self.value != Color.Unknown:

            return self.name
        return "*"

def passes(colors:list[Color], instructions:list[Color]):
    ni = len(instructions)

    div = len(colors)//ni
    # number of times it goes through exactly.
    #print("Case:", colors, "Instructions:",instructions)
    for i in range(div):
        sub = colors[i*ni:i*ni+ni]
        for c, i in zip(sub, instructions, strict=True):
            if c != i and c != Color.Unknown:
                return False
    restnum = len(colors)%ni
    rest = colors[-restnum:]
    if rest:
        for c, i in zip(rest, instructions):
            if c != i and c != Color.Unknown:
                return False
    return True
def gen_candidates(allowed: set,colors:list[Color], n: int) -> list[list[Color]]:
    cands = gen_candidates_rec(allowed, n)
    allowed = []
    # extract first non-repeating section: this must match! 

    # 1 2 3 4 5 1 => first 5 must match
    # 1 2 ? 4 5 => first 5 must match but its a wildcard...
    for c in cands:
        append = True
        for a in allowed:
            if a not in c:
                append=False
        




        if append:
            allowed.append(c)
            

    
   

    return allowed
        
def gen_candidates_rec(allowed:set, n:int):
    if n == 0:
        return [[]]
    cands = []
    for c in allowed:
            combos = [[c] + l for l in gen_candidates(allowed, n -1)]
            for c in combos:
                can_append = True
             
                if can_append:
                    cands.append(c)
    return cands
def find_shortest(colors: list[Color]) -> int:
    # find the shortest series of instructions
    
    active = set()
    for c in colors:
        if c == Color.Unknown:
            continue
        active.add(c)
    # we can try by bruteforcing...
    max_i = len(colors)
    unique = len(active)
    if unique == 0:
        return 1

    for ni in range(unique, max_i+1):
        attempts = gen_candidates(active,colors, ni)
        
        for a in attempts:
            if passes(colors, a):
                print("Found shortest:", ni)
                return ni
    
    raise RuntimeError("Should have passed!")

def to_colors(line:str) -> list[Color]:
    cs = []
    for c in line.strip():
        if c == 'r':
            cs.append( Color.R)
        elif c == 'b':
            cs.append(Color.B)
        elif c == 'o':
            cs.append(Color.O)
        elif c == "y":
            cs.append(Color.Y)
        elif c == "v":
            cs.append(Color.V)
        elif c == "g":
            cs.append(Color.G)
        else:
            cs.append(Color.Unknown)
    return cs
        

def solution(lines):
    colors = [to_colors(line) for line in lines if line.strip()]
    return sum(find_shortest(cs) for cs in colors)
def solution2(lines):
    line = "".join([line.strip() for line in lines])
    print(line)
    return find_shortest(line)
def main():
    argparser = argparse.ArgumentParser(
        description="Process a list of integers from a file."
    )
    argparser.add_argument(
        "file_path", type=str, help="Path to the input file containing integers."
    )
    args = argparser.parse_args()
    lines = rf.parse_file(args.file_path)
    print(solution(lines))
    print(solution2(lines))


if __name__ == "__main__":
    main()
