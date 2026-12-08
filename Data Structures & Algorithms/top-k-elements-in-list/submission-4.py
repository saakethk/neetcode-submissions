class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_map: dict = {}
        for num in nums:
            if num not in dict_map:
                dict_map[num] = 0
            dict_map[num] += 1
        print(dict_map)
        sorted_dict = {k: v for k, v in sorted(dict_map.items(), key=lambda item: item[1], reverse=True)}
        print(sorted_dict.keys())
        return list(sorted_dict.keys())[:k]
        