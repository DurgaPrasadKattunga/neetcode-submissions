class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        map = {}

        for i, x in enumerate(nums):
            if x in map:
                if i - map[x] <= k:
                    return True
            map[x] = i
            
        return False
        