class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """
        n=len(grid)
        count={}

        for i in range(n):
            for j in range(n):

                if(grid[i][j] not in count):
                    count[grid[i][j]]=0
                
                count[grid[i][j]]+=1

        repeat,miss=0,0
        for num in range(1,n*n+1):
            if num not in count:
                miss=num
            elif(count[num]==2):
                repeat=num
        
        return [repeat,miss]
