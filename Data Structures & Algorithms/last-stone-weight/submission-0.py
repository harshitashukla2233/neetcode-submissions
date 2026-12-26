class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        def heavstones(arr):
            highest = float("-inf")
            sechighest = float("-inf")
            for i in range (0, len(arr)):
                if arr[i] > highest:
                    sechighest = highest
                    highest = arr[i]
                elif arr[i] > sechighest:
                    sechighest = arr[i]
            return highest, sechighest

        while len(stones) > 1:
            x,y = heavstones(stones)
            stones.remove(x)
            stones.remove(y)
            if x!=y:
                stones.append(x - y)
        return stones[0] if stones else 0
                
        




        