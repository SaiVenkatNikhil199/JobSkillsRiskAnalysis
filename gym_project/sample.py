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
        rest = data.split('')[1:]
        print(rest[1])
        if option == '1':
            id = int(rest[1])
            name = rest[2]
            plan = rest[3]
            add(id,name,plan)
        elif option == 'exit':
            break

if __name__ == '__main__':
    main()