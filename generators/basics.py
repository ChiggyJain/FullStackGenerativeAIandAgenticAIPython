
def getChaiUsingGenerators():
    yield "Cup1: Ginger Tea"
    yield "Cup2: Lemon Tea"

chaiGeneratorsObj = getChaiUsingGenerators()
print(chaiGeneratorsObj)
print(next(chaiGeneratorsObj))
print(next(chaiGeneratorsObj))