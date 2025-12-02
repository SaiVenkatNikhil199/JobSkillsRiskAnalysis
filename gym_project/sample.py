members = []

def add(id,name,plan):
    try:
        for member in members:
            if member['id'] == id:
                print(f"Mmber already exists :'{id}' ")
                return 
        member = {
            'id' : id,
            'name' : name,
            'plan' : plan
        }

        members.append(member)
        print('Gym member added successfully')

    except Exception as e:
        print(e)

def main():

    while(True):
        data = input() # 1 123 sai premium --> ['1','123','sai','premium']
        option = data.split(' ')[0]
        rest = data.split(' ')[1:]

        # print(option)
        # print(rest)
        # print(rest[1])
        if option == '1':
            # print('add operation')
            id = int(rest[0])
            # print(id)
            name = rest[1]
            plan = rest[2]
            add(id,name,plan)
        elif option == 'exit':
            break

if __name__ == '__main__':
    main()