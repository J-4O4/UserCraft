'''
Made by @J-4O4 on GitHub -> https://github.com/J-4O4
UserCraft.py - generate common Usernames a human might use based on basic information about them

Use this tool to help you with password spraying attacks or finding a specifc person online through OSINT

LEGAL NOTICE: THIS TOOL IS ONLY MADE FOR ETHICAL AND LEGAL PURPOSES ONLY! UNETHICAL USE OF THIS TOOL IS ILLEGAL!
'''

# IMPORTS
from datetime import date, datetime
import argparse
import copy

# // GLOBALS \\
FirstName = ""
LastName = ""
Birthday = ""
fetchedUsers = []
CommonNumbers = [1, 2, 3, 67, 69, 404, 420, 999, 1000, 1337]
ToGenerate = []
GeneratedUsers = []
first_names = []
last_names = []

# // --------------- START DEFINING FUNCTIONS ------------------------ \\
# Check if the name contains any invalid characters
def validate_name(name):
    name = name.strip()
    return bool(name) and all(
        char.isalpha() or char in " -'"
        for char in name
    )

allowed_special = "@._-+!"

def validate_append(value):
    return bool(value) and all(
        char.isalnum() or char in allowed_special
        for char in value
    )

# Common naming conventions
def common_naming(first, last): # Will perform basic naming operations based on first and last name
    global GeneratedUsers
    first = str(first)
    last = str(last)
    if(first !='' and last !=''): 
        GeneratedUsers.append((first + last).lower())
        GeneratedUsers.append((last + first).lower())
        GeneratedUsers.append((f"{first}.{last}").lower())
        GeneratedUsers.append((f"{last}.{first}").lower())
        GeneratedUsers.append((first[0] + last).lower())
        GeneratedUsers.append((last[0] + first).lower())
        GeneratedUsers.append((f"{first[0]}.{last}").lower())
        GeneratedUsers.append((f"{last[0]}.{first}").lower())
        GeneratedUsers.append((f"{first}.{last[0]}").lower())
        GeneratedUsers.append((f"{last}.{first[0]}").lower())
    else:
        raise ValueError("Missing first or last name. Both a first name and a last name are required.")

def append_years(): # Append The last 5 years
    global GeneratedUsers

    OldGeneratedUsers = copy.copy(GeneratedUsers)
    previous_years = []
    for i in range(0,6):
        previous_year = date.today().year -i
        previous_years.append(str(previous_year))

    for year in previous_years:
        for entry in OldGeneratedUsers:
            GeneratedUsers.append(entry + year)

# Check if the provided date is valid
def val_time(val_date):
    if(len(val_date) == 6): # format DDMMYY
        dateObject = datetime.strptime(val_date, '%d%m%y')
        return True
    elif(len(val_date) == 8 and "/" in val_date): # format DD/MM/YY
        dateObject = datetime.strptime(val_date, '%d/%m/%y')
        return True
    elif(len(val_date) == 8): # format DDMMYYYY
        dateObject = datetime.strptime(val_date, '%d%m%Y')
        return True
    elif(len(val_date) == 10 and "/" in val_date): # format DD/MM/YYYY
        dateObject = datetime.strptime(val_date, '%d/%m/%Y')
        return True
    else:
        raise ValueError("The provided birthday doesn't match an expected date format. Try DD/MM/YY or DD/MM/YYYY")

# Only works without wordlists. Appends the birthday of a person to previously generated names
def append_birthday(birthday):
    val_time(birthday)

    OldGeneratedUsers = copy.copy(GeneratedUsers)

    sanitized = birthday.replace("/", "")
    year = sanitized[4:]

    for entry in OldGeneratedUsers:
        GeneratedUsers.append(entry + sanitized)
        GeneratedUsers.append(entry + year)

# Append user specified values to previously (or not previously) generated usernames
def append_values(string, flag):
    global GeneratedUsers

    if(validate_append(string)):
        OldGeneratedUsers = copy.copy(GeneratedUsers)

        if(flag == '--append-force'):
            reworkedUsers = []
            for entry in OldGeneratedUsers:
                reworkedUsers.append(entry + string)

            GeneratedUsers = reworkedUsers
        else:
            for entry in OldGeneratedUsers:
                GeneratedUsers.append(entry + string)
    else:
        raise ValueError("Your appending string contains invalid characters")

