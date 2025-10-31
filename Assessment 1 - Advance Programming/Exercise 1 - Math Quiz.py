#=========================================================
# Import
#=========================================================
import random # provides random probability functions to generate random numbers and random choices


#=========================================================
# Function to display level of difficulty
#=========================================================
def displayMenu():
    ("DIFFICULTY LEVEL") # print menu title
    print ("1. Easy") # print easy mode option
    print ("2. Moderate") # print moderate mode option
    print ("3. Advanced") # print advanced mode option
    
    while True: # keep the loop running until user enters a valid input
        try:
            difficultyChoice = int(input("Choose your difficulty level: ")) # ask user to enter their preferred difficulty
            if difficultyChoice in [1, 2, 3]: # if user input is 1, 2, or 3...
                return difficultyChoice # return user input
            else: # otherwise, if user input is not 1, 2, or 3...
                print ("Invalid choice. Enter number 1, 2, or 3.") # print error message
        except ValueError: # handle cases where user input is not a number
            print ("Please enter a valid number.") # print error message


#=====================================================================================
# Function to generate random numbers depending on user preferred difficulty level 
#=====================================================================================
def randomInt(level):
    if level == 1: # if user picks easy level...
        return random.randint (1, 9) # return a random number between 1 and 9
    elif level == 2: # else if user picks moderate level...
        return random.randint (10, 99) # return a random number between 10 and 99
    else: # otherwise, if user picks difficult level...
        return random.randint (1000, 9999) # return a random number between 1000 and 9999


#=========================================================
# Function to randomly select arithmatic operation
#=========================================================
def decideOperation():
    return random.choice (['+', '-']) # return random arithmetic operation, either addition or subtraction


#========================================================================
# Function to display an arithmetic problem and receive user answer
#========================================================================
def displayProblem(number1, number2, operation):
    return input (f"{number1} {operation} {number2} = ") # print arithmetic problem in this specific format and return user input


#========================================================================
# Function to judge if user answer is correct or incorrect
#========================================================================
def isCorrect(number1, number2, operation, answer, attempt):
    try:
        userAnswer = int (answer) # converts user answer to integer
        
        # calculate correct answer based on the operation given
        if operation == '+': # if arithmetic operation is addition...
            correctAnswer = number1 + number2 # add two numbers
        else: # otherwise, if arithmetic operation is subtraction...
            correctAnswer = number1 - number2 # subtract second number from first number
        
        if userAnswer == correctAnswer: # if user answer matches with the correct answer...
            print ("Your answer is correct!") # print message
            if attempt == 1: # if user got the correct answer on first attempt...
                return 10 # return full points
            else: # if user got the correct answer on second attempt...
                return 5 # return half points
        else: # otherwise, if user answer is incorrect
            print ("Your answer is incorrect...") # print message
            return 0 # return zero points
    except ValueError: # handle cases where user answer is not a number
        print ("Invalid answer. Numbers only") # print error answer
        return 0 # return zero points


#=========================================================
# Function to display quiz results and grade
#=========================================================
def displayResults(score):
    print ("QUIZ COMPLETE") # print message
    print (f"Final score: {score}/100") # print user total score
    
    if score >= 90: # if user score is over 90, user receives an 'A+' grade
        grade = "A+"
    elif score >= 80: # else if user score between 80 and 89, user receives an 'A' grade
        grade = "A"
    elif score >= 70: # else if user score between 70 and 79, user receives a 'B' grade
        grade = "B"
    elif score >= 60: # else if user score between 60 and 69, user receives a 'C' grade
        grade = "C"
    elif score >= 50: # else if user score between 50 and 59, user receives a 'D' grade
        grade = "D"
    else: # otherwise, if a user is below 50, user receives an 'F' grade
        grade = "F"
    print (f"Grade: {grade}") # print user grade


#=========================================================
# Function to run the math quiz
#=========================================================
def playQuiz():
    level = displayMenu() # call displayMenu() function to display difficulty levels
    score = 0 # initialize score to zero
    
    for questionNumber in range (1, 11): # loop through 10 questions only
        print (f"Question {questionNumber}: ") # print current question number
        number1 = randomInt(level) # generate first random number based on user preferred difficulty level
        number2 = randomInt(level) # generate second random number based on user preferred difficulty level
        operation = decideOperation() # call decideOperation() function to randomly decide an arithmetic operation
        
        answer = displayProblem (number1, number2, operation) # call displayProblem() function to display arithmetic problem and get user answer
        points = isCorrect (number1, number2, operation, answer, 1) # call isCorrect() function to check if user answer is correct or incorrect
        
        if points == 0: # if user answer is incorrect on first attempt
            print ("Try Again.") # print message
            answer = displayProblem (number1, number2, operation) # display same arithmetic problem again
            points = isCorrect (number1, number2, operation, answer, 2) # check user answer on second attempt
        
        score += points # add points from current question to total score
    
    displayResults(score) # display final results and grade


#=========================================================
# Function to begin main program
#=========================================================
def main():
    print ("Welcome to the Math Quiz!") # print welcome message at the very start of the program
    
    while True: # keep the program running until user decides to quit
        playQuiz() # call playQuiz() function to start math quiz
        playAgain = input("Do you want to play again? ").lower() # ask user if they want to play again
        if playAgain != 'yes': # if user input is not 'yes'
            print ("Thanks for playing!") # display farewell message
            break # exit loop and stop program
        
        
#=========================================================
# Run main function or program
#=========================================================
if __name__ == "__main__":
    main()        


