

from multiprocessing import Process, Value

def incrementCounter(counter):
    for _ in range(1, 5):
        with counter.get_lock():
            counter.value+= 1

counter = Value("i", 0)
processes = [Process(target=incrementCounter, args=(counter,), name=f"P{i}") for i in range(1, 4)]
for p in processes:
    p.start()
for p in processes:
    p.join()
print(f"Final-Counter:{counter.value}")

