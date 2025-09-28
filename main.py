#Flexible work day planner for a lab trainee

#Main file

##### Utilities and housekeeping #####

import sqlite3
import pandas as pd
from assignmaker import rulebased, treebased, constrbased

##### Database connection #####

connection = sqlite3.connect("stats.db")
cursor = connection.cursor()

##### Print current stats ####

def printstats():
    yy = "SELECT * FROM statsyear"
    yearly = pd.read_sql_query(yy, connection)
    wy = "SELECT * FROM statsweek"
    weekly = pd.read_sql_query(wy, connection)
    print("\nYour current stats:")
    print("For all times:")
    print(yearly)
    print("\nFor this week:")
    print(weekly)

##### Begin day procedure #####

def startDay(): 
    answerQ2 = 99
    answerQ3 = "0"
    answerQ4 = "99"
    answerQ5 = "99"
    # Collect info about the day and workload
    while answerQ2 != '1' and answerQ2 != '2':
        print("\n\nIs it your first login this week? Type 1.")
        print("No, it's been a while. Type 2.")
        answerQ2 = input()
    while not answerQ3.isdigit() or int(answerQ3) < 1 :
        print("\n\nHow is the caseload?")
        print("Type in number of cases.")
        answerQ3 = input()
    print("\n\nAny call ins?")
    while not answerQ4.isdigit() or not (0 <= int(answerQ4) <= 9):    
        print("\nLab assistants out - type how many or 0: ")
        answerQ4 = input()
    while not answerQ5.isdigit() or not (0 <= int(answerQ5) <= 9):  
        print("\nTechs out - type how many or 0: ")
        answerQ5 = input()
    # If begining the week - purge weekly database
    if answerQ2 == "1":
        cursor.execute("DROP TABLE IF EXISTS statsweek")
        cursor.execute("CREATE TABLE statsweek(theory, techcut, techembedd, techadvanced, lasrelevant, lasmisc)")
        cursor.execute("INSERT INTO statsweek VALUES(0, 1, 1, 0, 0, 0)")
        connection.commit()
    # Get personal stats
    yy = "SELECT * FROM statsyear"
    yearly = pd.read_sql_query(yy, connection)
    wy = "SELECT * FROM statsweek"
    weekly = pd.read_sql_query(wy, connection)
    # Chose method of suggestion making. For project only.
    print("\nFor the project only: choose AI method for suggestion making.")
    answerQ6 = "99"
    while not answerQ6.isdigit() or not (1 <= int(answerQ6) <= 3):    
        print("\nRule based: 1. Decision tree: 2. Constraint based: 3.")
        answerQ6 = input()
    # Give suggestions for the day
    print("\nBased on today's workload and your stats your suggested assignment:") 
    match answerQ6:
        case '1':
            rulebased(int(answerQ3), int(answerQ4), int(answerQ5), yearly, weekly)
        case '2':
            treebased(int(answerQ3), int(answerQ4), int(answerQ5), yearly, weekly)
        case '3': 
            constrbased(int(answerQ3), int(answerQ4), int(answerQ5), yearly, weekly)
    printstats()
    
##### End day procedure #####

def endDay():
    print("\n\nI hope you've had a productive and fulfilling day at work!")
    theory = "99"
    techcut = "99"
    techembedd = "99"
    techadvanced = "99"
    lasrelevant = "99"
    lasmisc = "99"
    # Collect hourly stats
    while not theory.isdigit() or not (0 <= int(theory) <= 10):
        print("\nHow many hours have you spent on theory today?(0-10):")
        theory = input()
    while not techcut.isdigit() or not (0 <= int(techcut) <= 10):
        print("\nHow many hours have you spent on microtomy today?(0-10):")
        techcut = input()
    while not techembedd.isdigit() or not (0 <= int(techembedd) <= 10):
        print("\nHow many hours have you spent on embedding today?(0-10):")
        techembedd = input()
    while not techadvanced.isdigit() or not (0 <= int(techadvanced) <= 10):
        print("\nHow many hours have you spent on advanced tasks(tissue processing, specials, IHC) today?(0-10):")
        techadvanced = input()
    while not lasrelevant.isdigit() or not (0 <= int(lasrelevant) <= 10):
        print("\nHow many hours have you spent on skilled lab assistant tasks(accessioning, sendout) today?(0-10):")
        lasrelevant = input()
    while not lasmisc.isdigit() or not (0 <= int(lasmisc) <= 10):
        print("\nHow many hours have you spent on miscellaneous(filling, stocking, cleaning) tasks today?(0-10):")
        lasmisc = input()
    # Update yearly and weekly stats in database
    yy = "SELECT * FROM statsyear"
    yearly = pd.read_sql_query(yy, connection)
    wy = "SELECT * FROM statsweek"
    weekly = pd.read_sql_query(wy, connection)
    yearly.loc[0,'theory'] = yearly.loc[0,'theory'] + int(theory)
    yearly.loc[0,'techcut'] = yearly.loc[0,'techcut'] + int(techcut)
    yearly.loc[0,'techembedd'] = yearly.loc[0,'techembedd'] + int(techembedd)
    yearly.loc[0,'techadvanced'] = yearly.loc[0,'techadvanced'] + int(techadvanced)
    yearly.loc[0,'lasrelevant'] = yearly.loc[0,'lasrelevant'] + int(lasrelevant)
    yearly.loc[0,'lasmisc'] = yearly.loc[0,'lasmisc'] + int(lasmisc)
    weekly.loc[0,'theory'] = weekly.loc[0,'theory'] + int(theory)
    weekly.loc[0,'techcut'] = weekly.loc[0,'techcut'] + int(techcut)
    weekly.loc[0,'techembedd'] = weekly.loc[0,'techembedd'] + int(techembedd)
    weekly.loc[0,'techadvanced'] = weekly.loc[0,'techadvanced'] + int(techadvanced)
    weekly.loc[0,'lasrelevant'] = weekly.loc[0,'lasrelevant'] + int(lasrelevant)
    weekly.loc[0,'lasmisc'] = weekly.loc[0,'lasmisc'] + int(lasmisc)
    yearly.to_sql("statsyear", connection, if_exists='replace', index=False)
    weekly.to_sql("statsweek", connection, if_exists='replace', index=False)
    printstats()

##### On start: User interactions #####

def start():
    answerQ1 = 99
    while answerQ1 != "0" and answerQ1 != "1" and answerQ1 != "2":
        print("\nJust starting your day? Want help to decide on what to do? Type 1.")
        print("Time to go home? Want to log in what you did? Type 2.")
        print("Quit? Type 0.")
        answerQ1 = input()
    match answerQ1:
        case "1":
            startDay()
        case "2":
            endDay()
        case "0":
            printstats()
            print("\nHave a great day!")

start()

connection.close()