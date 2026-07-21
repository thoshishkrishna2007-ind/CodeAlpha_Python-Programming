"""
==============================================================
          CODEALPHA PYTHON PROGRAMMING INTERNSHIP
          TASK 3 - EMAIL ADDRESS EXTRACTOR
==============================================================

Developed By : VENKAT THOSHISH KRISHNA

Description:
-------------
This Python program extracts all valid email addresses
from a text file using Regular Expressions (Regex)
and saves them into another text file.

Features:
---------
✔ Reads data from input.txt
✔ Finds all valid email addresses
✔ Removes duplicate emails
✔ Saves extracted emails
✔ Displays extraction summary

Concepts Used:
--------------
• Regular Expressions (re)
• File Handling
• Functions
• Exception Handling

==============================================================
"""

import re

# ------------------------------------------------------------
# Function to Extract Emails
# ------------------------------------------------------------

def extract_emails():

    input_file = "input.txt"
    output_file = "extracted_emails.txt"

    try:

        with open(input_file, "r", encoding="utf-8") as file:
            content = file.read()

        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

        emails = re.findall(email_pattern, content)

        unique_emails = sorted(set(emails))

        with open(output_file, "w", encoding="utf-8") as file:

            file.write("Extracted Email Addresses\n")
            file.write("=" * 30 + "\n\n")

            for email in unique_emails:
                file.write(email + "\n")

        print("=" * 55)
        print("      EMAIL EXTRACTION COMPLETED")
        print("=" * 55)

        print(f"\nTotal Emails Found : {len(unique_emails)}")
        print(f"Saved Successfully : {output_file}")

    except FileNotFoundError:
        print("Error: input.txt not found!")

    except Exception as e:
        print("Unexpected Error:", e)


# ------------------------------------------------------------
# Program Entry
# ------------------------------------------------------------

if __name__ == "__main__":
    extract_emails()