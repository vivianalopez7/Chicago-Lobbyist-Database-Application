#Project 2: Chicago Lobbyist Database App - Part 2
#Course: CS 341, Fall 2024, UIC
#System: macOS Sonoma using Visual Code Studio
#Student Author: Viviana Lopez


# objecttier
#
# Builds Lobbyist-related objects from data retrieved through 
# the data tier.
#
# Original author: Ellen Kidane
#
import datatier


##################################################################
#
# Lobbyist:
#
# Constructor(...)
# Properties:
#   Lobbyist_ID: int
#   First_Name: string
#   Last_Name: string
#   Phone: string
#
class Lobbyist:
   #creates the Lobbyist constructor and sets the properties to the provided values from the parameters
   def __init__(self, Lobbyist_ID,First_Name,Last_Name,Phone):
      self._Lobbyist_ID = Lobbyist_ID
      self._First_Name = First_Name
      self._Last_Name = Last_Name
      self._Phone = Phone

   #creates a getter function for each property
   @property
   def Lobbyist_ID(self):
      return self._Lobbyist_ID
   
   @property
   def First_Name(self):
      return self._First_Name
   
   @property
   def Last_Name(self):
      return self._Last_Name
   
   @property
   def Phone(self):
      return self._Phone


##################################################################
#
# LobbyistDetails:
#
# Constructor(...)
# Properties:
#   Lobbyist_ID: int
#   Salutation: string
#   First_Name: string
#   Middle_Initial: string
#   Last_Name: string
#   Suffix: string
#   Address_1: string
#   Address_2: string
#   City: string
#   State_Initial: string
#   Zip_Code: string
#   Country: string
#   Email: string
#   Phone: string
#   Fax: string
#   Years_Registered: list of years
#   Employers: list of employer names
#   Total_Compensation: float
#
class LobbyistDetails:
   #creates the LobbyistDetails constructor and sets the properties to the provided values from the parameters
   def __init__(self, Lobbyist_ID, Salutation, First_Name, Middle_Initial, Last_Name,Suffix, Address_1, Address_2,City, State_Initial, Zip_Code, Country, Email, Phone, Fax,Years_Registered, Employers, Total_Compensation):
      self._Lobbyist_ID = Lobbyist_ID
      self._Salutation = Salutation
      self._First_Name = First_Name
      self._Middle_Initial = Middle_Initial
      self._Last_Name = Last_Name
      self._Suffix = Suffix
      self._Address_1 = Address_1
      self._Address_2 = Address_2
      self._City = City
      self._State_Initial = State_Initial
      self._Zip_Code = Zip_Code
      self._Country = Country
      self._Email = Email
      self._Phone = Phone
      self._Fax = Fax
      self._Years_Registered = Years_Registered
      self._Employers = Employers
      self._Total_Compensation = Total_Compensation  
   
   #creates a getter function for each property
   @property
   def Lobbyist_ID(self):
      return self._Lobbyist_ID
   @property
   def Salutation(self):
      return self._Salutation
   @property
   def First_Name(self):
      return self._First_Name
   @property
   def Middle_Initial(self):
      return self._Middle_Initial
   @property
   def Last_Name(self):
      return self._Last_Name
   @property
   def Suffix(self):
      return self._Suffix
   @property
   def Address_1(self):
      return self._Address_1
   @property
   def Address_2(self):
      return self._Address_2
   @property
   def City(self):
      return self._City
   @property
   def State_Initial(self):
      return self._State_Initial
   @property
   def Zip_Code(self):
      return self._Zip_Code
   @property
   def Country(self):
      return self._Country
   @property
   def Email(self):
      return self._Email
   @property
   def Phone(self):
      return self._Phone
   @property
   def Fax(self):
      return self._Fax
   @property
   def Years_Registered(self):
      return self._Years_Registered
   @property
   def Employers(self):
      return self._Employers
   @property
   def Total_Compensation(self):
      return self._Total_Compensation

