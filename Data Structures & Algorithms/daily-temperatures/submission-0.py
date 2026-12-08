class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        answer = [0] * len(temperatures)
        stack: list[int] = []
        for i, temp in enumerate(temperatures):

            if len(stack) == 0:
                stack.append(i)
                continue

            while len(stack) > 0 and temp > temperatures[stack[-1]]:
                c = stack.pop()
                answer[c] = abs(i - c)

            stack.append(i)

        return answer

            
