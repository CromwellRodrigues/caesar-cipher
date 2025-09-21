import art


red =  "\033[31m"
green = "\033[32m"
reset = "\033[0m"

print(red)
print("Welcome to the Caesar Cipher!")
print(art.logo)
print(reset)


alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


# function to encrypt the text
def caesar_cipher(plain_text, shift_amount, encrypt=True): 
    if not encrypt:
        shift_amount *= -1
    cipher_text = ""
    for char in plain_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = (position + shift_amount) % 26
            new_char = alphabet[new_position] 
            cipher_text += new_char
            
            
        else:
            cipher_text += char
    return f"{direction}d text: {cipher_text}"

should_continue = True


while should_continue:
    
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    
    if direction not in ['encode', 'decode']:
        print("Invalid input. Please type 'encode' or 'decode'.")
        continue
    
    
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    code1= caesar_cipher(text, shift, direction == 'encode')
    print(code1)

    restart = input("Type 'yes' if you want to go again. Otherwise type 'no'.\n").lower() == 'yes'
    
    if restart == "no" :
        should_continue = False
        print("Goodbye")
    else: 
        should_continue = True