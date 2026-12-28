class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        b = [0] * n

        reach = -1
        for i in range(n):
            if lights[i] != 0:
                reach = max(reach, i + lights[i])
            if reach >= i:
                b[i] = 1

        reach = n + 1
        for i in range(n - 1, -1, -1):
            if lights[i] != 0:
                reach = min(reach, i - lights[i])
            if reach <= i:
                b[i] = 1

        ans = 0
        cnt = 0

        for i in range(n):
            if b[i] == 1:
                if cnt:
                    ans += (cnt - 1) // 3 + 1
                cnt = 0
            else:
                cnt += 1

        if cnt:
            ans += (cnt - 1) // 3 + 1

        return ans