class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict = {}
        for index in nums:
            if index in count_dict.keys():
                count_dict[index] += 1
            else:
                count_dict[index] = 1
        
        num_list = []
        
        for i in range(k):
            max_num = 0
            key = 0
            for keys, value in count_dict.items():
                if value > max_num:
                    max_num = value
                    key = keys
            
            num_list.append(key)
            count_dict[key] = 0
        

        return num_list