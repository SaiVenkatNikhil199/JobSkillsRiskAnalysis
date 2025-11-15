class height_check:

    def __init__(self,height):
        self.height = height 

    def __gt__(self,other):
        if other.