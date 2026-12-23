import math

class AreaCalc:
    def calculate(self, *args: float) -> float:
        if len(args) == 1:
            return math.pi 
        elif len(args) == 2: 
            args[0] * args[1]
            return float 
            

    # TODO: Implement calculate method


    
# Don't modify the following code
calc = AreaCalc()
print(calc.calculate(5))    
print(calc.calculate(4, 6))
