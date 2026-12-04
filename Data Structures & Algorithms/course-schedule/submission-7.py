class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        mem = {}

        for prerequisite in prerequisites:
            if prerequisite[0] not in mem.keys():
                mem[prerequisite[0]] = [prerequisite[1]]
            else:
                mem[prerequisite[0]].append(prerequisite[1])

        def dfs(i):
            if i in visiting:
                return True
            visiting.add(i)
            if i not in mem:
                seen.add(i)
                visiting.remove(i)
                return False
            for item in mem[i]:
                if item not in seen:
                    if dfs(item):
                        return True
            visiting.remove(i)
            seen.add(i)
            return False
        
        seen = set()
        visiting = set()

        for i in range(numCourses):
            if i not in mem:
                continue
            if dfs(i):
                return False
            
        return True
                    

 