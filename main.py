# 15.1 Use multiprocessing to create three separate processes. Make each one wait a random number of seconds between zero and one, print the current time, and then exit.

import time, datetime
import multiprocessing
import random

def print_time():
    time.sleep(random.randint(0,1))
    print(datetime.datetime.now().strftime("%H:%M:%S"))

if __name__ == "__main__":
    for i in range(3):
        p = multiprocessing.Process(target=print_time)
        p.start()