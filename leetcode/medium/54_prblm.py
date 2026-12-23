"""
-> Dota2 Senate 

In the world of Dota2, there are two parties: the Radiant and the Dire. The Dota2 senate consists of senators coming from two parties. Now the senate wants to make a decision about a change in the Dota2 game. The voting for this change is a round-based procedure. In each round, each senator can exercise one of the two rights:

1. Ban one senator's right: A senator can make another senator lose all his rights in this and all the following rounds.

2. Announce the victory: If this senator found the senators who still have rights to vote are all from the same party, he can announce the victory and decide on the change in the game

Given a string senate representing each senator's party belonging. The character 'R' and 'D' represent the Radiant party and the Dire party. Then if there are n senators, the size of the given string will be n.

The round-based procedure starts from the first senator to the last senator in the given order. This procedure will last until the end of voting. All the senators who have lost their rights will be skipped during the procedure.

Suppose every senator is smart enough and will play the best strategy for his own party. Predict which party will finally announce the victory and change the Dota2 game. The output should be "Radiant" or "Dire".

"""

from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate = list(senate)
        # Queue each party's senators by their turn index (D = Dire, R = Radiant).
        D, R = deque(), deque()
        
        for i, c in enumerate(senate):
            if c == 'D':
                D.append(i)
            else:
                R.append(i)
                
        # The senator with the earlier turn bans the next opponent.
        # Adding len(senate) schedules the survivor's turn in the next round.
        while D and R:
            if D[0] < R[0]:
                D.append(D.popleft() + len(senate))
                R.popleft()
            else:
                R.append(R.popleft() + len(senate))
                D.popleft()
            
        # Only one party still has senators who can vote.
        return "Radiant" if R else "Dire"
    
obj = Solution()
senate = "RDD"
print(obj.predictPartyVictory(senate))
