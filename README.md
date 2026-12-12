# Python User generator - Usercraft.py

**UserCraft.py** is a username generator written in python. It's purpose is to generate usernames people might use on social media or in corporate environments.

**This tool is meant for authorized security assessments, unethical use of this tool is illegal!**

You can use it to help you make a wordlist for password spraying attempts during a security assessment or OSINT activity, based on the flags you use. 
Imagine **UserCraft.py** like a crafting bench: Add a persons name, and craft different usernames based on the flags you provide

The tool should work on every operating system with the python interpreter installed. If you are on Linux, add the Shebang `#!/usr/bin/env python3` to the first line of the code

## Requirements

- Python 3
- No external dependencies required. Usercraft only uses Python's standard library.

## Flags

Here are all the flags **UserCraft.py** supports

- `-h`, `--help`: get information on how to use the tool and flags
- `-f`, `--first-name`: first (legal) name of a person
- `-l`, `--last-name`: last (legal) name of a person
- `-b`, `--birthday`: append the birthday of a person to the generated usernames. Must follow the formats DD/MM/YY or DD/MM/YYYY, with or without the `/`
- `-w`, `--wordlist`: provide a wordlist with names to generate usernames
- `-y`, `--years`: append the current and last 5 years to the generated usernames. Not recommended for long wordlists
- `--common-numbers`: append common numbers people might add to their social media to each generated username. Not recommended with wordlists
- `--append`: after every username is generated, each of these usernames are being generated again with your chosen string
- `--append-force`: force every generated username to end with a chosen string 
- `--guide`: start an interactive guide to let you help generate usernames
- `-o`, `--output`: save every generated username to a wordlist

## Usage

The main usage of the tool looks like this

`python3 UserCraft.py [REQUIRED-FLAGS] [OPTIONAL-FLAGS]`

An example usage would look like this

`python3 UserCraft.py -f John -l Doe [OPTIONAL-FLAGS]`
> Optional flags are flags that aren't required for the tool to work. Examples for such flags would be `--append` , `-y` or `--output`

If you need a guide
`python3 UserCraft.py --guide [OPTIONAL-FLAGS]`
> Optional flags work with this guide, so you could save the output from the guide in a file

Or if you are using a wordlist
`python3 UserCraft.py -w wordlist.txt [OPTIONAL]`

**For wordlist usage, make sure every name in your wordlists follows the following format: John Doe**
> Everything else would be ignored, so names with a middlename would confuse the last name generation

## Examples

Here are some examples to help you generate usernames

- `python3 UserCraft.py -f John -l Doe --append 123 -o users.txt`
> generates usernames for John Doe and adds 123 to every generated users

- `python3 UserCraft.py -w names.txt --append-force '@example.com' -o emails.txt`
> generate emails for every name in your wordlist

- `python3 UserCraft.py -f Jane -l Doe --common-numbers -o socials.txt`
or
- `python3 UserCraft.py -f Jane -l Doe -y -o socials.txt`
> Both commands generate usernames that are common for social media accounts

## LICENSE

The Python UserCraft.py source code is licensed under the MIT license included in this repository. See LICENSE for the full license text.