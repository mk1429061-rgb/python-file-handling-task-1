# ==========================================================
# Python File Handling & Automation
# Author : Your Name
# Description:
# This program demonstrates:
# 1. Reading and writing text files
# 2. Reading and writing CSV files
# 3. Renaming, moving, and deleting files
# 4. Exception handling using try-except
# ==========================================================

...import os
import shutil
import csv

# -------------------------------
# Function to create and write a text file
# -------------------------------
def write_text_file():
    try:
        with open("sample.txt", "w") as file:
            file.write("Welcome to Python File Handling.\n")
            file.write("This file was created automatically.\n")
        print("Text file created successfully.")
    except Exception as e:
        print("Error writing text file:", e)

# -------------------------------
# Function to read text file
# -------------------------------
def read_text_file():
    try:
        with open("sample.txt", "r") as file:
            content = file.read()
        print("\nContents of sample.txt:")
        print(content)
    except FileNotFoundError:
        print("Text file not found.")
    except Exception as e:
        print("Error reading file:", e)

# -------------------------------
# Function to create CSV file
# -------------------------------
def write_csv_file():
    try:
        data = [
            ["ID", "Name", "Department"],
            [101, "Rahul", "IT"],
            [102, "Priya", "HR"],
            [103, "Mani", "Finance"]
        ]

        with open("employees.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(data)

        print("CSV file created successfully.")

    except Exception as e:
        print("Error creating CSV:", e)

# -------------------------------
# Function to read CSV file
# -------------------------------
def read_csv_file():
    try:
        print("\nEmployee Details:")

        with open("employees.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                print(row)

    except Exception as e:
        print("Error reading CSV:", e)

# -------------------------------
# Rename File
# -------------------------------
def rename_file():
    try:
        os.rename("sample.txt", "renamed_sample.txt")
        print("File renamed successfully.")

    except Exception as e:
        print("Rename Error:", e)

# -------------------------------
# Move File
# -------------------------------
def move_file():
    try:
        os.makedirs("Backup", exist_ok=True)

        shutil.move("renamed_sample.txt",
                    "Backup/renamed_sample.txt")

        print("File moved successfully.")

    except Exception as e:
        print("Move Error:", e)

# -------------------------------
# Delete File
# -------------------------------
def delete_file():
    try:
        os.remove("employees.csv")
        print("CSV file deleted successfully.")

    except Exception as e:
        print("Delete Error:", e)

# -------------------------------
# Main Function
# -------------------------------
def main():

    write_text_file()

    read_text_file()

    write_csv_file()

    read_csv_file()

    rename_file()

    move_file()

    delete_file()

print("======= Python File Automation =======")

main()

print("\nTask Completed Successfully.")...
