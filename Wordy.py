"""Program that takes a given written mathematical equation and solves it, supports subtraction, addition, multiplication and division
Must be formatted as [What is {int1} {operation1} {int2}?] and so one"""

def is_integer(string):
    """Checks if value is an integer and returns a boolean value"""
    try:
        int(string)
        return True
    except ValueError:
        return False

def number_parser(question_list):
    """Parses a list of integers into a single string separated by spaces"""
    integer_list = []
    for index, character in enumerate(question_list):
        if is_integer(character) or question_list[index] == " ":
            if question_list[index - 1]  == "-":
                integer_list.append(f"-{question_list[index]}")
            else:
                integer_list.append(question_list[index])
    integer = "".join(integer_list)
    return integer.split()

def number_separator(numbers_list):
    """##Combines string contents dynamically into lists and returns values for each new integer variable"""
    if len(list(numbers_list)) == 5:
        int1, int2, int3, int4, int5 = numbers_list
        return int1, int2, int3, int4, int5
    if len(list(numbers_list)) == 4:
        int1, int2, int3, int4 = numbers_list
        return int1, int2, int3, int4
    if len(list(numbers_list)) == 3:
        int1, int2, int3 = numbers_list
        return int1, int2, int3
    if len(list(numbers_list)) == 2:
        int1, int2 = numbers_list
        return int1, int2
    if len(list(numbers_list)) == 1:
        int1 = numbers_list[0]
        return int1
    return None
    
def operations(question):
    """##Parses operations from string and returns a list of operations and their "raw" values to be used in error checking"""
    operations_list = []
    raw_operations_list = []
    question_token_list = question.split(" ")
    for tokens in question_token_list:
        if tokens == "minus":
            operations_list.append("-")
            raw_operations_list.append("minus")
        if tokens == "plus":
            operations_list.append("+")
            raw_operations_list.append("plus")
        if tokens == "multiplied":
            operations_list.append("*")
            raw_operations_list.append("multiplied by")
        if tokens == "divided":
            operations_list.append("/")
            raw_operations_list.append("divided by")
        if "cubed" in question:
            raise ValueError("unknown operation")
    return operations_list, raw_operations_list

def perform_operation(operation_list, integer_list):
    """##Performs the operations in the order they appear in the string because exercism doesn't believe in PEMDAS"""
    for index, operation in enumerate(operation_list):
        if operation == "-":
            integer_list[index + 1] = integer_list[index] - integer_list[index + 1]
        if operation == "+":
            integer_list[index + 1] = integer_list[index] + integer_list[index + 1]
        if operation == "*":
            integer_list[index + 1] = integer_list[index] * integer_list[index + 1]
        if operation == "/":
            integer_list[index + 1] = integer_list[index] / integer_list[index + 1]
    if int(integer_list[-1]) == integer_list[-1]:    
        return int(integer_list[-1])
    return integer_list[-1]

def answer(question):
    """##Parsing individual numbers in question
    ##Parsing operations and translating to code
    ##Operations: addition (plus), subtraction (minus), multiplication (multiplied by), division (divided by)
    ##Make error checking for syntax errors and non-inlcuded operations"""
    question_list = list(question)
    number_of_integers = len(number_parser(question_list))
    numbers = number_separator(number_parser(question_list))
    operations_list, raw_operations_list = operations(question)
    
    if len(operations_list) > number_of_integers or len(operations_list) == number_of_integers:
        raise ValueError("syntax error")
    if number_of_integers > len(operations_list) + 1:
        raise ValueError("syntax error")
    
    if number_of_integers == 5:
        int1, int2, int3, int4, int5 = numbers
        numbers = [int(int1), int(int2), int(int3), int(int4), int(int5)]
        if question == str(f"What is {int1} {raw_operations_list[0]} {int2} {raw_operations_list[1]} {int3} {raw_operations_list[2]} {int4} {raw_operations_list[3]} {int5}?"):
            return perform_operation(operations_list, numbers)
        raise ValueError("syntax error")
    if number_of_integers == 4:
        int1, int2, int3, int4 = numbers
        numbers = [int(int1), int(int2), int(int3), int(int4)]
        if question == f"What is {int1} {raw_operations_list[0]} {int2} {raw_operations_list[1]} {int3} {raw_operations_list[2]} {int4}?":
            return perform_operation(operations_list, numbers)
        raise ValueError("syntax error")
    if number_of_integers == 3:
        int1, int2, int3 = numbers
        numbers = [int(int1), int(int2), int(int3)]
        if question == str(f"What is {int1} {raw_operations_list[0]} {int2} {raw_operations_list[1]} {int3}?"):
            return perform_operation(operations_list, numbers)
        raise ValueError("syntax error")
    if number_of_integers == 2:
        int1, int2 = numbers
        numbers = [int(int1), int(int2)]
        if question == str(f"What is {int1} {raw_operations_list[0]} {int2}?"):
            return perform_operation(operations_list, numbers)
        raise ValueError("syntax error")
    if number_of_integers == 1:
        int1 = numbers
        numbers = [int(int1)]
        if question == str(f"What is {int1}?"):
            return int(int1)
        raise ValueError("syntax error")
    raise ValueError("syntax error")
    
    

print(answer("What is 3 multiplied by 6 minus 2 divided by 4 plus 11?"))