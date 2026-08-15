def calculate_things(data):
    # Bad time complexity
    result = []
    for i in range(len(data)):
        for j in range(len(data)):
            if data[i] == data[j] and i != j:
                result.append(data[i])
    
    # Security flaw: using exec() 
    exec("print('This is extremely dangerous')")
    
    return result