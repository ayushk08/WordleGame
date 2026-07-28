# Ayush Kothari & Ranbir Sachdev
# May 21. 2024
# ICS3U0
# This program is a text-based Wordle game. It randomly selects a final word from a list of words stored in wordleBank.txt. The user has 6 tries to guess the word. A letter in the guess that is in the same position in the final word is highlighted green; a letter in the guess that is in the final word but in a different position is highlighted yellow; and a letter in the guess that is not in the final word is left un-highlighted. Guesses must be a five-letter word; a list of valid words is stored in allowedGuesses.txt. After the game, the number of guesses the user took to guess the word, with a loss being represented by 7 guesses, is added to a file called wordleData.txt. The user is told their win rate and their average number of guesses per game, after each game. After a game has ended, the user can either choose to play again or quit the program; stats remain stored for the next time the program is run. The program checks for all invalid inputs.

import random
from colorama import Back # colarama is used to highlight characters different colours. Install colorama using 'pip install colorama' or 'pip3 install colorama'.

# this function prints a blank line when called
def blankLine():
  print()

# this function takes a string as input, creates a dictionary with the count of each unique character in the string, and returns the dictionary
def charCounter(string):
  charDict = {} # creates dictionary
  for char in string: # loops through each character in the string
    if char in charDict: # if the character is already a key of the dictionary, 1 is added to its value
      charDict[char] += 1
    else: # otherwise, the character is added to the dictionary with a value of 1
      charDict[char] = 1
  return charDict # the dictionary is returned

# this function takes a string containing the name of a file as input, and returns a list containing each line of the file as an item
def readFile(fileName):
  file = open(fileName, "r") # opens the file in Read mode
  fileText = file.readlines() # stores each line of the file as an item of the list
  file.close() # close the file
  return fileText # return the list

# this function takes a list containing all possible wordle words, and returns a randomly selected word from the list formatted in upper case
def getFinalWord(finalWordList):
  finalWord = random.choice(finalWordList) # randomly selects a word from the list
  if "\n" in finalWord: # formats the word by removing "\n", the characters representing new line, from the end
    finalWord = finalWord.replace("\n", "")
  finalWord = finalWord.upper() # formats the word by making it all upper case
  return finalWord # returns the word

# this function takes a list containing all of the wordle data for its parameter. Each item of the list should contain a number of guesses from 1-7, where 7 represents a loss. The function calculates the win rate and average guesses per game, and prints these statistics.
def calcAndPrintStats(wordleData):
  numLosses = 0
  totalGamesPlayed = len(wordleData) # total games played equals the length of the wordleData list
  average = 0
  for i in range(0, len(wordleData)): # loops as many times as there are items in wordleData
    if str(wordleData[i].replace("\n", "")) == "7": # if the item in wordleData is "7", it represents a loss, and the variable numLosses is increased by 1
      numLosses += 1
    average += int(wordleData[i]) # average equals average plus the number stored in the current item of wordleData

  average = round(average / (len(wordleData)), 2) # average equals average divided by the length of wordleData, rounded to 2 decimal places
  numWins = totalGamesPlayed - numLosses # number of wins equals total games played minus number of losses
  percentageWon = round(numWins / totalGamesPlayed * 100, 2) # percentageWon equals the number of wins divided by the total games played and multiplied by 100, then rounded to 2 decimal places

  print("You have won", numWins, "of", totalGamesPlayed, "games total, leading to a", str(percentageWon) + "% win rate.") # prints the number of wins, the total games played, and the win rate
  print("Your average number of guesses (where each loss counts as 7 guesses) is", str(average) + ".") # prints the average number of guesses per game

# this function asks the user if they want to play again, checking for invalid inputs, and returns the user input
def playAgain():
  while True: # loops until a valid input is given
    replay = input("Would you like to play Wordle again? (Y/N): ") # asks the user if they want to play again
    if replay == "N" or replay == "Y": # if the user inputs a valid string ("Y" or"N"), the user input is returned, breaking the loop
      blankLine()
      return replay 
    else: # if the user inputs an invalid string, the user is told to input a valid string and the loop repeats
      print("You may only input 'Y' or 'N'.") 

