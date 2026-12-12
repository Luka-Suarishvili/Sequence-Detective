import math 

"""gets data and checks it reliabylity"""
def get_data():
   
    while True: 
        user_input = input("Enter a Sequence of numbers: ")

        try:
            sequence_values= user_input.split(",")
            sequence_values = list(map(int, sequence_values))

            if len(sequence_values)<2  : 
                raise ValueError("needs to be more than one")
            
            return sequence_values

        except ValueError as e :
            print(f"Error:  {e}")
            print("Please try again. \n")
            


def arithmatic_progression(sequence):

    # THE FORMULA a_n = a_1 + (n - 1)d
    
    #create a table with n beeing key and seq_valye beeing value
    seq_table= dict()
    n=1
    for i in sequence:
        seq_table[n]=i
        n=n+1


    a_1 = seq_table[1]
    #the common difrence 
    d = seq_table[2]- a_1

    #check if it is an arithmatc progression 
    for n in range(2 , len(seq_table)):
        if seq_table[n+1] -seq_table[n] != d :
            return False , "Not an arithmatic progression"

    offset = a_1- d
    if offset > 0:
        formula = f"a_n = {d}n + {offset}"
    elif offset < 0:
        formula = f"a_n = {d}n - {abs(offset)}"
    else:
        formula = f"a_n = {d}n"

    return True, formula


def geometric_progression(sequence):
    # THE FORMULA  a_n = a_1 * r^(n - 1)

    #create a table with n beeing key and seq_valye beeing value
    seq_table= dict()
    n=1
    for i in sequence:
        seq_table[n]=i
        n=n+1

    a_1 = seq_table[1]
    if a_1 == 0:
        return False, "Not a geometric progression (first term is zero)."
    
    # find the common ration r 
    r = seq_table[2] / a_1

     # 2. Check if all consecutive terms share the exact same ratio
    for n in range(2, len(seq_table)):
        if seq_table[n] == 0:
            return False, "Not a geometric progression."
        if not math.isclose(seq_table[n + 1] / seq_table[n], r):
            return False, "Not a geometric progression."

    # 3. Format the formula: a_n = a_1 * r^(n - 1)
    # Clean up .0 if r is a whole number (e.g., 2.0 -> 2)
    r_display = int(r) if r.is_integer() else r
    formula = f"a_n = {a_1} * ({r_display})^(n - 1)"

    return True, formula


''' find out what kind of progression is it and find out the formuola '''
def main():
    sequence= get_data()

    result = arithmatic_progression(sequence)
    
    if result[0]:
        print("this looks like a Arithmatic Progression ")
        print(f"formula for it {result[1]}")
    else :
        print(result[1])
        print("Trying geometric progression")
        result = geometric_progression(sequence)

        if result[0]:
            print("this looks like a Geometric Progression ")
            print(f"formula for it {result[1]}")
        else:
            print(result[1])


if __name__ == "__main__":
    main()