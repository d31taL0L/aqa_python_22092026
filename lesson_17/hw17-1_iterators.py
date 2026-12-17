class ReverseIterator:
    def __init__(self, lst):
        self.lst_value = lst
        self.current_pos = len(lst)

    def __iter__(self):
        return self

    def __next__(self):
        self.current_pos -= 1
        if self.current_pos >= 0:
            return self.lst_value[self.current_pos]
        else:
            raise StopIteration

class EvenIterator:
    def __init__(self, max_num):
        self.max_num = max_num
        self.current_num = -1

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            self.current_num += 1
            if self.current_num > self.max_num:
                raise StopIteration
            elif self.current_num % 2 == 0:
                return self.current_num


if __name__ == "__main__":
    lst = [10, 20, 30]

    for num in ReverseIterator(lst):
        print(num)
    print("-------------")
    for x in EvenIterator(8):
        print(x)