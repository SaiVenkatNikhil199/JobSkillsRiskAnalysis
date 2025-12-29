try:
    # print(1+2)
    with open('data.txt','r') as f:
        data = f.read()
        print(data)
except (FileNotFoundError) as e:
    print("This is a file error")
except ZeroDivisionError as zero:
    print(zero)
else:
    print('File closed')
finally:
    print('resources closed')





print('Hello world')