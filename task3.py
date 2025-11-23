from collections import deque

def check_delimiters(input_str):
    stack = deque()
    
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"   
    }

    for char in input_str:
        if char in "({[":
            stack.append(char)
        elif char in ")]}":
            if not stack:
                return "Несиметрично"

            last_opening = stack.pop()
            
            if last_opening != pairs[char]:
                return "Несиметрично"

    if stack:
        return "Несиметрично"
    else:
        return "Симетрично"


if __name__ == "__main__":
    tests = {
        "( ){[ 1 ]( 1 + 3 )( ){ }}",
        "( 23 ( 2 - 3);",
        "( 11 }"
    }
            
    for test in tests:
        print(f"{test:25}: {check_delimiters(test)}")