##################################################################
#
# LobbyistClients:
#
# Constructor(...)
# Properties:
#   Lobbyist_ID: int
#   First_Name: string
#   Last_Name: string
#   Phone: string
#   Total_Compensation: float
#   Clients: list of clients
#
class LobbyistClients:
   #creates the LobbyistClients constructor and sets the properties to the provided values from the parameters
   def __init__(self, Lobbyist_ID, First_Name, Last_Name, Phone, Total_Compensation, Clients):
      self._Lobbyist_ID = Lobbyist_ID
      self._First_Name = First_Name
      self._Last_Name = Last_Name
      self._Phone = Phone
      self._Total_Compensation = Total_Compensation
      self._Clients = Clients
   
   #creates a getter function for each property 
   @property
   def Lobbyist_ID(self):
      return self._Lobbyist_ID
   
   @property
   def First_Name(self):
      return self._First_Name
   
   @property
   def Last_Name(self):
      return self._Last_Name
   
   @property
   def Phone(self):
      return self._Phone
   
   @property
   def Total_Compensation(self):
      return self._Total_Compensation
   
   @property
   def Clients(self):
      return self._Clients

##################################################################
# 
# num_lobbyists:
#
# Returns: number of lobbyists in the database
#           If an error occurs, the function returns -1
#
def num_lobbyists(dbConn):
   #counts the total number of lobbyists
   sql = """
      SELECT COUNT(Lobbyist_ID)
      FROM LobbyistInfo   
   """
   totalLobbyists = datatier.select_one_row(dbConn, sql, None)
   return totalLobbyists[0] #returns the first element in the row which in this case is the total number of lobbyists

##################################################################
# 
# num_employers:
#
# Returns: number of employers in the database
#           If an error occurs, the function returns -1
#
def num_employers(dbConn):
   #counts the total number of employers
   sql = """
      SELECT COUNT(Employer_ID)
      FROM EmployerInfo   
   """
   totalEmployers = datatier.select_one_row(dbConn, sql, None)
   return totalEmployers[0]

##################################################################
# 
# num_clients:
#
# Returns: number of clients in the database
#           If an error occurs, the function returns -1
#
def num_clients(dbConn):
   #counts the total number of clients
   sql = """
      SELECT COUNT(Client_ID)
      FROM ClientInfo 
   """
   totalClients = datatier.select_one_row(dbConn, sql, None)
   return totalClients[0]

##################################################################
#
# get_lobbyists:
#
# gets and returns all lobbyists whose first or last name are "like"
# the pattern. Patterns are based on SQL, which allow the _ and % 
# wildcards.
#
# Returns: list of lobbyists in ascending order by ID; 
#          an empty list means the query did not retrieve
#          any data (or an internal error occurred, in
#          which case an error msg is already output).
#
def get_lobbyists(dbConn, pattern):
   #finds basic information for all lobbyists in which the first or last name match the pattern
   sql= """
      SELECT Lobbyist_ID, First_Name, Last_Name, Phone
      FROM LobbyistInfo
      WHERE First_Name LIKE ? or Last_Name LIKE ?
      GROUP BY Lobbyist_ID
      ORDER BY Lobbyist_ID
   """
   lobbyistRows=datatier.select_n_rows(dbConn, sql, [pattern,pattern])
   allLobbyistObjs = []
   
   #if no rows exist, then return None 
   if lobbyistRows is None:
      return None
   
   #for each lobbyist, make a lobbyist object and append it to a list
   for row in lobbyistRows:
      lobbyistObj = Lobbyist(row[0], row[1], row[2], row[3]) #creates a Lobbyist object
      allLobbyistObjs.append(lobbyistObj)
   return allLobbyistObjs #this returns a list of lobbyists


