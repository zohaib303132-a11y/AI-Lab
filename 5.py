class PatternPrinter:
    def print_pattern(self):
        for i in range(1, 5):
            for j in range(i):
                print("*", end=" ")
            print()


obj = PatternPrinter()
obj.print_pattern()