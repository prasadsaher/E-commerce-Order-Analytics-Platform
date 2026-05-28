from utils.retry import retry_operation

counter = 0

@retry_operation()
def test_retry():
    global counter
    counter += 1
    print(f"Attempt {counter}")
    
    raise Exception("Temporary failures")

test_retry()