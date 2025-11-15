class height_check:

    def __init__(self,height):
        self.height = height 

    def __gt__(self,other):
        if self.height > other.height :
            print('Yes the heoight is greater')
            # return 
        else:
            print('No the height is still small')


obj1 = height_check(10)

obj2 = height_check(20) 


print(obj1 < obj2)