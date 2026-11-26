class OddNumberFinder:
    def __init__(self):
        self.numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    def find_odd(self):
        odd_numbers = list(filter(lambda x: x % 2 != 0, self.numbers))
        print("Odd numbers:", odd_numbers)


obj = OddNumberFinder()
obj.find_odd()