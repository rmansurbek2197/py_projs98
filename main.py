class DistributedQueue:
    def __init__(self):
        self.queue = []
        self.lock = threading.Lock()

    def put(self, item):
        with self.lock:
            self.queue.append(item)

    def get(self):
        with self.lock:
            if self.queue:
                return self.queue.pop(0)
            else:
                return None

class Worker(threading.Thread):
    def __init__(self, queue):
        threading.Thread.__init__(self)
        self.queue = queue

    def run(self):
        while True:
            item = self.queue.get()
            if item is None:
                break
            print(item)

def main():
    queue = DistributedQueue()
    threads = []

    for i in range(10):
        queue.put(i)

    for i in range(5):
        thread = Worker(queue)
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    import threading
    main()

import time
import threading

class DistributedQueue:
    def __init__(self):
        self.queue = []
        self.cond = threading.Condition(threading.Lock())

    def put(self, item):
        with self.cond:
            self.queue.append(item)
            self.cond.notify()

    def get(self):
        with self.cond:
            while not self.queue:
                self.cond.wait()
            return self.queue.pop(0)

def worker(queue):
    for i in range(10):
        item = queue.get()
        print(item)

def main():
    queue = DistributedQueue()
    threads = []

    for i in range(5):
        thread = threading.Thread(target=worker, args=(queue,))
        thread.start()
        threads.append(thread)

    for i in range(50):
        queue.put(i)

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    main()