# 2D Platformer Game

## Overview

A 2D platformer game developed independently using Python. The project involved designing and implementing an interactive game using object-oriented programming, alongside developing a relational database to support user accounts, authentication and player statistics.

The project demonstrates the application of software engineering principles, including modular design, inheritance, polymorphism, composition, defensive programming and database integration.

## Features

- **2D Platformer Gameplay:** Character movement, jumping, gravity, collision detection and platform-based navigation.
- **Object-Oriented Design:** Structured implementation using classes, inheritance, composition and polymorphism.
- **Modular Architecture:** Loosely coupled classes and modules with clearly defined responsibilities.
- **User Authentication:** Account creation and login functionality supported by an SQL database.
- **Leaderboard and Statistics:** Database functionality for storing player scores and retrieving historical performance statistics.
- **Input Validation:** Defensive programming to handle invalid user input and prevent incorrect account creation.
- **Error Handling:** Exception handling to manage database-related errors and unexpected conditions.

## Technologies Used

- **Python** – Main programming language.
- **Pygame** – Game development, graphics and gameplay functionality.
- **SQL** – Relational database management, authentication and player statistics.

## Computer Science Concepts and Techniques

The project incorporates a range of programming concepts and software engineering techniques:

### Object-Oriented Programming
- **Classes and Objects:** Game components are represented through user-defined classes, each responsible for specific functionality.
- **Inheritance:** Classes inherit attributes and methods from other classes to promote code reuse and maintain a structured design.
- **Composition:** Classes contain and manage instances of other classes to represent relationships between game components.
- **Polymorphism:** Different sprite classes implement their own versions of methods such as `draw()` and `update()`, allowing them to be managed through common interfaces.

### Software Design and Development
- **Modular Programming:** The program is divided into separate classes and modules, each encapsulating its own implementation details.
- **List Operations:** Lists are used to organise and manipulate collections of game objects.
- **Constants:** Centralised constants are defined in a dedicated `constants.py` file to improve maintainability and consistency.
- **Parameterised File Paths:** File paths are passed as parameters rather than unnecessarily hardcoded throughout the program.
- **Meaningful Identifiers:** Variables, functions, classes and constants use descriptive names to improve readability.
- **Local Variables:** Appropriate use of local variables to organise calculations and intermediate values.

### Database Development and SQL
- **Relational Database:** SQL database used to manage user accounts, scores and player statistics.
- **Parameterised SQL Queries:** Queries use parameters to retrieve information based on specific user input.
- **Cross-Table Queries:** SQL queries retrieve player score history and statistics from multiple database tables.
- **Aggregate Functions:** SQL aggregate functions are used to calculate player statistics.
- **DDL Scripts:** SQL scripts are used to create and populate the database tables.

### Defensive Programming and Error Handling
- **Input Validation:** Account creation includes validation for empty inputs, invalid characters and minimum and maximum character lengths.
- **Exception Handling:** Database operations include exception handling to manage potential errors and unexpected conditions.
- **Consistent Coding Style:** Consistent formatting, indentation and naming conventions are maintained throughout the project.

## How to Run

### Option 1: Using the Batch File (Recommended)

The repository includes a batch file for launching the game directly.

1. Download or clone this repository.
2. Ensure Python and Pygame are installed.
3. Locate `launchGame.bat` in the project folder.
4. Double-click `launchGame.bat` to launch the game.

### Option 2: Using Visual Studio Code

1. Install Python and Visual Studio Code.
2. Install Pygame using the following command in a terminal:

   ```bash
   pip install pygame
   ```

3. Open Visual Studio Code.
4. Open the `MyGame` folder.
5. Run `main.py`.

### Option 3: Using the Command Line

1. Install Python.
2. Install Pygame using:

   ```bash
   py -m pip install pygame
   ```

3. Open a command-line terminal.
4. Navigate to the `MyGame` directory.
5. Execute the following command:

   ```bash
   py main.py
   ```

## Project Purpose

This project provided a fun and practical approach to learning Python along with some SQL. A lot of improvements can be made, most importantly correctly displaying leader board stats (currently the highest score is said to be the best, where it should instead be the lowest score since it grows with time therefore the faster you complete the game the lower the score the better the run) and not displaying failed runs on leader board (as you can die much quicker than you can beat the game therefore getting a lower score and cheating your way into the top 3). I wish to further improve my programming skills and explore the important Computer Science theory I lack, and neglected in my self taught journey, through a conversion Computer Science MSc program.

---

**Author:** Jenson Moreno Garrido
