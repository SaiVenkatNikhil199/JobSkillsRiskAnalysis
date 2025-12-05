members = []

def add_memeber(id,name,plan):
    try:
        for i in members:
            if i['id'] == id:
                print(f"Error: Member with ID {id} already exists.")
                return 
        if :
            print('Error: Invalid input format. Invalid input format for Name/Plan.')
            return 
        member = {
            'id' : id,
            'name' : name,
            'plan' : plan 
        }
        members.append(member)
        print(f"Added member: '{name}' (ID: {id}, Plan: {plan})")
    except Exception as e:
        print(e)


def gym_management():
    option = input()
    if option == '1':
        id = int(input())
        name = input()
        plan = input()

        add_memeber(id,name,plan)
    


if __name__ == '__main__':
    gym_management()