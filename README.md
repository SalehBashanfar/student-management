# Student Management

A simple Python menu program for managing students and their marks.

## Features

1. Add a student and their mark
2. Show all students
3. Search for a student's mark
4. Delete a student
5. Show the class average
6. Exit

## How to run

```
python student_management.py
```

## Example

```
1: Add student
2: Show all students
3: Search for students
4: Delete student
5: Show class average
6: Exit
choose between 1-6? 1
Add student name? Ali
insert your grade? 85
```

After adding Ali (85) and Sara (92), option 5 shows:

```
Average is: 88.5
```

## Current limits

- Students are not saved after the program closes
- Entering letters as a mark stops the program
- Names are case-sensitive, so "Ali" and "ali" are different

## What I learned

- Storing data in a dictionary
- Adding, searching and deleting items
- Building a menu with a while loop
- Checking for an empty dictionary before calculating an average
- Using Git: clone, add, commit and push