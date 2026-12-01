class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for tok in tokens:
            if tok in ["+","-","*", "/"]:
                second_operand=stack.pop()
                first_operand=stack.pop()
                if tok == "+":
                    res= first_operand + second_operand
                    stack.append(res)
                if tok == "-":
                    res= first_operand - second_operand
                    stack.append(res)
                if tok == "*":
                    res= first_operand * second_operand
                    stack.append(res)
                if tok == "/":
                    res= first_operand / second_operand
                    stack.append(int(res))
            else:
                stack.append(int(tok))
        return stack[0]