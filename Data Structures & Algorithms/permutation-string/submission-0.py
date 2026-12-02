class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count1 = {}
        count2 = {}
        for x in s1:
            count1[x] = count1.get(x, 0) + 1
        for i in range(len(s1)):
            count2[s2[i]] = count2.get(s2[i], 0) + 1
        if count1 == count2:
            return True
        left = 0
        for right in range(len(s1), len(s2)):
            count2[s2[right]] = count2.get(s2[right], 0) + 1
            old = s2[left]
            count2[old] -= 1
            if count2[old] == 0:
                del count2[old]
            left += 1
            if count1 == count2:
                return True
        return False
