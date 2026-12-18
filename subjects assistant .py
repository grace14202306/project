def get_number(prompt):
   while True:
      try:
         return float(input(prompt))
      except ValueError:
         print("Invalid input, please enter a valid number")

def get_choice(prompt, valid):
   while True:
      choice = input(prompt).strip()
      if choice in valid:
         return choice
      print("Invalid choice, try again")

#math
import math 

def basicoperations():
  options= {"1" : addition, "2" : substraction, "3" : multiplication, "4" : division}
  while True:
    print("\nChoose the program you want to use:")
    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("0. return to main menu")
    choice= get_choice("Please select a number: ", {"0", *options})
    if choice == "0":
      return main()
    options[choice]()

def addition():
   a = get_number("Enter first number: ")
   b = get_number("Enter second number: ")
   print(f"Result: {a} + {b} = {a+b}")
def substraction():
   a = get_number("Enter first number: ")
   b = get_number("Enter second number: ")
   print(f"Result: {a} - {b} = {a-b}")
def multiplication():
   a = get_number("Enter first number: ")
   b = get_number("Enter second number: ")
   print(f"Result: {a} x {b} = {a*b}")
def division():
   a = get_number("Enter first number: ")
   b = get_number("Enter second number: ")
   print(f"Result: {a} / {b} = {a/b}")

def main_area2d():
  options= {"1" : area_square, "2" : area_triangle}
  while True:
    print("\nChoose the program you want to use:")
    print("1. Area of square")
    print("2. Area of triangle")
    print("0. return to main menu")
    choice= get_choice("Please select a number: ", {"0", *options})
    if choice == "0":
      return main()
    options[choice]()

def area_square():
   s = float(input("Side: "))
   print(f"Area of square = ", (s*s))
def area_triangle():
   b = float(input("Base: "))
   h = float(input("Height: "))
   print(f"Area of triangle = ", (b*h/2))

def volume3d():
   options= {"1" : volume_cube, "2" : volume_cuboid}
   while True:
       print("\nChoose the program you want to use:")
       print("1. Volume of Cube")
       print("2. Volume of cuboid")
       print("0. return to main menu")
       choice= get_choice("Please select a number: ", {"0", *options})
       if choice == "0":
         return main()
       options[choice]()

def volume_cube():
   s = float(input("Side:"))
   print(f"Volume of cube = ", (s*s*s))
def volume_cuboid():
   h = float(input("Height:"))
   l = float(input("Length: "))
   w = float(input("Width: "))
   print(f"Volume of cube = ", (h*l*w))

def factorial():
  n = get_number("Number: ")
  if  n < 0 or n != int(n):
      print("Error: enter a whole number (0 or more)")
  else:
    n = int(n)
    result = 1
    for i in range(1, n+1):
        result = result*i
    print(f"Result: {n}! = {result}")

def math_program():
  features= {"1" : basicoperations, "2" : main_area2d, "3": volume3d, "4": factorial}
  while True:
    print("\nChoose the program you want to use:")
    print("1. Basic operations")
    print("2. Area of 2d shapes")
    print("3. Volume of 3d shapes")
    print("4. Factorial")
    print("0. return to main menu")
    choice= get_choice("Please select a number: ", {"0", *features})
    if choice == "0":
      return main()
    features[choice]()

#biology
def transcribe(dna):
    pair = {"A":"U", "T": "A", "G":"C", "C":"G"} #ATGC
    rna = "" #string kosong untuk tempat hasil transkripsi nucleic acid
    for base in dna:
        rna = rna + pair[base]
    print(f"DNA: {dna}")
    print(f"RNA: {rna}")
def nucleic_acid():
    seq = input("Nucleic acid sequence (example: ATGC): ").strip().upper() #library upper so all output is caps, strip for erasing spaces
    if seq == "":
        print("Sequence cannot be empty.")
        return
    for base in seq:
        if base not in "ATGCU":
            print(f"Invalid base '{base}'. Use A, T, G, C, or U.")
            return
    if "T" in seq and "U" in seq:
      print("Invalid: a sequence cannot have both T (DNA) and U (RNA).")
      return
    #find the category
    if "T" in seq:
       category = "DNA"
    elif "U" in seq:
       category = "RNA"
    else:
        print("Only A, G, C foumd, so it can be DNA or RNA.")
        print("1. DNA")
        print("2. RNA")
        choice = get_choice("input the number: ", ["1", "2"])
        if choice == "1":
          category = "DNA"
        else:
          category = "RNA"
    print(f"Category: ", category)
    #transcription
    if category == "DNA":
       transcribe(seq)
    else:
       print("This is already RNA, so it cannot be transcribed.")

