#Flexible work day planner for a lab trainee

#Assignment maker

"""
This file does not need to be run
"""

# Imports
import joblib
import pandas as pd

# Suggestion will be based on explicitly defined set of rules
def rulebased(caseload, lasout, techsout,  yearstats, weekstats):
    techcutY = yearstats.loc[0,'techcut']
    techembeddY = yearstats.loc[0,'techembedd']
    techcutW = weekstats.loc[0,'techcut']
    techembeddW = weekstats.loc[0,'techembedd']
    highLasout = True if lasout > 3 else False
    highTechout = True if techsout > 3 else False
    if highLasout:
        print("\nCheck with shiftlead, if lab assistants need help. (Assignment: Lab assistant: skilled)")
        return
    if caseload < 600 and not highTechout:
        print("\nTheory day suggested: work on practicum, project or slide review. (Assignment: Theory)")
        return
    if 600 <= caseload < 1000 and not highTechout:
        print("\nGood day to learn some advanced techniques. (Assignment: Histotech level: advanced)")
        return
    if techembeddY/techcutY > 1 or techembeddW/techcutW > 1:
        print("\nGood day to cut some block. Find free microtome. (Assignment: Histotech level: microtomy (cut))")
        return
    print("\nGood day to embedd. Find yourself a free station. (Assignment: Histotech level: embedding (embed))")

# Suggestion will be made by decision tree trained on dataset of your choice (default - synthetic data)
def treebased(caseload, lasout, techsout,  yearstats, weekstats):
    techcutY = yearstats.loc[0,'techcut']
    techembeddY = yearstats.loc[0,'techembedd']
    techcutW = weekstats.loc[0,'techcut']
    techembeddW = weekstats.loc[0,'techembedd']
    # Load saved trained decision tree
    labtree = joblib.load('labtree.joblib')
    # Create query from input
    query = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    }, index=[0])
    # Get prediction
    suggest = labtree.predict(query)
    # Display suggested assignment
    match suggest:
        case "lasduties":
            print("\nCheck with shiftlead, if lab assistants need help. (Assignment: Lab assistant: skilled)")
        case "theory":
            print("\nTheory day suggested: work on practicum, project or slide review. (Assignment: Theory)")
        case "advanced":
            print("\nGood day to learn some advanced techniques. (Assignment: Histotech level: advanced)")
        case "cut":
            print("\nGood day to cut some block. Find free microtome. (Assignment: Histotech level: microtomy (cut))")
        case "embedd":
            print("\nGood day to embedd. Find yourself a free station. (Assignment: Histotech level: embedding (embed))")

# Suggestion will be made using constraint satisfaction
def constrbased(caseload, lasout, techsout,  yearstats, weekstats):
    techcutY = yearstats.loc[0,'techcut']
    techembeddY = yearstats.loc[0,'techembedd']
    techcutW = weekstats.loc[0,'techcut']
    techembeddW = weekstats.loc[0,'techembedd']
    # Calculate number of constraints for each assignment
    dist_lasduties = (0 if lasout > 3 else 1)
    dist_theory = (0 if caseload < 600 else 1) + (0 if lasout <= 3 else 1) + (0 if techsout <=3 else 1)
    dist_advanced = (0 if 600 <= caseload < 1000 else 1) + (0 if lasout <= 3 else 1) + (0 if techsout <=3 else 1)
    dist_cut = (0 if caseload >= 600 else 1) + (0 if lasout <= 3 else 1) + (0 if techcutY/techembeddY < 1 else 1)
    dist_embedd = (0 if caseload >= 600 else 1) + (0 if lasout <= 3 else 1) + (0 if techembeddW/techcutW < 1 else 1)
    # Make a list of assignments ordered by increase in constraints violation
    assignments = [("cut", dist_cut), ("embedd", dist_embedd), ("lasduties", dist_lasduties), ("theory", dist_theory), ("advanced", dist_advanced)]
    orderedassign = sorted(assignments, key=lambda x: x[1])
    i = 0
    # Offer the least constraint assignment first, offer to see the next best and so on
    answer = "99"
    while i < len(orderedassign) and answer != '0':
        match orderedassign[i][0]:
            case "lasduties":
                print("\nCheck with shiftlead, if lab assistants need help. (Assignment: Lab assistant: skilled)")
            case "theory":
                print("\nTheory day suggested: work on practicum, project or slide review. (Assignment: Theory)")
            case "advanced":
                print("\nGood day to learn some advanced techniques. (Assignment: Histotech level: advanced)")
            case "cut":
                print("\nGood day to cut some block. Find free microtome. (Assignment: Histotech level: microtomy (cut))")
            case "embedd":
                print("\nGood day to embedd. Find yourself a free station. (Assignment: Histotech level: embedding (embed))")
        print("\nIs it something you can do? Type 0 to exit.")
        print("This assignment not working for you? Type any other key to see next best thing.")
        answer = input()
        i = i + 1