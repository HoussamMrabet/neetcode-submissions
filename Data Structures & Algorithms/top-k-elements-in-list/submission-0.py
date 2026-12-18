class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbers = defaultdict(int)

        for num in nums:
            numbers[num] += 1
        
        freqSortedEl = sorted(numbers, key=numbers.get, reverse=True)

        return freqSortedEl[:k]