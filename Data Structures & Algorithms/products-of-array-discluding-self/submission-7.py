class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # if there is more than one zero then all output are zeros 
        # if there is one zero then all outputs are zero except for zero index in nums
        # if there is no zeros then there wont be zeros in output}


        # brute force solution would be count all the zeros, calculate total product of every nr in nums except the eventual zeros, and then remember the zero index(not nessesary)
        # then if check how many zeros there is, if none then go through the nums and divide calculated product by number and return this new list
        # if there are zeros then return 0 filled list by [0] * len(nums) else if there is one zero then return list filled wih zeros and product in place where zero was.

        # this solution would have o(n) time complexity i suppose, and o(n) space complexity but we use division operation.



        # second option is:
        '''
        i can tell they want me to use prefix or suffix table, not sure tho how. 

        so prefix list would have on i-th element the product of all previous items excluding the ith element
        so for the input 1, 2, 4, 6 prefix table would be [1, 1, 2, 8]
        i could also create sufix table and it would be [48, 24, 6, 1]
        so the final output query would  be - sufix times prefix right?
        '''

        n = len(nums)
        prefix = [0]*n
        sufix = [0]*n

        prefix[0] = 1
        sufix[n - 1] = 1
        output = []
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]
            sufix[n-i-1] = sufix[n-i] * nums[n-i]

        for i in range(n):
            output.append(prefix[i]*sufix[i])


        return output