##################################################################
#
# get_lobbyist_details:
#
# gets and returns details about the given lobbyist
# the lobbyist id is passed as a parameter
#
# Returns: if the search was successful, a LobbyistDetails object
#          is returned. If the search did not find a matching
#          lobbyist, None is returned; note that None is also 
#          returned if an internal error occurred (in which
#          case an error msg is already output).
#
def get_lobbyist_details(dbConn, lobbyist_id):
   #retrieves the lobbyist's details based off of the given lobbyist ID
   lobbyistDetsSql="""
      SELECT Lobbyist_ID, Salutation, First_Name, Middle_Initial, Last_Name,Suffix, Address_1, Address_2,City, State_Initial, ZipCode, Country, Email, Phone, Fax
      FROM LobbyistInfo
      WHERE Lobbyist_ID = ? 
   """
   lobbyistdetRow = datatier.select_one_row(dbConn,lobbyistDetsSql, [lobbyist_id])
   #if no lobbyist exists, return None
   if lobbyistdetRow is ():
      return None
   
   #retrieves all of the years that the given lobbyist has been registered 
   yearsSql ="""
      SELECT Year
      FROM LobbyistYears
      WHERE Lobbyist_ID = ?
      GROUP BY Year
      ORDER BY Year
   """
   yearsRegisteredRows = datatier.select_n_rows(dbConn,yearsSql,[lobbyist_id])
   allYearsRegistered = []
   #append each year into the allYearsRegistered list 
   for year in yearsRegisteredRows:
      allYearsRegistered.append(year[0])
   
   #retrieves the employers based off of the provided lobbyist ID
   employersSql = """
      SELECT Employer_Name
      FROM EmployerInfo
      JOIN LobbyistAndEmployer ON EmployerInfo.Employer_ID = LobbyistAndEmployer.Employer_ID
      WHERE Lobbyist_ID = ?
      GROUP BY Employer_Name
      ORDER BY Employer_Name
   """
   employerRows = datatier.select_n_rows(dbConn,employersSql,[lobbyist_id])
   allEmployers = []
   #append each employer into the allEmployers list
   for employer in employerRows:
      allEmployers.append(employer[0])

   #computes the total compensation for the provided lobbyist
   totalCompensationSql = """
      SELECT SUM(Compensation_Amount)
      FROM Compensation
      WHERE Lobbyist_ID = ?  
      ORDER BY Compensation_Amount
   """
   totalCompensationRow = datatier.select_one_row(dbConn, totalCompensationSql, [lobbyist_id])
   totalComp = 0

   #if there is no total compensation value, set the total compensation (totalComp) equal to 0
   if totalCompensationRow[0] is None:
      totalComp = 0
   #otherwise set totalComp equal to the first value in the row
   else:
      totalComp = totalCompensationRow[0]
   
   lobbyistDetailsObj = LobbyistDetails(lobbyistdetRow[0], lobbyistdetRow[1], lobbyistdetRow[2], lobbyistdetRow[3], lobbyistdetRow[4],lobbyistdetRow[5], lobbyistdetRow[6], lobbyistdetRow[7],lobbyistdetRow[8], lobbyistdetRow[9], lobbyistdetRow[10], lobbyistdetRow[11], lobbyistdetRow[12], lobbyistdetRow[13], lobbyistdetRow[14],allYearsRegistered, allEmployers, totalComp) #creates a LobbyistDetails object
   return lobbyistDetailsObj #returns a LobbyistDetails object

              
