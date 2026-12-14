class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        result = [1]*len(nums)

        left_product = 1

        for i in range(len(nums)):
            result[i] *= left_product
            left_product *= nums[i]
        
        right_product = 1

        for i in range(len(nums)-1, -1, -1):
            result[i] *= right_product
            right_product *= nums[i]
        return result













        # result = [1]*len(nums)

        # left_product = 1

        # for i in range(len(nums)):
        #     result[i] *= left_product
        #     left_product *= nums[i]
        
        # right_product = 1

        # for i in range(len(nums)-1, -1, -1):
        #     result[i] *= right_product
        #     right_product *= nums[i]
        # return result



















        # result = [1]*len(nums)

        # left_product = 1

        # for i in range(len(nums)):
        #     result[i] *= left_product
        #     left_product *= nums[i]
        
        # right_product = 1

        # for i in range(len(nums)-1, -1, -1):
        #     result[i] *= right_product
        #     right_product *= nums[i]
        # return result


















        # # it's practiceeee timeeeeeee
        # result = [1]*len(nums)

        # left_product = 1

        # for i in range(len(nums)):
        #     result[i] *= left_product
        #     left_product *= nums[i]
        
        # right_product = 1

        # for i in range(len(nums)-1, -1, -1):
        #     result[i] *= right_product
        #     right_product *= nums[i]
        # return result

















        # # weekly practice - 18 october

        # result = [1]*len(nums)

        # left_product = 1

        # for i in range(len(nums)):
        #     result[i] *= left_product
        #     left_product *= nums[i]
        
        # right_product = 1

        # for i in range(len(nums)-1, -1, -1):
        #     result[i] *= right_product
        #     right_product *= nums[i]
        # return result


















        # # Practice session time, 11 oct week

        # result = [1]*len(nums)

        # left_product = 1

        # for i in range(len(nums)):
        #     result[i] *= left_product
        #     left_product *= nums[i]

        
        # right_product = 1

        # for i in range(len(nums)-1, -1, -1):
        #     result[i] *= right_product
        #     right_product *= nums[i]
        
        # return result














        # /// LET'S DO IT THIS SECOND TIME THEN WE'LL MOVE ON WITH NEW EXERCISES/QUESTIONS..

        # answer = [1] * len(nums)

        # # let's track out POL(product of everything on the left hehee...)
        # left_product = 1

        # for i in range(len(nums)):
        #     answer[i] = left_product
        #     left_product *= nums[i]

        # # now come's POR (product of everything to the righty....)
        # right_product = 1

        # for i in range(len(nums) - 1, -1, -1):
        #     answer[i] *= right_product
        #     right_product *= nums[i]
        
        # # && here's your official answer is!!!!!!
        # return answer














        # answer = [1] * len(nums)

        # left_product = 1

        # for i in range(len(nums)):
        #     answer[i] = left_product
        #     left_product *= nums[i]

        # right_product = 1

        # for i in range(len(nums) - 1, -1, -1):
        #     answer[i] *= right_product
        #     right_product *= nums[i]
            
        # return answer




