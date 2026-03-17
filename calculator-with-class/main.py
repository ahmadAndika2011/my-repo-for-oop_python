"""
    CLI 
    Calculator
"""
import re


class Operation:
    def __init__(self):
        # self.__number = number
        pass

    def opr(self):
        input_user = input("> ")
        numbers = list(map(lambda v: int(v.strip()), re.split(r'[+\-*/]', input_user)))
        operators = re.findall(r'[+\-*/]', input_user)

        i = 0
        while i < len(operators):
            if "*" in operators[i]:
                numbers[i] = numbers[i] * numbers[i+1]
                del numbers[i+1]
                del operators[i]
            elif "/" in operators[i]:
                numbers[i] = int(numbers[i] / numbers[i+1])
                del numbers[i+1]
                del operators[i]
            else:
                i += 1

        i = 0
        while i < len(operators):
            if operators[i] == "+":
                numbers[i] = numbers[i] + numbers[i+1]
                del numbers[i+1]
                del operators[i]
            elif operators[i] == "-":
                numbers[i] = numbers[i] - numbers[i+1]
                del numbers[i+1]
                del operators[i]

        return numbers


print(Operation().opr())
