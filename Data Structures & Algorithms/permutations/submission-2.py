class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:


        permutation = []
        result = []

        def dfs():

            if len(permutation) == len(nums):
                result.append(permutation[:])
                return

            
            for num in nums:
                if num not in permutation:

                    permutation.append(num)
                    dfs()
                    permutation.pop()
        
        dfs()
        return result
        
        
            
        