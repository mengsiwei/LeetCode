# Last updated: 12/29/2026, 3:28:47 PM
# graph, queue
1class Solution(object):
2    def canFinish(self, numCourses, prerequisites):
3        """
4        :type numCourses: int
5        :type prerequisites: List[List[int]]
6        :rtype: bool
7        """
8        
9        # indegree 
10        indegree = [0] * numCourses
11
12        # adj
13        graph = [[] for _ in range(numCourses)]
14
15        for after, pre in prerequisites:
16            graph[pre].append(after)
17            indegree[after] += 1
18
19        queue = deque()
20        for i in range(len(indegree)):
21            if indegree[i]==0:
22                queue.append(i)
23        
24        while queue:
25            cur_class = queue.popleft()
26            for after in graph[cur_class]:
27                indegree[after] -= 1
28                if indegree[after] == 0:
29                    queue.append(after)
30
31        for item in indegree:
32            if item !=0:
33                return False
34        
35        return True
36
37
38