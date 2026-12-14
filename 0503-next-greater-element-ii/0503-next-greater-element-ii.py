class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n=len(nums)
        result=[-1]*n
        stack=[]
        

        for i in range(2*n):
            index=i%n

            while stack and nums[index]>nums[stack[-1]]:
                prev=stack.pop()
                result[prev]=nums[index]
            
            if i<n:
                stack.append(index)
        
        return result