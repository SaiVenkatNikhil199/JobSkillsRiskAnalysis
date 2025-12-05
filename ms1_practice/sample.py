members = []

def add_memeber(id,name,plan):
    try:
        for i in members:
            if i['id'] == id:
                print(f"Error: Member with ID {id} already exists.")
                return 
        if type(name) != str or type(plan) != str:
            print('Error: Invalid input format. Invalid input format for Name/Plan.')
            return 
        member = {
            'id' : id,
            'name' : name,
            'plan' : plan 
        }
        
    except Exception as e:
        print(e)


def gym_management():
    pass