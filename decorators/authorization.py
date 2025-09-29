
from functools import wraps

def requireAdmin(func):
    @wraps(func)
    def wrapper(userRole):
        if userRole!="Admin":
            print("Access not granted")
            return "Admin can accessed only!"
        else:
            print("Accessed granted")
            return func(userRole)
    return wrapper

@requireAdmin
def accessInventory(userRole):
    return "Accessing inventory stock!"
print(accessInventory("User"))
print(accessInventory("Admin"))
