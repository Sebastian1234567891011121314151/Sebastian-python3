import os

def shift_character(char, key, mode):
    ascii_val = ord(char) - 32
    
    if mode.lower() == "encrypt":
        ascii_val += key
    elif mode.lower() == "decrypt":
        ascii_val -= key
    
    ascii_val = ascii_val % 95
    ascii_val += 32
    
    return chr(ascii_val)

def shift_sentence(sentence, key, mode):
    encrypted_sentence = ""
    
    for char in sentence:
        encrypted_sentence += shift_character(char, key, mode)
    
    return encrypted_sentence

def shift_file(input_file, output_file, key, mode):
    with open(input_file, "r") as file:
        content = file.read()
    encrypted_content = shift_sentence(content, key, mode)
    with open(output_file, "w") as file:
        file.write(encrypted_content)



input_file=os.path.join(os.getcwd(),"encrypted.txt")
print(input_file)
output_file=os.path.join(os.getcwd(),"decrypted.file.txt")
print(output_file)

# shift_file(input_file,output_file,12,"decrypt")

print(shift_sentence("ftue ue ftq eqodqf yq55msq!", 12, "decrypt"))