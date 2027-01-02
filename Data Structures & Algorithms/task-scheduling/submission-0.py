class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq=Counter(tasks)
        mx=max(freq.values())
        count=sum(1 for v in freq.values() if v==mx)
        return max(len(tasks),(mx-1)*(n+1)+count)