class Solution:
    def minimizeTheDifference(self, mat: List[List[int]], target: int) -> int:
        dp = {0}

        for row in mat:
            new_dp = set()

            for total in dp:
                for num in row:
                    new_dp.add(total + num)

            dp = new_dp

        return min(abs(total - target) for total in dp)