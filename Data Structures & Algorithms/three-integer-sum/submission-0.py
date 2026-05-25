class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()

        ans = []

        print(nums)

        for i, a in enumerate(nums):
            
            if a > 0:
                break
            
            l , r = i + 1, len(nums) - 1

            while l < r:
                sum_ = a + nums[l] + nums[r]

                if sum_ < 0:
                    l += 1
                elif sum_ > 0:
                    r -= 1
                else:
                    b = [a, nums[l], nums[r]]
                    b.sort()
                    if b not in ans:
                        ans.append(b)
                    l += 1
                    r -= 1


        return ans
