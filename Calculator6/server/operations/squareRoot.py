import math

class SquareRoot:
    def execute(self, x:float) -> float:
        if x<0:
            raise ValueError("Cannot calculate the square root of a negative number.")
        return math.sqrt(x)