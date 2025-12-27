import random

random.seed()


class Bucket:
    def __init__(self, items):
        self.items = items

    def insert(self, item):
        self.items.append(item)

    def __iter__(self):
        return self

    def __next__(self):
        if len(self.items) == 0:
            raise StopIteration

        i = random.randint(0, len(self.items) - 1)
        return self.items.pop(i)

    def __len__(self):
        return len(self.items)


bucket = Bucket([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
bucket.insert(0)

it = iter(bucket)
while len(bucket) > 0:
    print(next(it))
