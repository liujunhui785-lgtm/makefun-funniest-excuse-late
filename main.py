# The Funniest One-Line Excuse for Being Late
# make.fun entry: prints the one-line entry to stdout and writes entry.txt
ENTRY = 'I was on time until my toddler hid one shoe in the fridge and demanded a ransom of three grapes.'

if __name__ == "__main__":
    print(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
