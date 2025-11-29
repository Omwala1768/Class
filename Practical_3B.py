class om:
    def __init__(self, name, contact):
        self.name = name
        self.contact = contact

    def greet(self):
        print("My name is : " + self.name)

obj = om("Om Wala", 12345)
obj.greet()
print(obj.contact)
