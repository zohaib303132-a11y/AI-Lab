class CubeCalculator:
    cube = lambda self, n: n ** 3


obj = CubeCalculator()

number = 5
print("Cube:", obj.cube(number))