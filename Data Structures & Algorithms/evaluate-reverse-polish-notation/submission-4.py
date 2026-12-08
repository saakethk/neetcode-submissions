class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        def custom_divide(x, y):
            # divides and rounds towards 0

            x_neg = x < 0
            y_neg = y < 0
            if x_neg and y_neg:
                return int(x / y)
            elif x_neg or y_neg:
                return -1 * int(abs(x) / abs(y))

            return int(x / y)

        stack: List[int] = []
        operators: dict[str, Any] = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "/": custom_divide,
            "*": lambda x, y: x * y
        }

        is_op = lambda x: x in operators.keys()

        for token in tokens:

            if is_op(token):
                # is operator
                right = stack.pop()
                left = stack.pop()
                stack.append(operators[token](left, right))
            else:
                # is number
                stack.append(int(token))

        return stack[-1]

            
        