
from multiprocessing import Process
import time

### gil [Global Interpreter Lock] is not implemented and data can be leak OR wrong for other process

def brew_chai(chaiName):
    count = 0
    print(f"Brew Chai:{chaiName}")
    time.sleep(2)
    count+= 1

chai_maker = [Process(target=brew_chai, args=(f"Masala Chai {i}",), name=f"P{i}") for i in range(1, 4)]
for p in chai_maker:
    p.start()
for p in chai_maker:
    p.join()

