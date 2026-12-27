class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []
        open_count = 0
        close_count = 0

        def backtrack():
            nonlocal open_count, close_count

            if open_count == n and close_count == n:
                result.append("".join(path))
                return 
            
            if open_count < n:
                path.append('(')
                open_count+=1

                backtrack()

                open_count-=1
                path.pop()

            if close_count < open_count:
                path.append(')')
                close_count+=1

                backtrack()
                
                close_count-=1
                path.pop()


        backtrack()

        return result

        