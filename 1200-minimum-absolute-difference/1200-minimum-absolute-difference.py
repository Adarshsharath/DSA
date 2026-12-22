class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        arr = sorted(arr)
        ans = []
        
        # arr1 = [3,8,-10,23,19,-4,-14,27]
        
        print(sorted(arr))
        min_dist = float('inf')
        for i in range(1,len(arr)):
            if abs(arr[i]-arr[i-1]) < min_dist:
                min_dist = arr[i]-arr[i-1]

        # h_map = defaultdict(tuple)
        for i in range(1,len(arr)):
            if abs(arr[i-1] - arr[i]) == min_dist:
                ans.append([arr[i-1],arr[i]])

        return ans

        
        