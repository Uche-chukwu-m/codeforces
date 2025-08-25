import sys
print = sys.stdout.write

def input():
    return sys.stdin.readline().strip()

def solve(testcases, lst):
    maxx = 1
    increasing = 1
    for i in range(testcases-1):
        if lst[i+1] >= lst[i]:
            increasing += 1
        else:
            maxx = max(maxx, increasing)
            increasing = 1
    maxx = max(maxx, increasing)
    return str(maxx)

def main():
    testcases = int(input().strip())
    lst = list(map(int, input().strip().split()))
    print(solve(testcases, lst))
        

if __name__ == "__main__":
    main()