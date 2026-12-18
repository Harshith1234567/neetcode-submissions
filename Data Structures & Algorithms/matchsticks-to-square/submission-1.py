class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        s=sum(matchsticks)
        t=s//4

        if s%4 != 0 or t<max(matchsticks):
            return False

        

        matchsticks.sort(reverse=True)

        dp={(0,0,0,0)}
        for x in matchsticks:
            nxt=set()
            for a,b,c,d in dp:
                for side in range(4):
                    sides=[a,b,c,d]
                    sides[side]+=x
                    if sides[side]<=t:
                        nxt.add(tuple(sorted(sides)))

            dp=nxt
            if not dp:
                return False

        return (t,t,t,t) in dp
        