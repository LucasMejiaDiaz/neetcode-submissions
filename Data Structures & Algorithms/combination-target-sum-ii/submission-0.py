class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        combinations =  []
        result = []
        candidates.sort()

        def dfs(i , suma):
            if suma == target:
                result.append(combinations[:])
                return
            if suma > target:
                return
            if i == len(candidates):
                return
            
            combinations.append(candidates[i])
            dfs(i + 1 ,  suma + candidates[i])

            combinations.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1 
            dfs(i + 1 , suma)
        
        dfs(0,0)
        return result

        