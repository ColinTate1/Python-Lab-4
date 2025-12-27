# Use this file to write your code
class SequenceGenerator:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SequenceGenerator, cls).__new__(cls)
            cls.sequence = 1

        return cls._instance

    def inc(self):
        self.sequence += 1

    def dec(self):
        self.sequence -= 1


sg = SequenceGenerator()
print(hex(id(sg)))
print(sg.sequence)
sg.inc()
print(sg.sequence)

sg2 = SequenceGenerator()
print(hex(id(sg2)))
print(sg2.sequence)
sg2.dec()
print(sg2.sequence)
