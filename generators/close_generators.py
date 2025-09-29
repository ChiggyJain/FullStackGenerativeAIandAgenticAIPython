
def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"

def imported_chai():
    yield "Motcha Chai"
    yield "Olog Chai"

def chai_menu():
    yield from local_chai()
    yield from imported_chai()

for chai in chai_menu():
    print(chai)

def chai_stall():
    try:
        order = yield "Waiting for chai order!"
    except:
        print("Chai stall closed")

stall = chai_stall()
print(next(stall))
#stall.close()
