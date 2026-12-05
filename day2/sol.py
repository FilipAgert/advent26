import utils.readfile as rf
from collections import Counter
import argparse

class Waypoints:
    waypoints = ['r','o','y','g','b','v']
    curr = 0
    
    def step(self) -> str:
        if self.curr == len(self.waypoints) - 1:
            self.curr = 0
        else:
            self.curr+=1
            
        return self.waypoints[self.curr]

    def steps(self, waypoint:str):
        steps = 1
        while(self.step() != waypoint):
            steps+=1
        return steps
    
    def dist(self, waypoint:str):
        original_ptr = self.curr
        dist = self.steps(waypoint)
        self.curr = original_ptr
        return dist


def solution(steps: str):
    tot_steps = 0
    stepper = Waypoints()
    for s in steps:
        tot_steps += stepper.steps(s)

    return tot_steps

def solution2(steps: str):
    steps_cnt = dict()
    for s in steps:
        if s not in steps_cnt:
            steps_cnt[s] = 0
        steps_cnt[s] += 1

    waypoint = Waypoints()
    tot_steps = 0
    while sum(cnt for _, cnt in steps_cnt.items())!=0:
        best_dist = 0
        best_wp = None
        for wp, count in steps_cnt.items():
            dist = waypoint.dist(wp)
            if dist > best_dist:
                best_dist = dist
                best_wp = wp
        
        waypoint.steps(best_wp)
        tot_steps += best_dist
        steps_cnt[best_wp] -= 1
        if steps_cnt[best_wp] == 0:
            steps_cnt.pop(best_wp)
        
    return tot_steps

    


def main():
    argparser = argparse.ArgumentParser(
        description="Process a list of integers from a file."
    )
    argparser.add_argument(
        "file_path", type=str, help="Path to the input file containing integers."
    )
    args = argparser.parse_args()
    lines = rf.parse_file(args.file_path)
    instructions = lines[0]
    print(solution(instructions))
    print(solution2(instructions))


if __name__ == "__main__":
    main()
