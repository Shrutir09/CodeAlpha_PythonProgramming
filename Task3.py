# Task automation with python scripts

import os
import shutil
import re
import requests
from bs4 import BeautifulSoup

# 1. Move JPG Files

def move_jpg_files():
    source = input("Enter source folder path: ")
    destination = input("Enter destination folder path: ")

    if not os.path.exists(destination):
        os.makedirs(destination)

    moved = 0

    for file in os.listdir(source):
        if file.endswith(".jpg"):
            src_path = os.path.join(source, file)
            dest_path = os.path.join(destination, file)

            shutil.move(src_path, dest_path)
            moved += 1
            print(f"Moved: {file}")

    print(f"Total files moved: {moved}")

# 2. Extract Emails

def extract_emails():
    input_file = input("Enter input .txt file path: ")
    output_file = input("Enter output file path: ")

    try:
        with open(input_file, "r") as file:
            content = file.read()

        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+", content)

        with open(output_file, "w") as file:
            for email in emails:
                file.write(email + "\n")

        print(f"{len(emails)} emails extracted and saved!")

    except FileNotFoundError:
        print("File not found!")

# 3. Scrape Website Title

def scrape_website():
    url = input("Enter website URL: ")

    try:
        response = requests.get(url)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            title = soup.title.string if soup.title else "No title found"
            print("Website Title:", title)
        else:
            print("Failed to fetch website")

    except Exception as e:
        print("Error:", e)

# MAIN MENU

def main():
    while True:
        print("\n===== TASK AUTOMATION MENU =====")
        print("1. Move JPG Files")
        print("2. Extract Emails from File")
        print("3. Scrape Website Title")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            move_jpg_files()

        elif choice == "2":
            extract_emails()

        elif choice == "3":
            scrape_website()

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.")


# Run program
main()