# Password Manager

A simple beginner-friendly Password Manager built using Python.

This program can generate random passwords, save website passwords to a text file, and display all stored passwords.

## Features

- Generate random passwords automatically
- Add passwords for different websites
- Store passwords in a text file
- View all saved website passwords
- Load previously saved passwords when the program starts
- Simple command-line interface
- Handles invalid menu input

## Technologies Used

- Python
- `random` module
- `string` module
- File Handling
- Dictionary
- Loops
- Functions
- Exception Handling

## How It Works

When the program starts, it checks the `password.txt` file for previously saved passwords.

The program provides three options:

```text
------ Management password file -------
1. Add new password
2. Show all password
3. Exit