food = {
    "grass": ["grasshopper", "rabbit", "deer", "zebra"],
    "grasshopper": ["frog", "bird"],
    "frog": ["snake"],
    "snake": ["eagle", "hawk"],
    "rabbit": ["fox", "eagle"],
    "leaves": ["caterpillar", "deer"],
    "caterpillar": ["bird"],
    "seeds": ["mouse", "bird"],
    "mouse": ["owl", "snake"],
    "algae": ["small fish"],
    "plankton": ["small fish"],
    "small fish": ["big fish"],
    "big fish": ["shark"],
    "zebra": ["lion"],
    "deer": ["tiger"]
}
def food_chain():
    name = input("Living things(example: snake): ").strip().lower()
    if name == "":
           print("Name cannot be empty.")
           return
    if name in food:
      print(f"After {name}: {food[name]}")
    elif name in food.values():
        print(f"{name} is at the top of food chain.")
    else:
      print("Data not found")

type = {
    "lion": "carnivore",
    "rabbit": "herbivore",
    "tiger": "carnivore",
    "elephant": "herbivore",
    "wolf": "carnivore",
    "deer": "herbivore",
    "bear": "omnivore",
    "monkey": "omnivore",
    "giraffe": "herbivore",
    "zebra": "herbivore",
    "fox": "omnivore",
    "crocodile": "carnivore",
    "cow": "herbivore",
    "pig": "omnivore",
    "chicken": "omnivore",
    "eagle": "carnivore",
    "shark": "carnivore",
    "panda": "herbivore",
    "horse": "herbivore",
    "dog": "omnivore",
    "cat": "carnivore",
    "goat": "herbivore",
    "sheep": "herbivore",
    "duck": "omnivore",
    "rat": "omnivore",
    "squirrel": "omnivore",
    "hippopotamus": "herbivore",
    "rhinoceros": "herbivore",
    "kangaroo": "herbivore",
    "dolphin": "carnivore",
    "whale": "carnivore",
    "snake": "carnivore",
    "frog": "carnivore",
    "turtle": "omnivore",
    "owl": "carnivore",
    "bat": "omnivore",
    "ant": "omnivore",
    "butterfly": "herbivore",
    "bee": "herbivore",
    "grasshopper": "herbivore"
}
def animal_classification():
    animal = input("Enter animal(example: lion): ").strip().lower()
    if animal == "":
        print("Animal cannot be empty.")
        return
    if animal in type:
        print(f"It is a {type[animal]}")
    else:
      print("Data not found")

def bio_program():
    features= {"1" : nucleic_acid, "2": food_chain, "3": animal_classification}
    while True:
       print("\nChoose the program you want to use:")
       print("1. DNA to RNA transcription")
       print("2. Food chain")
       print("3. Aninmal classification")
       print("0. return to main menu")
       choice= get_choice("Please select a number: ", {"0", *features})
       if choice == "0":
         return main()
       features[choice]()