# Short naming conventions typically found in corporate environments
def short_names(first, last):
    short_first = ""
    short_last = ""
    count_first = 0
    count_last = 0

    for _ in first:
        if (count_first <= 2):
            short_first = f"{short_first}{first[count_first]}"
        else:
            count_first = 0
            break
        count_first += 1

    for _ in last:
        if (count_last <= 2):
            short_last = short_last + last[count_last]
        else:
            count_last = 0
            break
        count_last += 1

    GeneratedUsers.append((short_first + short_last).lower())
    GeneratedUsers.append((short_last + short_first).lower())
    GeneratedUsers.append((f"{short_first}.{short_last}").lower())
    GeneratedUsers.append((f"{short_last}.{short_first}").lower())

# Generate main usernames
def Ad_user_generation(first, last, birthday): # Common username patterns in corporate environments 
    try:
        common_naming(first, last)
        short_names(first, last)
    except ValueError as error:
        print(f"[!] Error while generating users for {first!r} {last!r}: {error}")
        return
    
    if(birthday):
        try:
            append_birthday(birthday)
        except ValueError as error:
            print(f"[!] Error while trying to append birthday: {error}")

# Append common numbers people might add to their social media
def add_common_nums():
    global GeneratedUsers, CommonNumbers

    OldGeneratedUsers = copy.copy(GeneratedUsers)

    for entry in OldGeneratedUsers:
        for number in CommonNumbers:
            GeneratedUsers.append(entry + str(number))

# Work through the names in a wordlist
def process_files(filepath):

    try:
        with open(filepath, "r") as f:
            words = [line.strip() for line in f if line.strip()]
        print(f"[*] Loaded {len(words)} names from {filepath}")
        return words
    except FileNotFoundError:
        print(f"[!] Error: '{filepath}' not found.")
        return []

# Save generated usernames to a file
def save_to_file(file_name):

    with open(file_name, "w") as f:
        for entry in GeneratedUsers:
            f.write(entry+'\n')
    print(f"[*] Wrote {len(GeneratedUsers)} names in {file_name}")

    return []

# Get the names from a wordlist and format them for user generation
def fetch_names_from_list(wordlist):
    global ToGenerate, first_names, last_names

    if (wordlist != ''):
        wordlist = process_files(wordlist)
        for fullName in wordlist:
            if(not validate_name(fullName)):
                print(f"[!] skipping name {fullName!r} because it contains invalid characters")
            else:
                ToGenerate.append(fullName)

        for Entry in ToGenerate:
            # First of all, get an entry in the ToGenerate list
            first_name = ""
            last_name = ""
            get_first_name = True
            get_last_name = False
            for char in Entry:
            # Now, check when the first name is over (Separated by space), then collect the last name
                if get_first_name:
                    if (char == ' '):
                        get_first_name = False
                        get_last_name = True
                    else:
                        first_name += char
                elif get_last_name:
                    if (char != ' '):
                        last_name += char
               
            first_names.append(first_name)
            last_names.append(last_name)
        return first_names, last_names
    else:
        return []

# Use the formatted users from a wordlist to generate usernames
def process_fetched_names(): # Works only with wordlists
    global first_names, last_names
    
    for first_name, last_name in zip(first_names, last_names, strict=True):
        Ad_user_generation(first_name, last_name, None)

# Perform actions on generated usernames based on optional following flags
def perform_optional_flags(flag, value):
    global ToGenerate
    
    if(flag !=''):
        if(flag == '--append' or flag == '--append-force'):
            if(value !=''):
                append_values(value, flag)

        if(flag == '--years'):
            append_years()
        if(flag == '--common-numbers'):
            add_common_nums()
        if(flag == '--output'):
            save_to_file(value)

# // --------------- END OF FUNCTIONS ------------------------ \\

# // THE MAIN FUNCTION
def main():
    global FirstName, LastName, Birthday, Wordlist, fetchedUsers

