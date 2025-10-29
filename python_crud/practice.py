
def practice():
    list_ = []

    for i in range(0,10):
        list_.append(i)
    
    list_.extend([11])

    list_.insert(-1,15)

    print(list_)
    list_[10] = 121
    print(list_)

    dict_ = dict({})

    dict_["apple"] = "yes"
    dict_["apple2"] = "no"

    print(dict_)

    dict_['apple'] ='no'

    print(dict_)

    print(dict_.get('apple'))
    dict_.pop('apple')
    # print(dict_.get('apple'))

    print(dict_)

    del dict_


    # print(dict_)

    set_ = set({})

    set_.add(2)

    print(set_)

    set_.update([2,12])
    # set_.update([2,12])

    print(set_)

    tuple_ = 1,2,3 

    print(type(tuple_))

    # tuple_[0] = 21
    x = 3
    val = lambda x : x * 2
    # val(x)
    print(x)
    print(val(x))





    


if __name__ == '__main__':
    practice()
