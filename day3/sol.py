import utils.readfile as rf
import argparse
import numpy as np


class Forest:
    data: np.array

    def __init__(self, data):
        self.nrows, self.ncols = data.shape
        self.data = data

    def step(self, counter: tuple[int, int]) -> tuple[int, int]:
        r, c = counter
        nrows, ncols = self.nrows, self.ncols
        if c == ncols - 1:
            c = 0
            r += 1
        else:
            c += 1
        if r == nrows:
            return None
        return (r, c)

    def next(self, counter_in: tuple[int, int]) -> tuple[int, int]:
        counter = self.step(counter_in)

        while counter is not None and not self.data[counter[0], counter[1]]:
            counter = self.step(counter)

        return counter

    def next_on_line(self, counter_in) -> tuple[int, int]:
        cstart = counter_in[1] + 1
        while cstart < self.ncols and not self.data[counter_in[0], cstart]:
            cstart += 1
        if cstart == self.ncols:
            return None
        return (counter_in[0], cstart)

    def next_on_col(self, counter_in) -> tuple[int, int]:
        rstart = counter_in[0] + 1
        while rstart < self.nrows and not self.data[rstart, counter_in[1]]:
            rstart += 1
        if rstart == self.nrows:
            return None
        return (rstart, counter_in[1])


def make_matrix(lines: list[str]) -> list[list[bool]]:
    matrix = []
    for line in lines:
        row = [c == "#" for c in line.strip()]
        if row:
            matrix.append(row)
    return np.array(matrix)


def sol1(forest: Forest) -> int:
    start_ctr = (0, 0)
    square_cnt = 0
    while start_ctr is not None:
        if forest.data[start_ctr]:
            next_tree = forest.next_on_line(start_ctr)
            while next_tree is not None and next_tree[0] == start_ctr[0]:
                cols_dist = next_tree[1] - start_ctr[1]

                next_col_tree = forest.next_on_col(start_ctr)
                while next_col_tree is not None:
                    rows_dist = next_col_tree[0] - start_ctr[0]
                    if rows_dist == cols_dist:
                        diag = (start_ctr[0] + rows_dist, start_ctr[1] + cols_dist)
                        if forest.data[diag]:
                            square_cnt += 1
                    elif rows_dist > cols_dist:
                        break
                    next_col_tree = forest.next_on_col(next_col_tree)

                next_tree = forest.next_on_line(next_tree)
        start_ctr = forest.next(start_ctr)
    return square_cnt


def main():
    argparser = argparse.ArgumentParser(
        description="Process a list of integers from a file."
    )
    argparser.add_argument(
        "file_path", type=str, help="Path to the input file containing integers."
    )
    args = argparser.parse_args()
    lines = rf.parse_file(args.file_path)
    mat = make_matrix(lines)
    forest = Forest(mat)
    print(sol1(forest))


if __name__ == "__main__":
    main()