#chemistry
elements = {
    "1": ("H", "Hydrogen", 1.008),
    "2": ("He", "Helium", 4.0026),
    "3": ("Li", "Lithium", 6.94),
    "4": ("Be", "Beryllium", 9.0122),
    "5": ("B", "Boron", 10.81),
    "6": ("C", "Carbon", 12.011),
    "7": ("N", "Nitrogen", 14.007),
    "8": ("O", "Oxygen", 15.999),
    "9": ("F", "Fluorine", 18.998),
    "10": ("Ne", "Neon", 20.180),
    "11": ("Na", "Sodium", 22.990),
    "12": ("Mg", "Magnesium", 24.305),
    "13": ("Al", "Aluminium", 26.982),
    "14": ("Si", "Silicon", 28.085),
    "15": ("P", "Phosphorus", 30.974),
    "16": ("S", "Sulfur", 32.06),
    "17": ("Cl", "Chlorine", 35.45),
    "18": ("Ar", "Argon", 39.948),
    "19": ("K", "Potassium", 39.098),
    "20": ("Ca", "Calcium", 40.078),
    "21": ("Sc", "Scandium", 44.956),
    "22": ("Ti", "Titanium", 47.867),
    "23": ("V", "Vanadium", 50.942),
    "24": ("Cr", "Chromium", 51.996),
    "25": ("Mn", "Manganese", 54.938),
    "26": ("Fe", "Iron", 55.845),
    "27": ("Co", "Cobalt", 58.933),
    "28": ("Ni", "Nickel", 58.693),
    "29": ("Cu", "Copper", 63.546),
    "30": ("Zn", "Zinc", 65.38),
    "31": ("Ga", "Gallium", 69.723),
    "32": ("Ge", "Germanium", 72.630),
    "33": ("As", "Arsenic", 74.922),
    "34": ("Se", "Selenium", 78.971),
    "35": ("Br", "Bromine", 79.904),
    "36": ("Kr", "Krypton", 83.798),
    "37": ("Rb", "Rubidium", 85.468),
    "38": ("Sr", "Strontium", 87.62),
    "39": ("Y", "Yttrium", 88.906),
    "40": ("Zr", "Zirconium", 91.224),
    "41": ("Nb", "Niobium", 92.906),
    "42": ("Mo", "Molybdenum", 95.95),
    "43": ("Tc", "Technetium", 98),
    "44": ("Ru", "Ruthenium", 101.07),
    "45": ("Rh", "Rhodium", 102.91),
    "46": ("Pd", "Palladium", 106.42),
    "47": ("Ag", "Silver", 107.87),
    "48": ("Cd", "Cadmium", 112.41),
    "49": ("In", "Indium", 114.82),
    "50": ("Sn", "Tin", 118.71),
    "51": ("Sb", "Antimony", 121.76),
    "52": ("Te", "Tellurium", 127.60),
    "53": ("I", "Iodine", 126.90),
    "54": ("Xe", "Xenon", 131.29),
    "55": ("Cs", "Cesium", 132.91),
    "56": ("Ba", "Barium", 137.33),
    "57": ("La", "Lanthanum", 138.91),
    "58": ("Ce", "Cerium", 140.12),
    "59": ("Pr", "Praseodymium", 140.91),
    "60": ("Nd", "Neodymium", 144.24),
    "61": ("Pm", "Promethium", 145),
    "62": ("Sm", "Samarium", 150.36),
    "63": ("Eu", "Europium", 151.96),
    "64": ("Gd", "Gadolinium", 157.25),
    "65": ("Tb", "Terbium", 158.93),
    "66": ("Dy", "Dysprosium", 162.50),
    "67": ("Ho", "Holmium", 164.93),
    "68": ("Er", "Erbium", 167.26),
    "69": ("Tm", "Thulium", 168.93),
    "70": ("Yb", "Ytterbium", 173.05),
    "71": ("Lu", "Lutetium", 174.97),
    "72": ("Hf", "Hafnium", 178.49),
    "73": ("Ta", "Tantalum", 180.95),
    "74": ("W", "Tungsten", 183.84),
    "75": ("Re", "Rhenium", 186.21),
    "76": ("Os", "Osmium", 190.23),
    "77": ("Ir", "Iridium", 192.22),
    "78": ("Pt", "Platinum", 195.08),
    "79": ("Au", "Gold", 196.97),
    "80": ("Hg", "Mercury", 200.59),
    "81": ("Tl", "Thallium", 204.38),
    "82": ("Pb", "Lead", 207.2),
    "83": ("Bi", "Bismuth", 208.98),
    "84": ("Po", "Polonium", 209),
    "85": ("At", "Astatine", 210),
    "86": ("Rn", "Radon", 222),
    "87": ("Fr", "Francium", 223),
    "88": ("Ra", "Radium", 226),
    "89": ("Ac", "Actinium", 227),
    "90": ("Th", "Thorium", 232.04),
    "91": ("Pa", "Protactinium", 231.04),
    "92": ("U", "Uranium", 238.03),
    "93": ("Np", "Neptunium", 237),
    "94": ("Pu", "Plutonium", 244),
    "95": ("Am", "Americium", 243),
    "96": ("Cm", "Curium", 247),
    "97": ("Bk", "Berkelium", 247),
    "98": ("Cf", "Californium", 251),
    "99": ("Es", "Einsteinium", 252),
    "100": ("Fm", "Fermium", 257),
    "101": ("Md", "Mendelevium", 258),
    "102": ("No", "Nobelium", 259),
    "103": ("Lr", "Lawrencium", 266),
    "104": ("Rf", "Rutherfordium", 267),
    "105": ("Db", "Dubnium", 268),
    "106": ("Sg", "Seaborgium", 269),
    "107": ("Bh", "Bohrium", 270),
    "108": ("Hs", "Hassium", 277),
    "109": ("Mt", "Meitnerium", 278),
    "110": ("Ds", "Darmstadtium", 281),
    "111": ("Rg", "Roentgenium", 282),
    "112": ("Cn", "Copernicium", 285),
    "113": ("Nh", "Nihonium", 286),
    "114": ("Fl", "Flerovium", 289),
    "115": ("Mc", "Moscovium", 290),
    "116": ("Lv", "Livermorium", 293),
    "117": ("Ts", "Tennessine", 294),
    "118": ("Og", "Oganesson", 294)
}