# ---------------- // DEFINING FLAGS \\ -----------------------------------
    parser = argparse.ArgumentParser(
        description="Usercraft - Username Generator"
    )

    # Required input arguments
    parser.add_argument(
        "-f", "--first-name",
        dest="first_name",
        help="First (legal) name"
    )

    parser.add_argument(
        "-l", "--last-name",
        dest="last_name",
        help="Last (legal) name"
    )

    parser.add_argument(
        "-w", "--wordlist",
        help="Wordlist with full names"
    )

    # Optional arguments
    parser.add_argument(
        "-b", "--birthday",
        help="Append the birthday of a person (Doesn't work with wordlists). The date must follow one of these formats DD/MM/YY or DD/MM/YYYY either with or without '/'"
    )

    parser.add_argument(
        "-y", "--years",
        action="store_true",
        help="Append the current year and last 5 years to each username"
    )

    parser.add_argument(
        "--common-numbers",
        dest="common_numbers",
        action="store_true",
        help="Append common numbers people might add to their social media usernames (recommended for social media OSINT). This generates lengthy output, so it's recommended to not use it with wordlists"
    )

    parser.add_argument(
        "--append",
        dest="append_value",
        metavar="STRING",
        help="Append a chosen string to all previously generated users"
    )

    parser.add_argument(
        "--append-force",
        dest="append_force",
        metavar="STRING",
        help="Force every generated user to end with a chosen string"
    )

    parser.add_argument(
        "--guide",
        action="store_true",
        help="Start interactive guide"
    )

    parser.add_argument(
        "-o", "--output",
        help="Save the generated users. If you chose an existing file, it will overwrite its contents. If that file doesn't exist, a new file will be created"
    )
# -----------------------------------------------------------------------

    args = parser.parse_args()

    # Check input combinations
    if args.guide and (args.first_name or args.last_name or args.wordlist):
        parser.error("[!] --guide cannot be combined with -f, -l or -w")

    if args.wordlist and (args.first_name or args.last_name):
        parser.error("[!] Use either -w or -f/-l, not both")

    if args.wordlist and args.birthday:
        parser.error("[!] --birthday cannot be used with wordlists")

    if (args.first_name and not args.last_name) or (args.last_name and not args.first_name):
        parser.error("[!] Both -f and -l are required when using individual names")

    if args.append_value is not None and not validate_append(args.append_value):
        parser.error("--append contains invalid characters")

    if args.append_force is not None and not validate_append(args.append_force):
        parser.error("--append-force contains invalid characters")

    if not args.guide and not args.wordlist and not args.first_name:
        parser.print_help()
        return

    # Interactive guide
    if args.guide:
        FirstName = input("[*] What's the first (legal) name?: ")
        LastName = input("[*] What's the last (legal) name?: ")

        if args.birthday is not None:
            Birthday = args.birthday
        else:
            Birthday = input("[*] What's the person's birthday? (DD/MM/YY): ")

        if Birthday == '':
            wordlist = input("[*] Do you have a wordlist?: ")

            if wordlist == '':
                FirstName = FirstName.strip()
                LastName = LastName.strip()

                if validate_name(FirstName) and validate_name(LastName):
                    Ad_user_generation(FirstName, LastName, None)
                else:
                    print(f"[!] Didn't generate usernames for {FirstName!r} {LastName!r} as the name contains bad characters")

            fetch_names_from_list(wordlist)

            process_fetched_names()

        else:
            FirstName = FirstName.strip()
            LastName = LastName.strip()

            if validate_name(FirstName) and validate_name(LastName):
                Ad_user_generation(FirstName, LastName, Birthday)
            else:
                print(f"[!] Didn't generate usernames for {FirstName!r} {LastName!r} as the name contains bad characters")

    # Wordlist input
    elif args.wordlist:
        fetch_names_from_list(args.wordlist)

        process_fetched_names()
    # Individual name input
    else:
        FirstName = args.first_name
        LastName = args.last_name
        Birthday = args.birthday if args.birthday is not None else ''
        if (FirstName != '' and LastName !=''):
            FirstName = FirstName.strip()
            LastName = LastName.strip()

            if validate_name(FirstName) and validate_name(LastName):
                Ad_user_generation(FirstName, LastName, Birthday)
            else:
                print(f"[!] Didn't generate usernames for {FirstName!r} {LastName!r} as the name contains bad characters")
        else:
            print("[!] Can't generate users out of empty names")

    # Process optional flags
    if args.years:
        perform_optional_flags("--years", "")

    if args.common_numbers:
        perform_optional_flags("--common-numbers", "")

    if args.append_value is not None:
        perform_optional_flags("--append", args.append_value)

    if args.append_force is not None:
        perform_optional_flags("--append-force", args.append_force)
    
    if args.output is not None:
        perform_optional_flags("--output", args.output)


    # Print generated usernames
    if GeneratedUsers != [] and not args.output is not None:
        for entry in GeneratedUsers:
            print(entry)
        
        print(f"[+] Generated {len(GeneratedUsers)} usernames")

if __name__ == "__main__":
    main()



