import threading
import time

def task():
    for i in range(5):
        print(threading.current_thread().name, i)
        time.sleep(1)

t1 = threading.Thread(target=task, name="Thread-A")
t2 = threading.Thread(target=task, name="Thread-B")

t1.start()
t2.start()

t1.join()
t2.join()