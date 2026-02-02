# Step 1
# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.

# Step 2

# TODO-1: Create a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as inputs.
# TODO-2: Inside the 'decrypt()' function, shift each letter of the 'original_text' *backwards* in the alphabet
#  by the shift amount and print the decrypted text.
# TODO-3: Combine the 'encrypt()' and 'decrypt()' functions into one function called 'caesar()'.
#  Use the value of the user chosen 'direction' variable to determine which functionality to use.

# Step 3

# TODO-1: Import and print the logo from art.py when the program starts.
# TODO-2: What happens if the user enters a number/symbol/space?
# TODO-3: Can you figure out a way to restart the cipher program?


import art

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z']
print(art.logo)


# def encrypt(original_text, shift_amount):
#
#     cipher_text = ""
#     for letters in original_text:
#         shifted_position = alphabet.index(letters) + shift_amount
#
#         shifted_position = shifted_position % len(alphabet)
#         cipher_text += alphabet[shifted_position]
#
#     print(f"Here is the encoded result: {cipher_text}")
#
# encrypt(original_text=text, shift_amount=shift)
#
#
# def decrypt(original_text, shift_amount):
#
#     decipher_text = ""
#     for letter in original_text:
#         shifted_position = alphabet.index(letter) - shift_amount
#
#         decipher_text += alphabet[shifted_position]
#
#     print(f"Here is the decoded text: {decipher_text}")
#
# decrypt(original_text=text, shift_amount=shift)

def caesar(original_text, shift_amount, encode_or_decode):
    if encode_or_decode == "decode":
        shift_amount *= -1

    output_text = ""
    for letters in original_text:
        if letters not in alphabet:
            output_text += letters
        else:
            shifted_position = alphabet.index(letters) + shift_amount

            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]

    print(f"Here is the {encode_or_decode}d text: {output_text}")


caesar_continue = True

while caesar_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
    text = input("Type your message: \n").lower()
    shift = int(input("Enter the shift number: \n"))

    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)

    restart = input("Type 'yes' if you want to run caesar again. Otherwise, type 'no'. \n").lower()

    if restart == "no":
        caesar_continue = False
        print("Goodbye")
