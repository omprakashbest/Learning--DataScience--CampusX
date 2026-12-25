"""
-> Solving Questions With Brainpower

You are given a 0-indexed 2D integer array questions where quest[i] = [pointsi, brainpoweri].

The array describes the questions of an exam, where you have to process the questions in order (i.e., starting from question 0) and 
make a decision whether to solve or skip each question. Solving  question i will earn you pointsi points but you will be unable to 
solve each of the next brainpoweri questions. if you skip question i, you get to make the decision on the next question.

•  For example, given questions = [[3, 2], [4, 3], [4, 4], [2, 5]]:
    • if question 0 is solved, you will earn 3 points but you will be unable to solve questions 1 and 2. 
    • if instead, question 0 is skipped and question 1 is solved, you will earn 4 points but you will be unable to solve questions 
    2 and 3.
    
Return the maximum points you can earn for the exam.

"""

class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        
        dp = {}
        
        def dfs(i):
            if i >= len(questions):
                return 0
            
            if i in dp:
                return dp[i]
            
            dp[i] = max(
                    dfs(i + 1), # skip question
                    questions[i][0] + dfs(i + 1 + questions[i][1]) # solve current question
                )  
            return dp[i]
        
        return dfs(0)
            
            
obj = Solution()
questions = [[3,2],[4,3],[4,4],[2,5]]
print(obj.mostPoints(questions))