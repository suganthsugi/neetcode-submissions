class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        mstk = []
        res = [0 for x in temperatures]
        for i in range(len(temperatures)-1, -1, -1):
            x=temperatures[i]
            while len(mstk)>0 and mstk[-1][0] <= x:
                mstk.pop()
            
            if len(mstk) == 0:
                res[i] = 0
                mstk.append([x, i])
            else:
                res[i] = mstk[-1][1] - i
                mstk.append([x, i])
        
        return res