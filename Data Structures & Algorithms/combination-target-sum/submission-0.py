class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        combination = []
        result = []

        def dfs(i,suma):

            if suma == target:
                result.append(combination[:])
                return
            if suma > target:
                return
            if i  == len(nums):
                return
            
            combination.append(nums[i])

            dfs(i, suma + nums[i])

            combination.pop()

            dfs(i +1, suma)
        
        dfs(0,0)
        return result