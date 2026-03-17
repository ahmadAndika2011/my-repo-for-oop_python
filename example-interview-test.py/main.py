class NumberList:
    def __init__(self, numbers):
        self.__numbers = numbers
    
    @property
    def average(self):
        average_number = 0
        for v in self.__numbers:
            average_number += v
        average_number = int(average_number / len(self.__numbers))
        return average_number
    
    @property
    def max_value(self):
        sorting = self.__numbers.sort()
        max = self.__numbers[0]
        for v in self.__numbers:
            if v > max:
                max = v
        return max
