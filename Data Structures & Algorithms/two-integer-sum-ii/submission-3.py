class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        values = set()

        for index_i, i in enumerate(numbers, start = 1):
            for index_j, j in enumerate(numbers, start = 1):
                if index_i != index_j:
                    if i + j == target:
                        values.add(index_i)
                        values.add(index_j)
        
        return sorted(list(values))