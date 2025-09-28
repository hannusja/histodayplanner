#Flexible work day planner for a lab trainee

#Project database

"""
This will create yearly and weekly stats database and set initial values to zero.
Only do it the very first time you use this app, it sets all the values to zero!
If ongoing database got corrupted or incorrectly updated - run this file with correct stats instead of zeroes.
"""

# Imports
import sqlite3

# Create and save database
con = sqlite3.connect("stats.db")
cur = con.cursor()
cur.execute("DROP TABLE IF EXISTS statsyear")
cur.execute("CREATE TABLE statsyear(theory, techcut, techembedd, techadvanced, lasrelevant, lasmisc)")
cur.execute("DROP TABLE IF EXISTS statsweek")
cur.execute("CREATE TABLE statsweek(theory, techcut, techembedd, techadvanced, lasrelevant, lasmisc)")
cur.execute("INSERT INTO statsyear VALUES(0, 1, 1, 0, 0, 0)")
cur.execute("INSERT INTO statsweek VALUES(0, 1, 1, 0, 0, 0)")
con.commit()
con.close()