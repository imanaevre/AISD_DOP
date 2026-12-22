class Solution:
    def findOrder(self, numCourses, prerequisites):
        next_courses = [[] for _ in range(numCourses)]
        needed = [0] * numCourses
        for course, before in prerequisites:
            next_courses[before].append(course)
            needed[course] += 1
        order = [v for v, degree in enumerate(needed) if degree == 0]
        for v in order:
            for u in next_courses[v]:
                needed[u] -= 1
                if needed[u] == 0:
                    order.append(u)
        return order if len(order) == numCourses else []

    def canFinish(self, numCourses, prerequisites):
        return len(self.findOrder(numCourses, prerequisites)) == numCourses
