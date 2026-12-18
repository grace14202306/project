def get_choice(prompt, valid):
   while True:
      choice = input(prompt).strip()
      if choice in valid:
         return choice
      print("Invalid choice, try again")
def get_key():
   while True:
      key = input("Key (word or number):")
      if key != "":
         return key
      print("Key cannot be empty")
def texttonumber():
    text = input("Text: ")
    if text == "":
        print("Text cannot be empty,")
        return
    key = get_key()
    result = ""
    for i in range(len(text)):
        shift = ord(key[i % len(key)])
        number = ord(text[i]) + shift
        result = result + str(number) + " "
    print("Result:", result.strip())
def numbertotext():
    data = input("Numbers (separate with space): ").split()
    if len(data) == 0:
        print("Numbers cannot be empty.")
        return
    key = get_key()
    result = ""
    try:
        for i in range(len(data)):
            shift = ord(key[i % len(key)])
            result = result + chr(int(data[i]) - shift)
    except (ValueError, OverflowError):
      print("Invalid numbers. Use whole numbers from the text to number result.")
      return
    print("Result: ", result)
def main():
  programs = {"1" : texttonumber, "2" : numbertotext}           
  while True: 
      print("=== Converter ===")
      print("1. Text to number")      
      print("2. Number to text")
      print("0. Exit")
      choice= get_choice("Please select a number: ", {"0", *programs})
      if choice == "0":
        print("Goodbye!")
        break
      programs[choice]()

if __name__ == "__main__":
  main()