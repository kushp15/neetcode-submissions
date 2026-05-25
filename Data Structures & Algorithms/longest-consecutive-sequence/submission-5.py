class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        data = sorted(set(nums))
        last = -999999999999999
        seq = 1
        temp_list = set()

        if len(nums) == 0:
            return 0

        for current in data:

            if last + 1 == current:
                seq += 1
            else:
                seq = 1
            
            temp_list.add(seq)
            last = current
        
        print(sorted(temp_list, reverse = True))

        return sorted(temp_list, reverse = True)[0]