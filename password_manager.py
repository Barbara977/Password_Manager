#json encondign and decoding data 
#hashlib provides secure hash functions used for password hashing and data integrity verification
#getpass interacting safely sensitive info like passwords without displaying the input on screen.
#os for interacting with the operating system Ex. file directory manipulation
#pyperclip clipboard operations like copy paste
#sys provides access to system specific functions 
import json, hashlib, getpass, os, pyperclip, sys 
from cryptography.fernet import Fernet

#generating Fernet key
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)



