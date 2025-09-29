
import threading
import time

### concurrency means one-core cpu and executing multiple task via multiple threads
## context switching task

def take_orders():
    for i in range(1,4):
        print(f"Taking Order No:{i}")
        time.sleep(2)

def brew_chai():
    for i in range(1,4):
        print(f"Brewing Chai No:{i}")
        time.sleep(3)

order_thread = threading.Thread(target=take_orders)
brew_thread = threading.Thread(target=brew_chai)
order_thread.start()
brew_thread.start()
order_thread.join()
brew_thread.join()














