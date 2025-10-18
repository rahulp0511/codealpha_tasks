import re

def extract_emails(input_file, output_file):
    try:
        # Read the content of the input text file
        with open(input_file, "r") as file:
            text = file.read()

        # Regular expression to find email addresses
        emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)

        # Remove duplicates by converting to a set
        emails = list(set(emails))

        if emails:
            # Save extracted emails to another file
            with open(output_file, "w") as out:
                for email in emails:
                    out.write(email + "\n")

            print(f"✅ {len(emails)} email(s) extracted and saved to '{output_file}'.")
        else:
            print("⚠️ No email addresses found in the file.")

    except FileNotFoundError:
        print("❌ The input file was not found. Please check the file name/path.")

# Example usage
extract_emails("sample_text.txt", "emails_extracted.txt")
