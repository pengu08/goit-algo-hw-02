import queue

request_queue = queue.Queue()

def generate_request():
    request = "New request"
    request_queue.put(request)
    print(f"Generated: {request}")

def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print("Request processed")
    else:
        print("No requests to process, queue is empty")

if __name__ == "__main__":
    interation = 0  
    while True:
        generate_request()
        process_request()
        interation += 1
