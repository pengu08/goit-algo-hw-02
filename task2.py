from collections import deque

def parse_str(input_str):
    if input_str is None:
        return None
    else:
        char_queue = deque()
        for char in input_str.lower():
            if char.isalnum():
                char_queue.append(char)
        return char_queue

def is_palindrome(char_queue):
    while len(char_queue) > 1:
        if char_queue.popleft() != char_queue.pop():
            return False
    return True

if __name__ == "__main__":
    input_str = input("Enter a string: ")
    while input_str != "exit":
        char_queue = parse_str(input_str)
        print(is_palindrome(char_queue))
        input_str = input("Enter a string or 'exit' to quit: ")