# main function
def main():
  blankLine()
  print(
      "Good day! Welcome to Wordle! In case you're not familiar with Wordle, here's how this game works. I will choose a 5-letter word, and you have 6 guesses to correctly guess it and win. For each guess, I will highlight letters that are in the same position in the final word "
      + Back.GREEN + "GREEN" + Back.RESET +
      " and I will highlight letters that appear in the final word but are not in the correct position "
      + Back.YELLOW + "YELLOW" + Back.RESET +
      ". And if a letter is NOT in the final word, it will remain WHITE. I will also store information about your success rate and the average number of guesses it takes you to guess a word correctly."
  ) # instructions for the user
  blankLine()
  
  possibleFinalWords = readFile("wordleBank.txt") # calls function readFile to store wordleBank.txt in a list
  allowedGuesses = readFile("allowedGuesses.txt") # calls function readFile to store allowedGuesses.txt in a list. allowedguesses.txt stores every single word that the user can guess
  
  while True: # loops until the user quits the game
    finalWord = getFinalWord(possibleFinalWords) # calls function getFinalWord to get a random word from the list of possible final words
    
    # main game
    win = False
    numGuesses = 0
    finalWordCount = charCounter(finalWord) # calls function charCounter to store the count of each character in the final word in a dictionary
    guessCount = {} # guessCount is an empty dictionary
    for i in range(0, 6): # loops six times for six guesses
      numGuesses += 1 # numGuesses increases by 1
      while True: # loops forever until a valid guess is inputted
        guess = input("Please enter your guess: ") # asks user to input their guess
        if (guess + "\n").lower() in allowedGuesses: # if the guess is in the list of allowed guesses and is therefore valid, the loop is broken
          break
        else: # otherwise, the user is informed they must enter a valid 5-letter word and the loop repeats
          print("Please input a valid 5-letter word composed of letters only.")
      guess = guess.upper() # guess is formatted in upper case
      # the following for loop makes guessCount a duplicate of finalWordCount, but with all values set to 0. The purpose of guessCount is to ensure that if a character appears more times in the user guess than in the final word, only as many characters as are in the final word are highlighted (e.g. if the user guesses SEVEN and the final word is CRANE, only one E in SEVEN will be highlighted yellow).
      for char in finalWordCount: # loops through each key in the dictionary finalWordCount
        guessCount[char] = 0 # each key in finalWordCount is added to guessCount, with its value set to 0.
      output = list(guess) # output is a list version of the user guess
      for i in range(0, 5): # loops five times for five characters in the guess
        if guess[i] == finalWord[i]: # if a character in the user guess is in the same position in the final word:
          output[i] = Back.GREEN + guess[i] + Back.RESET # the corresponding item in the output list is highlighted green
          guessCount[guess[i]] += 1 # guessCount's corresponding key's value is increased by 1
      for i in range(0, 5): # loops five times for five characters in the guess
        if guess[i] in finalWord and guess[i] != finalWord[i] and guessCount[guess[i]] < finalWordCount[guess[i]]: # if the character in the guess is in the final word, not in the same location as the same character in finalWord, and the value of the corresponding key in guessCount is less than the value of the corresponding key in finalWordCount, then:
          output[i] = Back.YELLOW + guess[i] + Back.RESET # the corresponding item in the output list is highlighted yellow
          guessCount[guess[i]] += 1 # guessCount's corresponding key's value is increased by 1
        # elif guess[i] not in finalWord: # if the character in the guess is NOT in the final word, then:
        #   output[i] = guess[i] # it is left the same
      for i in range(0, 5): # loops five times for five characters in the output list
        print(output[i], end=' ') # prints each item of the output list, separated by a space
      blankLine()
      if guess == finalWord: # if the user's guess exactly matches the finalWord:
        win = True # win is set to True
        break # the loop is broken
        
    if win: # if the user won, the user is congratulated and told the number of guesses it took them to guess the word
      print("Good job!") 
      print("Number of Guesses: ", numGuesses)
    else: # if the user lost:
      numGuesses = 7 # numGuesses equals 7
      print("Oh no! Unfortunately you lost! Better luck next time!") # the user is told they lost
      print("This Game's Word: ", finalWord) # the user is told the final word
    
    wordleData = open("wordleData.txt", "a") # opens the wordleData.txt file in Append mode
    wordleData.write(str(numGuesses) + "\n") # writes the number of guesses it took the user to guess the word in "wordledata.txt", and adds a new line to the file
    wordleData.close() # closes the file
    
    wordleData = readFile("wordleData.txt") # calls function readFile to store the data in "wordleData.txt" in a list
    
    blankLine() 
  
    calcAndPrintStats(wordleData) # calls function calcAndPrintStats with the parameter wordleData (the list storing the data in wordleData.txt) to calculate and print the win rate and average number of guesses per game
  
    replay = playAgain() # calls function playAgain, and stores the user input which is returned by the function in variable replay
    if replay == "N": # if the variable replay equals "N", the loop is broken
      break
  
  print("Thank you for playing Wordle! We hope to see you play again soon.") # a goodbye message is printed


main() # calls function main