def find_element():
    key = input("Enter atomic number, symbol, or name:").strip().lower()
    for number in elements:
        symbol, name, mass = elements[number]
        if key == number or key == symbol.lower() or key == name.lower():
         print(f"atomic number: {number}")
         print(f"symbol: {symbol}")
         print(f"name: {name}")
         print(f"atomic mass: {mass}")
         return
    print("Element not found")

def mole():
   concentration = get_number("Enter concentration:")
   volume = get_number("Enter volume:")
   mole = concentration * volume
   print("mole = ", mole)

text_to_number = {
    'a': 1,'b': 2,'c': 3,'d': 4,'e': 5, 'f': 6,'g': 7,'h': 8,
    'i': 9,
    'j': 10,
    'k': 11,
    'l': 12,
    'm': 13,
    'n': 14,
    'o': 15,
    'p': 16,
    'q': 17,
    'r': 18,
    's': 19,
    't': 20,
    'u': 21,
    'v': 22,
    'w': 23,
    'x': 24,
    'y': 25,
    'z': 26
}

def text_converter():
    text = input("Enter your text: ").lower().strip()
    result = []
    for i in text:
        if i in text_to_number:
            result.append(text_to_number[i])
    print("Converted numbers:", result)

number_to_text = {
    1: 'a',2: 'b',3: 'c',4: 'd',5: 'e',6: 'f', 7: 'g', 8: 'h',9: 'i',
    10: 'j', 11: 'k', 12: 'l', 13: 'm',14: 'n',  15: 'o', 16: 'p', 17: 'q', 
    18: 'r',  19: 's',20: 't',21: 'u',22: 'v', 23: 'w', 24: 'x',25: 'y',26: 'z'
}

def number_converter():
    numbers = input("Enter numbers (separated by spaces): ")
    result = []

    for number in numbers.split():
        if int(number) in number_to_text:
            result.append(number_to_text[int(number)])

    print("Converted:", "".join(result))

def chem_program():
    features= {"1" : find_element, "2": mole, "3": text_converter, "4": number_converter}
    while True:
        print("\nChoose the program you want to use:")
        print("1. Elements")
        print("2. Calculate mole")
        print("3. Text to number")
        print("4. Number to text")
        print("0. return to main menu")
        choice= get_choice("Please select a number: ", {"0", *features})
        if choice == "0":
            return main()
        features[choice]()


#physics
def speed():
   s = get_number("Distance (m):")
   t = get_number("Time (s):")
   if t == 0:
      print("Error: time cannot be zero")
   else:
      print(f"Speed = {s}/{t} = {s/t}m/s")
def mass():
   s = get_number("Rho (kg/m^3):")
   t = get_number("Volume (m^3):")
   if t == 0:
      print("Error: volume cannot be zero")
   else:
      print(f"Mass = {s}*{t} = {s*t}kg")
def newton():
    s = get_number("mass (kg):")
    t = get_number("acceleration (m/s^2):")
    if t == 0:
        print("Error: acceleration cannot be zero")
    else:
        print(f"Newton = {s}*{t} = {s*t}N")

def phy_program():
    features= {"1" : speed, "2": mass, "3": newton}
    while True:
        print("\nChoose the program you want to use:")
        print("1. Calculate speed")
        print("2. Calculate mass")
        print("3. Calculate newton")
        print("0. return to main menu")
        choice= get_choice("Please select a number: ", {"0", *features})
        if choice == "0":
            return main()
        features[choice]()


#main menu
def main():
  programs = {"1" : math_program, "2" : phy_program, "3" : chem_program, "4" : bio_program}           
  while True: 
      print("=== PyPelajar ===")
      print("1. Math")      
      print("2. Physics")
      print("3. Chemistry")
      print("4. Biology")
      print("0. Exit")
      choice= get_choice("Please select a number: ", {"0", *programs})
      if choice == "0":
        print("Goodbye!")
        break
      programs[choice]()

if __name__ == "__main__":
  main()
