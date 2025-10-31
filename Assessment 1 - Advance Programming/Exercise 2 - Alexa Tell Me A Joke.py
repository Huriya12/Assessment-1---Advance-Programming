#=========================================================
# Import
#=========================================================
import random # provides random probability functions to generate random jokes


#=========================================================
# Function to load and access text file
#=========================================================
def loadFile():
    jokes = [] # create an empty list to store all jokes
    
    with open ("assets/randomJokes.txt", "r") as file_handler: # open text file in read mode
        for line in file_handler: # read each line from text file
            line = line.strip() # remove extra spaces and line breaks
            if '?' in line: # if line contains a question mark...
                part = line.split ('?', 1) # split setup and punchline at first question mark
                setup = part[0].strip() + '?' # first part contains joke setup, add question mark back
                punchline = part[1].strip() # second part contains joke punchline
                jokes.append((setup, punchline)) # add tuple (setup, punchline) to list
                
    return jokes # return complete list of jokes 


#=========================================================
# Function to tell a random  joke
#=========================================================
def tellJoke(jokes):
    joke = random.choice(jokes) # randomly select a joke from list
    input(f"Alexa: {joke[0]} Press 'Enter' to receive the punchline.") # print joke set up, prompt user to press 'Enter'
    print("Alexa:", joke[1]) # print joke punchline


#=========================================================
# Function to begin main program
#=========================================================
def main():
    print("Welcome to 'Alexa Tell Me A Joke...' Program") # print welcome message at the very start of program
    
    jokes = loadFile() # call loadFile() function to load jokes from text file
    
    if not jokes: # if no jokes are found in text file
        print("Joke is not found in the file.") # display error message
        return # stop program
    
    print("\nAlexa: Type 'Alexa tell me a joke' to hear a joke, or type 'Quit' to exit the program") # print instructions message
    
    while True: # keep the program running
        userAnswer = input ("You: ").lower() # ask for user input, if they want to continue the program or quit
        
        if userAnswer == "alexa tell me a joke": # if user agreed to continue the program
            tellJoke(jokes) # call tellJoke() function to tell a random joke
            print("Alexa: Type 'Alexa tell me a joke' to hear a joke, or type 'Quit' to exit the program") # print instructions message again
        elif userAnswer == 'quit': # else if user wanted to quit program
            print ("Alexa: Thank you for participating in this program. Have a really fun day!") # display farewell message
            break # end loop and stop program
        else: # otherwise, if user input is invalid
            print("Alexa: Invalid Answer. Please Try Again.") # display error message


#=========================================================
# Run main function or program
#=========================================================
if __name__ == "__main__":
    main()        