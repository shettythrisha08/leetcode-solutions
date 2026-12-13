class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result=[]
        stack=[]
        next_gen={}

        for num in nums2:
            while stack and num >stack[-1]:
                next_gen[stack[-1]]=num
                stack.pop()
                
            stack.append(num)
        
        for num in nums1:
            result.append(next_gen.get(num,-1))
        
        return result