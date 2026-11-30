class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums) + 1)] 
        count = {}
        result = []

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        for number, fre in count.items():
            freq[fre].append(number)
        

        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                result.append(n)
                if k == len(result):
                    return result
