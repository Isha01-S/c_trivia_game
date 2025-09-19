'''different components for this game'''
#list of questions
#store the answers of those questions
#randomly pick questions
#asks the questions
#see if the answer is correct
#keep track of the score
#tell the user their score

import random  #for randomly picking up the questions
import signal  #signal module lets you set an alarm(timeout)

#timeout handler
def timeout_handler(signum,frame):
    raise TimeoutError #raise keyword used to throw an exception

#register handler
signal.signal(signal.SIGALRM, timeout_handler)

# using dictionary(question is key & answer is value)
questions = {
    "Who is the father of C language?": "Ritchie",
    "Year when C language was developed?": "1972",
    "File extension of a C program?": "c",
    "Default return type of functions in C?": "int",
    "Single-line comment symbol in C?": "//",
    "Multi-line comment symbol in C?": "/* */",
    "Keyword to define a constant?": "const",
    "Keyword to define macros?": "define",
    "Header file for printf?": "stdio.h",
    "Operator to get address of variable?": "&",
    "Operator to access value from pointer?": "*",
    "Size of int (32-bit system, bytes)?": "4",
    "Size of char (bytes)?": "1",
    "Size of float (bytes)?": "4",
    "Size of double (bytes)?": "8",
    "Storage class with default value 0?": "static",
    "Storage class with external linkage?": "extern",
    "Function to allocate memory?": "malloc",
    "Function to release memory?": "free",
    "Function to reallocate memory?": "realloc",
    "Function to allocate zeroed memory?": "calloc",
    "Library for malloc?": "stdlib.h",
    "Function to compute square root?": "sqrt",
    "Header file for math functions?": "math.h",
    "Function to get string length?": "strlen",
    "Function to copy strings?": "strcpy",
    "Function to concatenate strings?": "strcat",
    "Function to compare strings?": "strcmp",
    "Function to convert string to int?": "atoi",
    "Function to convert string to float?": "atof",
    "Function to convert int to string?": "itoa",
    "Function to read character?": "getchar",
    "Function to write character?": "putchar",
    "Function to read string?": "gets",
    "Function to write string?": "puts",
    "Function to terminate program?": "exit",
    "Keyword to exit loop?": "break",
    "Keyword to skip iteration?": "continue",
    "Function to sort array?": "qsort",
    "Function to generate random number?": "rand",
    "Function to set seed for rand?": "srand",
    "Function to clear screen (DOS/Windows)?": "clrscr",
    "Function to hold screen?": "getch",
    "Keyword to create structure?": "struct",
    "Keyword to create union?": "union",
    "Keyword to create enumeration?": "enum",
    "Default value of uninitialized global variable?": "0",
    "Default value of uninitialized local variable?": "garbage",
    "Function to open a file?": "fopen",
    "Function to close a file?": "fclose",
    "Function to read from file?": "fread",
    "Function to write to file?": "fwrite",
    "Function to read formatted input from file?": "fscanf",
    "Function to write formatted output to file?": "fprintf",
    "Mode to open file for reading?": "r",
    "Mode to open file for writing?": "w",
    "Mode to append data to file?": "a",
    "Keyword to return from function?": "return",
    "Keyword to define inline macro substitution?": "define"
}

#created function for trivia game
#function: reusable block of code

def c_trivia_game():
    questions_list = list(questions.keys()) #to use questions we need to get keys
    total_questions = 5
    score = 0
    selected_questions = random.sample(questions_list, total_questions) #for randomly selecting total_questions from questions_list
    
    #to ask questions I will loop through the randomly selected questions
    #for this I will use enumerate function
    #enumerate function gives index as well as value

    for index, question in enumerate(selected_questions):
        print(f"{index + 1}.{question}") #asking question
        
        try:
            signal.alarm(10)  #10 seconds per question
            user_answer = input("Your answer(10 sec): ").lower().strip()  #taking answer from user
            signal.alarm(0) #cancel the timer if answered the question
        except TimeoutError:
            print("Time's up!!! No answer recorded\n")
            continue
        
        #.lower() converts the string into lower case
        #.strip() removes any of the spaces from beginning or the end

        #now the answers will be compared
        correct_answer = questions[question]
        if user_answer == correct_answer.lower():
            print("Correct!\n")
            score +=1

        else:
            print(f"Wrong!\nThe correct answer is: {correct_answer}")

    print(f"Game Over!\nFinal Score: {score}/{total_questions}")        
   
c_trivia_game()