##################################################################
#
# get_top_N_lobbyists:
#
# gets and returns the top N lobbyists based on their total 
# compensation, given a particular year
#
# Returns: returns a list of 0 or more LobbyistClients objects;
#          the list could be empty if the year is invalid. 
#          An empty list is also returned if an internal error 
#          occurs (in which case an error msg is already output).
#
def get_top_N_lobbyists(dbConn, N, year):
   #retrieves the top N lobbyists based on their total compensation
   #filtered by a provided year
   lobbyistSql = """
      SELECT Compensation.Lobbyist_ID, First_Name, Last_Name, Phone, SUM(Compensation_Amount)
      FROM Compensation
      JOIN LobbyistInfo ON Compensation.Lobbyist_ID = LobbyistInfo.Lobbyist_ID
      WHERE strftime("%Y",Compensation.Period_Start) = ? AND strftime("%Y",Compensation.Period_End) = ?
      GROUP BY LobbyistInfo.Lobbyist_ID
      ORDER BY SUM(Compensation_Amount) DESC
      LIMIT ?
   """
   topLobbyistsRows = datatier.select_n_rows(dbConn, lobbyistSql, [year,year,N])
   allLobbyistObjs = []

   #if no rows exist, return []
   if topLobbyistsRows is None:
      return []
   else:
      #for each lobbyist, retrieves its clients, then create a LobbyistClients object with the information
      for row in topLobbyistsRows:
         allClients = []

         #retrieves the clients of a given lobbyist and is filtered by the provided year
         clientsSql = """
            SELECT Client_Name
            FROM ClientInfo
            JOIN Compensation ON ClientInfo.Client_ID = Compensation.Client_ID
            WHERE Compensation.Lobbyist_ID = ? AND strftime("%Y",Compensation.Period_Start) = ? AND strftime("%Y",Compensation.Period_End) = ?
            GROUP BY ClientInfo.Client_ID
            ORDER BY Client_Name
         """
         clientsRows = datatier.select_n_rows(dbConn, clientsSql, [row[0], year, year])
         #for each client, append it to the allClients list
         for client in clientsRows:
            allClients.append(client[0])
            
         allLobbyistObjs.append(LobbyistClients(row[0],row[1],row[2],row[3], row[4], allClients)) #creates LobbyistClients object 
      return allLobbyistObjs #returns a LobbyistClients object 


##################################################################
#
# add_lobbyist_year:
#
# Inserts the given year into the database for the given lobbyist.
# It is considered an error if the lobbyist does not exist (see below), 
# and the year is not inserted.
#
# Returns: 1 if the year was successfully added,
#          0 if not (e.g. if the lobbyist does not exist, or if
#          an internal error occurred).
#
def add_lobbyist_year(dbConn, lobbyist_id, year):
   try:
      #checks if a lobbyist with the provided ID exists
      checkLobbyistSql = """
         SELECT Lobbyist_ID
         FROM LobbyistInfo
         WHERE Lobbyist_ID = ?
      """
      lobbyistRow = datatier.select_one_row(dbConn, checkLobbyistSql, [lobbyist_id])
      
      #if the lobbyist does not exist, return 0
      if lobbyistRow is ():
         return 0
      
      #inserts the given year for the given lobbyist
      insertSql = """
         INSERT INTO LobbyistYears (Lobbyist_ID, Year)
         VALUES(?, ?);
      """
      rowsModified = datatier.perform_action(dbConn, insertSql, [lobbyist_id, year])
      
      #if a row was successfully modified, return 1
      if rowsModified == 1:
         return 1  
      #otherwise return 0
      else:
         return 0
   except Exception as err:
      return 0 #if there was an exception, return 0


##################################################################
#
# set_salutation:
#
# Sets the salutation for the given lobbyist.
# If the lobbyist already has a salutation, it will be replaced by
# this new value. Passing a salutation of "" effectively 
# deletes the existing salutation. It is considered an error
# if the lobbyist does not exist (see below), and the salutation
# is not set.
#
# Returns: 1 if the salutation was successfully set,
#          0 if not (e.g. if the lobbyist does not exist, or if
#          an internal error occurred).
#
def set_salutation(dbConn, lobbyist_id, salutation):
   try:
      #checks if a lobbyist with the provided ID exists
      checkLobbyistSql = """
         SELECT Lobbyist_ID
         FROM LobbyistInfo
         WHERE Lobbyist_ID = ?
      """
      lobbyistRow = datatier.select_one_row(dbConn, checkLobbyistSql, [lobbyist_id])
      
      #if the lobbyist does not exist, return 0
      if lobbyistRow is ():
         return 0

      #updates the salutation for the provided lobbyist 
      updateSql = """
         UPDATE LobbyistInfo
            SET Salutation = ?
            WHERE Lobbyist_ID = ?
      """
      rowsModified = datatier.perform_action(dbConn, updateSql, [salutation, lobbyist_id])
      
      #if a row was modified, return 1
      if rowsModified == 1:
         return 1  
      #otherwise return 0
      else:
         return 0
   except Exception as err:
      return 0 #if there was an exception, return 0