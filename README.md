# Inventory Management CLI

[日本語版はこちら](README_ja.md)

A Python command-line inventory management system that allows users to register products, view inventory, identify low-stock items, update stock quantities, and persist data using CSV files.

This project demonstrates Python fundamentals, input validation, function-based program design, file handling, and persistent data storage.

## Overview

The program provides a simple command-line interface for managing product inventory.

Users can:

- Register products
- View all registered products
- Check products with low stock
- Update stock quantities
- Save inventory data to a CSV file
- Automatically reload saved data when the program starts

Inventory data is preserved between program executions using CSV storage.

## Features

- Add new products
- Display all registered products
- Identify products with stock levels of 5 or less
- Update the stock quantity of an existing product
- Save inventory data automatically when exiting
- Load previously saved inventory data when starting the program
- Validate numeric user input
- Prevent the program from crashing when invalid values are entered
- Separate program responsibilities into reusable functions

## Technologies

- Python
- CSV
- Git
- GitHub
- Black

The project only uses Python's standard library, so no additional packages are required.

## Usage

Run the program from the terminal:

    python inventory.py

After starting the program, a menu is displayed.

    1. Add Product
    2. Show Products
    3. Show Low-Stock Products
    4. Update Stock
    5. Save and Exit

Enter the number corresponding to the function you want to use.

## Functions

### 1. Add Product

Registers a new product by entering:

- Product name
- Price
- Stock quantity

The entered product is added to the inventory.

### 2. Show Products

Displays the information of all registered products.

### 3. Show Low-Stock Products

Displays products whose stock quantity is 5 or less.

This allows users to quickly identify items that may need to be restocked.

### 4. Update Stock

Allows the user to select an existing product and update its stock quantity.

### 5. Save and Exit

Saves the current inventory data to a CSV file and exits the program.

The saved data is automatically loaded the next time the program starts.

## Data Persistence

Inventory data is stored in CSV format.

This allows the program to preserve product information even after it is closed.

When the program starts:

1. It checks for previously saved inventory data
2. The CSV file is loaded
3. Product information is restored into the program

When the program exits:

1. The current inventory data is written to CSV
2. The saved data becomes available for the next execution

CSV format also makes it possible to inspect the stored data using spreadsheet software such as Excel.

## Input Validation

The program validates user input in locations where numeric values are required.

For example, when entering:

- Product prices
- Stock quantities
- Menu selections

`try / except` is used to prevent invalid input from terminating the program.

If an invalid value is entered, the user is prompted to enter the value again.

## Project Structure

    inventory-management-system/
    ├── inventory.py
    ├── inventory.csv
    ├── README.md
    └── README_ja.md

## Design Decisions

### Function-Based Structure

The program is divided into separate functions for responsibilities such as:

- Product registration
- Inventory display
- Low-stock detection
- Stock updates
- CSV loading
- CSV saving

This makes the code easier to read, maintain, and modify.

### Persistent Storage

CSV storage was implemented so that inventory data is not lost when the program exits.

This turns the program from a temporary in-memory script into a simple persistent inventory management application.

### Error Handling

User input is validated so that mistakes such as entering text where a number is required do not cause the entire program to terminate.

## What I Learned

Through this project, I practiced:

- Python variables and data structures
- Working with lists and dictionaries
- Function-based program design
- User input handling
- Input validation with `try / except`
- Conditional logic
- Loops
- Reading data from CSV files
- Writing data to CSV files
- Persisting application data between executions
- Separating responsibilities into reusable functions
- Managing and publishing a project with Git and GitHub

## Purpose

The goal of this project was to build a complete command-line application rather than a collection of isolated Python exercises.

It demonstrates a basic application workflow:

**User input → validation → data processing → inventory management → CSV persistence**

This project serves as a practical demonstration of Python fundamentals and simple business-data management.