import queue
from time import sleep

class RequestQueue:
    REQUEST_COUNTER = 0

    def __init__(self):
        self.queue = queue.Queue()

    def generate_request(self) -> str:
        self.REQUEST_COUNTER += 1
        # Створити нову заявку
        new_request = f"request_{self.REQUEST_COUNTER}"
        # Додати заявку до черги
        self.queue.put(new_request)
        return f"Request generated: {new_request}"

    def process_request(self) -> str:
        if not self.queue.empty():
            # Видалити заявку з черги
            processed_request = self.queue.get()
            # Обробити заявку
            return f"Request processed: {processed_request}"
        else:
            return "The queue is empty. No requests to process."

class AppLoop:
    def __init__(self, queue_instance: RequestQueue):
        self.queue_instance = queue_instance

    def run(self):
        print("Application started. Execute CTRL + C to exit.")
        try:
            while True:
                print(self.queue_instance.generate_request())
                print(self.queue_instance.process_request())
                sleep(1)
        except KeyboardInterrupt:
            print("\nApplication stopped.")

if __name__ == "__main__":
    request_queue = RequestQueue()
    app_loop = AppLoop(request_queue)
    app_loop.run()