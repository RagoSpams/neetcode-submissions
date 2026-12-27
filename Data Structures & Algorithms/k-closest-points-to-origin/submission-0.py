class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        distances = []
        for i, n in enumerate(points):
            distances.append((n[0] ** 2 + n[1] ** 2, n))
        
        results = []
        distances.sort()
        for j in distances:
            results.append(j[1])
            if len(results) >= k:
                return results


       

