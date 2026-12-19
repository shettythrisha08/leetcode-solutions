class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record=[]

        for char in operations:
            if char.lstrip("-").isdigit():
                record.append(int(char))
            else:

                if char == '+':
                    op2=record[-1]
                    op1=record[-2]
                    record.append(op1+op2)
                elif char == 'D':
                    op1=record[-1]
                    record.append(op1*2)
                elif char =='C':
                    record.pop()
        return sum(record)       
            