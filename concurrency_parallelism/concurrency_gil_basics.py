

import threading
import time

### gil [Global Interpreter Lock] is not implemented and data can be leak OR wrong for other threads

def take_orders():
    count = 0
    for i in range(1,4):
        print(f"Taking Order No:{i} by Thread: {threading.currentThread().name}")
        count+= 1
        time.sleep(2)

order_thread = threading.Thread(target=take_orders, name="T1")
brew_thread = threading.Thread(target=take_orders, name="T2")
order_thread.start()
brew_thread.start()
order_thread.join()
brew_thread.join()














