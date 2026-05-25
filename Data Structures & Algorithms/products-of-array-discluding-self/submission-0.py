class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        for index_i, i in enumerate(nums):
            value = 1
            for index_j, j in enumerate(nums):
                if index_j != index_i:
                    value *= j

            output.append(value)

        return output
