emps = {}

def add_emp(id,name,salary):
    try:
        for emp_id in emps.keys():
            if emp_id == id:
                print('Employee already exists')
                return 
        
        emps[id] = {
            'name' : name,
            'salary' : salary
        }
        print('Employee added successfully')
    except Exception as e:
        print(e)

