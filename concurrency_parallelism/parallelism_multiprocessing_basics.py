
from multiprocessing import Process
import time

### parallelism means multiple cpu and executing multiple task via multiple process at a same time

def brew_chai(chaiName):
    print(f"Brew Chai:{chaiName}")
    time.sleep(2)

chai_maker = [Process(target=brew_chai, args=(f"Masala Chai {i}",)) for i in range(1, 4)]
for p in chai_maker:
    p.start()
for p in chai_maker:
    p.join()














