class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        def dfs(i):
            seen.add(i)

            if i in visit:
                return

            if len(mem[i]) == 0:
                return

            visit.add(i)

            for node in mem[i]:
                if node not in seen:
                    dfs(node)
            
            visit.remove(i)
            return

            

        mem = [[] for _ in range(n)] 

        for edge in edges:
            a = edge[0]
            b = edge[1]

            mem[a].append(b)
            mem[b].append(a)

        seen = set()
        visit = set()
        count = 0

        for i in range(n):
            if i not in seen:
                count += 1
                dfs(i)

        return count