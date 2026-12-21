class dogbreed:

    species = "mammal"

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

blu = dogbreed("James", "Golden Retriever")
woo = dogbreed("Franz", "German Shepherd")


print("{} is a {}".format(blu.name, blu.breed))
print("{} is a {}".format(woo.name, woo.breed))