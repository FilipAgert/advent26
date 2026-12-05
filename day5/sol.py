import argparse
import math
from collections import Counter
from enum import Enum, auto

import utils.readfile as rf


class MicroWave:
    display: int=0

    def __init__(self, init: int=0):
        self.display= init
    def _to_digits(self)->list[int]:
        if self.display != 0:
            num_digits = math.ceil(math.log10(self.display)) + 1
            initial = self.display
            digits = []
            for p in range(1,num_digits):
                rem=initial%10
                digits.append(rem)
                initial = initial//10
            return list(reversed(digits))

        else:
            return [0]

    def append(self, digit:int):
        if digit > 9:
            raise RuntimeError("Must be a digit")

        self.display*=10
        self.display+=digit

    def mul(self, nbr:int):
        self.display*=nbr

    def div(self, nbr:int):
        divided = self.display//nbr
        self.display=divided


    def rep(self, fr:int, to:int):
        digits = self._to_digits()
        replaced = [(d if d!=fr else to) for d in digits]
        ndigits = len(replaced)
        power = 1
        new=0
        for d in reversed(replaced):
            new+=d*power
            power*=10
        self.display=new

    def oct(self, base:int):
        rem = self.display
        octal = 0
        pos = 0
        while rem != 0:
            digit = rem % base
            octal += 10**pos * digit

            rem = rem//base
            pos+=1

        self.display = octal

    def backspace(self):
        digits = self._to_digits()

        newnbr = 0
        p = 0
        for i in reversed(range(0, len(digits)-1)):
            d = digits[i]
            newnbr+=d*10**p
            p+=1

        self.display=newnbr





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

def test():
    mw = MicroWave(1043)
    print(mw.display)
    mw.backspace()
    print(mw.display)
    mw.rep(4, 5)
    print(mw.display)
    mw.append(6)
    print(mw.display)
    mw.div(2)
    print(mw.display)
    mw.display = 123
    mw.oct(8)
    print(mw.display)


if __name__ == "__main__":
    test()
    #main()
