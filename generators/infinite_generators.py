
def getRefillChaiUsingGenerators():
    countOfRefill = 1
    while True:
        yield f"Chai Refill: {countOfRefill}"
        countOfRefill+= 1

usr1ChaiRefillGenObj = getRefillChaiUsingGenerators()
usr2ChaiRefillGenObj = getRefillChaiUsingGenerators()

for _ in range(3):
    print(next(usr1ChaiRefillGenObj))
for _ in range(5):
    print(next(usr2ChaiRefillGenObj))
