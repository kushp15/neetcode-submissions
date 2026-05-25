class Solution:
    def trap(self, height: List[int]) -> int:
        
        max_height = max(height)
        min_height = min(height)

        l, r = 0, len(height) - 1

        water = 0

        for index, a in enumerate(height):
            
            if (index) == len(height):
                break
            
            if index == 0:
                continue

            left = self.get_prefix(height, index)
            right = self.get_sufix(height, index)

            current_water_level = min(left , right) - height[index]

            if current_water_level > 0:
                water += current_water_level
            print(index, a, current_water_level, left, right)

        
        return water

    def get_prefix(self, arr, i):

        l = i - 1
        max_len = -1
        while l >= 0:
            if arr[l] > max_len:
                max_len = arr[l]
            l -= 1

        return max_len



    def get_sufix(self, arr, i):
        r = i + 1
        max_len = -1
        while r < len(arr):
            if arr[r] > max_len:
                max_len = arr[r]
            r += 1

        if max_len == -1:
            return arr[i]

        return max_len
            
            


        