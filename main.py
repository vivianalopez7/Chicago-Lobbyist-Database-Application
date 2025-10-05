#Project 2: Chicago Lobbyist Database App - Part 3
#Course: CS 341, Fall 2024, UIC
#System: macOS Sonoma using Visual Code Studio
#Student Author: Viviana Lopez

import sqlite3
import objecttier

#this displays the basic statistics retrieved from the database
#parameters: dbConn
#return: none
def getStats(dbConn):
    print()
    print("General Statistics:")
    print("  Number of Lobbyists:", f"{objecttier.num_lobbyists(dbConn):,}")
    print("  Number of Employers:", f"{objecttier.num_employers(dbConn):,}")
    print("  Number of Clients:", f"{objecttier.num_clients(dbConn):,}")
    print()

#displays basic information for each lobbyist that matches the user input
#parameters:dbConn
#return: none
def retrieveLobbyists(dbConn):
    print()
    name = input("Enter lobbyist name (first or last, wildcards _ and % supported): ")
    print()
    lobbyists = objecttier.get_lobbyists(dbConn, name)

    #if an error occurred, print error message
    if lobbyists is None:  
        print("**Internal error: retrieveLobbyists")
    else:
        countLobbyists = 0

        #counts the number of lobbyists 
        for i in lobbyists:
            countLobbyists = countLobbyists + 1
        print("Number of lobbyists found:", countLobbyists)
        
        #if there are more than 100 lobbyists found, display a message indicating to narrow the search
        if (countLobbyists > 100):
            print()
            print("There are too many lobbyists to display, please narrow your search and try again...")
        #if there is at least 1 lobbyist, display their information
        elif (countLobbyists > 0):
            print()
            #for each lobbyist, display their first name, last name, and phone number
            for x in lobbyists:
                print(x.Lobbyist_ID, ":", 
                    x.First_Name, 
                    x.Last_Name, 
                    "Phone:",
                    x.Phone)
    print()

#displays detailed information for a given lobbyist
#parameters: dbConn
#return: none
def retrieveLobbyistDetails(dbConn):
    print()
    userInputID = input("Enter Lobbyist ID: ")
    print()
    lobbyistObj = objecttier.get_lobbyist_details(dbConn, userInputID)
    
    #if there is no lobbyist that has the given ID, then print a message
    if lobbyistObj is None:
        print("No lobbyist with that ID was found.")
    #otherwise print detailed information about the given lobbyist
    else:
        print (lobbyistObj.Lobbyist_ID, ":")
        print("  Full Name:", lobbyistObj.Salutation, lobbyistObj.First_Name,lobbyistObj.Middle_Initial,lobbyistObj.Last_Name,lobbyistObj.Suffix)
        print("  Address:", lobbyistObj.Address_1, lobbyistObj.Address_2,",",lobbyistObj.City,",", lobbyistObj.State_Initial, 
            lobbyistObj.Zip_Code, lobbyistObj.Country)
        print("  Email:", lobbyistObj.Email)
        print("  Phone:", lobbyistObj.Phone)
        print("  Fax:", lobbyistObj.Fax)
        print("  Years Registered:", end = " ")
        
        #for each year in the list, print them out in the same line
        for year in lobbyistObj.Years_Registered:
            print (year, end=", ")

        print()
        #for each employer in the list, print them out in the same line
        print("  Employers:", end = " ")
        for employer in lobbyistObj.Employers:
            print (employer, end=", ")

        print()
        print("  Total Compensation:", f"${lobbyistObj.Total_Compensation:,.2f}")#format the total compensation
        
    print()

#this displays the top N lobbyists based on their total compensation for a given year
#parameters: dbConn
#return: none
def retrieveTopNLobbyists(dbConn):
    print()
    nInput = int(input("Enter the value of N: "))

    #if the N value is not positive, print a message that tells the user to enter a positive value
    if nInput < 1:
        print("Please enter a positive value for N...")
        print()
        return
    yearInput = input("Enter the year: ")
    print()
    topNLobbyistsObjs = objecttier.get_top_N_lobbyists(dbConn, nInput, yearInput)

    #if there are no lobbyist objects (empty list) returned, return from the function
    if topNLobbyistsObjs == []:
        return
    else:
        count = 1
        #for each top N lobbyist, print their name, phone number, total compensation, and clients
        for lobbyist in topNLobbyistsObjs:
            print(count, ".", lobbyist.First_Name, lobbyist.Last_Name)
            print(" Phone:", lobbyist.Phone)
            print(" Total Compensation:", f"${lobbyist.Total_Compensation:,.2f}")
            print(" Clients:", end = " ")

            #for each client in the list, print them out in the same line
            for client in lobbyist.Clients:
                print (client, end=", ")
            count = count + 1
            print()
            print()

#this allows a user to register an existing lobbyist for a new year
#parameters: dbConn
#return: none
def insertLobbyistYear(dbConn):
    print()
    yearInput = input("Enter year: ")
    idInput = input("Enter the lobbyist ID: ")
    
    checkInsert = objecttier.add_lobbyist_year(dbConn, idInput, yearInput)
    
    #If there was an exception, print an error message
    if checkInsert == -1:
        print("No lobbyist with that ID was found.")
        return
    #If the user provided a lobbyist ID that does not exist, print an error message
    if checkInsert == 0:
        print()
        print("No lobbyist with that ID was found.")

    #otherwise print a message indicating the lobbyist was registered
    else:
        print()
        print("Lobbyist successfully registered.")

    print()

#given a salutation and lobbyist ID, this sets the salutation for the provided lobbyist 
#parameters: dbConn
#return: none
def updateSalutation(dbConn):
    print()
    idInput = input("Enter the lobbyist ID: ")
    salutationInput = input("Enter the salutation: ")
    checkUpdate = objecttier.set_salutation(dbConn, idInput, salutationInput)

    #if there was an exception, print an error message
    if checkUpdate == -1:
        print("No lobbyist with that ID was found.")
        return
    
    #If the user provided a lobbyist ID that does not exist, print an error message
    if checkUpdate == 0:
        print()
        print("No lobbyist with that ID was found.")

    #otherwise print a message indicating the salutation was set
    else:
        print()
        print("Salutation successfully set.")

    print()



##################################################################  
#
# main
#
dbConn = sqlite3.connect('Chicago_Lobbyists.db')
print('** Welcome to the Chicago Lobbyist Database Application **')
getStats(dbConn)
command = input("Please enter a command (1-5, x to exit): ")

#this loop iterates until the user inputs "x", and checks which command they want to choose
while command != "x":
    if command == "1":
        retrieveLobbyists(dbConn)
    elif command == "2":
        retrieveLobbyistDetails(dbConn)
    elif command == "3":
        retrieveTopNLobbyists(dbConn)
    elif command == "4":
        insertLobbyistYear(dbConn)
    elif command == "5":
        updateSalutation(dbConn)
    #if they input an unknown command, print an error message
    else:
        print("**Error, unknown command, try again...")
        print()
    command = input("Please enter a command (1-5, x to exit): ")
#
# done
#
