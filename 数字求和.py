""""用户输入数字"""
nums1=input("Please tell me the first number:")
nums2=input("Please tell me the second number:")

sum=float(nums1) + float(nums2)
print(sum)

#下面简化代码
print('两数之和为%.1f'%(float(input('输入第一个数字')) + float(input('输入第二个数字'))))