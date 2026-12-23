import re
import os

# Project folder location
folder_path = os.path.dirname(os.path.abspath(__file__))

# Input files
input_files = [
    os.path.join(folder_path, "emails.txt"),
    os.path.join(folder_path, "emails2.txt")
]

# Output files
output_file = os.path.join(
    folder_path, "extracted_emails.txt"
)

report_file = os.path.join(
    folder_path, "email_report.txt"
)

# Email matching pattern
email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

# Store extracted results
results = None


# Extract emails from multiple files
def extract_emails():

    all_text = []

    for input_file in input_files:

        try:
            with open(input_file, "r", encoding="utf-8") as file:

                text = file.read()

                if text.strip():
                    all_text.append(text)

                else:
                    print(
                        f"Warning: {os.path.basename(input_file)} is empty."
                    )

        except FileNotFoundError:
            print(
                f"Warning: {os.path.basename(input_file)} not found."
            )

        except OSError as error:
            print("File reading error:", error)

    if not all_text:
        print("No readable text found in input files!")
        return None

    combined_text = "\n".join(all_text)

    # Extract emails
    emails = re.findall(email_pattern, combined_text)

    # Remove duplicates
    unique_emails = []
    seen_emails = set()

    for email in emails:

        normalized_email = email.lower()

        if normalized_email not in seen_emails:

            seen_emails.add(normalized_email)
            unique_emails.append(email)

    duplicate_count = len(emails) - len(unique_emails)

    # Count domains
    domain_counts = {}

    for email in unique_emails:

        domain = email.split("@")[1].lower()

        if domain in domain_counts:
            domain_counts[domain] += 1

        else:
            domain_counts[domain] = 1

    return {
        "emails": emails,
        "unique_emails": unique_emails,
        "duplicate_count": duplicate_count,
        "domain_counts": domain_counts
    }


# View extracted emails
def view_emails():

    if results is None:
        print("Please extract emails first!")
        return

    print("\n========== EXTRACTED EMAILS ==========")

    if results["unique_emails"]:

        for email in results["unique_emails"]:
            print(email)

    else:
        print("No email addresses found.")


# View domain summary
def domain_summary():

    if results is None:
        print("Please extract emails first!")
        return

    print("\n========== DOMAIN SUMMARY ==========")

    if results["domain_counts"]:

        for domain, count in results["domain_counts"].items():
            print(f"{domain}: {count} email(s)")

    else:
        print("No domains found.")


# Email statistics
def email_statistics():

    if results is None:
        print("Please extract emails first!")
        return

    print("\n========== EMAIL STATISTICS ==========")

    print("Total Email Entries:", len(results["emails"]))

    print(
        "Unique Email Addresses:",
        len(results["unique_emails"])
    )

    print(
        "Duplicate Entries Removed:",
        results["duplicate_count"]
    )

    print(
        "Different Domains Found:",
        len(results["domain_counts"])
    )


# Save extracted emails
def save_emails():

    if results is None:
        print("Please extract emails first!")
        return

    try:

        with open(output_file, "w", encoding="utf-8") as file:

            for email in results["unique_emails"]:
                file.write(email + "\n")

        print("\nEmails saved successfully!")
        print("Output File: extracted_emails.txt")

    except OSError as error:
        print("File saving error:", error)


# Generate email report
def generate_report():

    if results is None:
        print("Please extract emails first!")
        return

    report_lines = [
        "========== EMAIL EXTRACTION REPORT ==========",
        "",
        f"Total Email Entries: {len(results['emails'])}",
        f"Unique Email Addresses: {len(results['unique_emails'])}",
        f"Duplicate Entries Removed: {results['duplicate_count']}",
        f"Different Domains Found: {len(results['domain_counts'])}",
        "",
        "========== EXTRACTED EMAIL ADDRESSES =========="
    ]

    if results["unique_emails"]:
        report_lines.extend(results["unique_emails"])

    else:
        report_lines.append("No email addresses found.")

    report_lines.append("")
    report_lines.append("========== DOMAIN SUMMARY ==========")

    for domain, count in results["domain_counts"].items():
        report_lines.append(f"{domain}: {count} email(s)")

    try:

        with open(report_file, "w", encoding="utf-8") as file:

            file.write("\n".join(report_lines))

        print("\nEmail report generated successfully!")
        print("Report File: email_report.txt")

    except OSError as error:
        print("Report saving error:", error)


# Main menu
def main():

    global results

    while True:

        print("\n====================================")
        print("       EMAIL ADDRESS EXTRACTOR")
        print("====================================")

        print("1. Extract Emails")
        print("2. View Extracted Emails")
        print("3. View Domain Summary")
        print("4. Email Statistics")
        print("5. Save Extracted Emails")
        print("6. Generate Email Report")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            results = extract_emails()

            if results is not None:
                print("\nEmail extraction completed!")

                print(
                    "Total Unique Emails:",
                    len(results["unique_emails"])
                )

        elif choice == "2":
            view_emails()

        elif choice == "3":
            domain_summary()

        elif choice == "4":
            email_statistics()

        elif choice == "5":
            save_emails()

        elif choice == "6":
            generate_report()

        elif choice == "7":

            print("\nThank you for using Email Address Extractor!")
            break

        else:
            print("Invalid choice! Please select 1 to 7.")


# Run program
if __name__ == "__main__":
    main()