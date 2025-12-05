members = []

def add_memeber(id,name,plan):
    try:
        for i in members:
            if i['id'] == id:
                print(f"Error: Member with ID {id} already exists.")
                return 
        if not ((name[0] == '"' and name[len(name)-1] == '"') and (plan[0] == '"' and plan[len(plan) - 1] == '"')):
            print('Error: Invalid input format. Invalid input format for Name/Plan.')
            return 
        member = {
            'id' : id,
            'name' : name,
            'plan' : plan 
        }
        members.append(member)
        print(f'Added member: "{name}"" (ID: {id}, Plan: {plan})')
    except Exception as e:
        print(e)

def show_members():
    try:
        if(len(members) == 0):
            print('No members found.')
            return 
        print('Members List:')
        for member in members:
            print(f"\"{member['name']}\" (ID: {member['id']}, Plan: {member['plan']})")
    except Exception as e:
        print(e)

def update_member(id,new_plan):
    try:
        if( new_plan[0] != '"' and ne)
    except Exception as e:
        print(e)

def gym_management():
    while(True):
        option = input()
        if option == '1':
            id = int(input())
            name = input()
            plan = input()
            add_memeber(id,name,plan)
        elif option == '2':
            show_members() 
        else:
            break
    
if __name__ == '__main__':
    gym_management()