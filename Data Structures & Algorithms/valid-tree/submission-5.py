class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if n == 1:
            return True
            
        if len(edges) < n - 1 or len(edges) == 0:
            return False

        def dfs(prev, i):
            if i in visiting:
                return True
            
            if i in seen:
                return False

            visiting.add(i)

            if i not in mem:
                return True

            for node in mem[i]:
                if node not in seen and node != prev:
                    if dfs(i, node):
                        return False
            
            visiting.remove(i)
            seen.add(i)
            return False
        
        mem = {}

        for edge in edges:
            node1 = edge[0]
            node2 = edge[1]
             
            mem[node1] = mem.get(node1, [])
            mem[node1].append(node2)
            mem[node2] = mem.get(node2, [])
            mem[node2].append(node1)
            

        visiting = set()
        seen = set()

        for node in range(n):
            if dfs(node, node):
                return False

        return True

