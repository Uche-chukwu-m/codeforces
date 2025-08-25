import sys
from os import path
def input():
    return sys.stdin.readline().strip()
print = sys.stdout.write

num_people = 0
def solve(event, value):
    # YOUR CODE HERE
    global num_people
    if event == 'P':
        num_people += value
        return None
    else:
        space = value - num_people
        if space >= 1:
            num_people = 0
            return 'YES'
        else:
            num_people -= value
            return 'NO'

def main():
    # testcases = 1 
    
    testcases = int(input()) # multiple testcases
    for _ in range(testcases):
        line = input()

        parts = line.split()
        event = parts[0]
        value = int(parts[1])
        
        result = solve(event, value)

        if result is not None:
            print(result+'\n')
        

if __name__ == "__main__":
    main()

    