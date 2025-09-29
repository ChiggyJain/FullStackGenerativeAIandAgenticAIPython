
def chaiCustomer():
    print(f"Welcome ! What would like to order")
    order = yield
    while True:
        print(f"Preparing {order}")
        order = yield

stall = chaiCustomer()
next(stall)
stall.send("Masala Chai")
stall.send("Ginger Chai")