# Last updated: 12/29/2026, 2:26:13 PM
class Solution(object):
    def findMinArrowShots(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """

        if not points:
            return 0
        # sort
        points.sort(key = lambda x: x[0])

        count = 1

        for i in range(1, len(points)):
            if points[i][0] > points[i-1][1]:
                count += 1
            else:
                points[i][1] = min(points[i][1], points[i-1][1])
    
        return count
        # 



