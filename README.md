# Flexible work day planner for a lab trainee
This project is created for educational purposes only.
Safety and reliability was never tested - assumes user with good intent.
For a full list of warranties and limitations, please see the [Disclaimer](DISCLAIMER.md).

## Table of Contents

- [About](#about)
- [Getting Started](#getting_started)
- [Usage](#usage)

## About
Main purpose was to test out different approaches to solve the same problem: 
1. if-else rules
2. decision tree classifier
3. constraint satisfaction solution

Problem presented in a form of a flexible planner/scheduler that will keep track of time spent in 
the different areas of histology lab and make suggestions based on that and current workload. 
At the start of the day it would take in a few specific parameters about what kind of day it is in 
the department: number of cases, number of call-ins. It would perform the analysis (with 3 approaches) 
and based on the students’ weekly and yearly stats and department needs will make an assignment suggestion 
for the day. At the end of the day it will collect info about hours actually spent on different assignments,
add it to current weekly/yearly stats and save it in database.

## Getting Started
* For decision tree you will need Scikit learn. Try: 'pip install –U scikit-learn'
* Some Python distributions might have Pandas already installed. If not try: 'pip install pandas'
* Step 1: To get database going - run projectdb.py once: 'py projectdb.py'
* Step 2: To build and save decision tree - run treemaker.py once: 'py treemaker.py'
* Step 3: To enjoy primary functionality - run main.py: 'py main.py'
* For all subsequent interractions - just Step 3. Database and decision tree will be saved in the same folder.

## Usage

This app does not have UI - follow command line interractions.
Type number corresponding to option you like and press enter.