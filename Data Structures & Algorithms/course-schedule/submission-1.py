class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        visited = set()

        def dfs(course):
            # base case 1: loop
            if course in visited:
                return False

            # base case 2: no prereqs
            if preMap[course] == []:
                return True

            # add this course to our "path"
            visited.add(course)

            # run dfs on all the prereqs
            for prereq in preMap[course]:
                if dfs(prereq) == False:
                    return False

            visited.remove(course)
            preMap[course] = []

            return True

        
        for course in range(numCourses):
            if dfs(course) == False:
                return False

        return True