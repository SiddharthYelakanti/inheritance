class Bird:
    def __init__(self):
        print("Bird is ready")

    def info(self):
        print("I live in Antartica Continent")

class Penguin(Bird):
    def __init__(self):
        super().__init__()
        print("Penguin is ready") 

    def colour(self):
        print("Black and White in colour")

obj = Penguin()
obj.info()
obj.colour()


