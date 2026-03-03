def ordinal_encoding(values, ordering):
    
    encoded = []
    
    for val in values:                 
        for i in range(len(ordering)): 
            if val == ordering[i]:     
                encoded.append(i)      
                break                  
    
    return encoded