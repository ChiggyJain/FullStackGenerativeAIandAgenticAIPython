

from multiprocessing import Process, Queue

def incrementCounter(qu):
    for i in range(1, 5):
        qu.put(i)


qu = Queue()
processes = [Process(target=incrementCounter, args=(qu,), name=f"P{i}") for i in range(1, 4)]
for p in processes:
    p.start()
for p in processes:
    p.join()
print(f"Final-Counter:{qu.get()}")

