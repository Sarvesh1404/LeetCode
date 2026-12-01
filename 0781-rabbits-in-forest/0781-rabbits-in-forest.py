
class Solution:
    def numRabbits(self, answers):

        count = {}

        total = 0

        for x in answers:

            if x not in count:
                count[x] = 0

            count[x] += 1

        for x in count:

            group_size = x + 1

            groups = (count[x] + group_size - 1) // group_size

            total += groups * group_size

        return total
