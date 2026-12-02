class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums1 = nums.copy()
        nums2 = nums.copy()
        n = len(nums)
        for i in range(1, n):
            nums1[i] *= nums1[i-1]
        for i in range(n-2,-1,-1):
            nums2[i] *= nums2[i+1]
        ans = [nums2[1]]
        for i in range(1,n-1):
            ans.append(nums1[i-1]*nums2[i+1])
        ans.append(nums1[n-2])
        return ans