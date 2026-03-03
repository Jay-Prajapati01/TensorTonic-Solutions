def ordinal_encoding(values, ordering):
    
    encoded = []
    
    for val in values:                 # iterate through values
        for i in range(len(ordering)): # iterate through ordering
            if val == ordering[i]:     # compare
                encoded.append(i)      # store index
                break                  # stop once found
    
    return encoded