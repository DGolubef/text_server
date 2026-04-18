from random import *
import string

CODE_LENGTH = 20

code = ""

for i in range(CODE_LENGTH):
    code += choice(string.digits + string.ascii_letters)
print(code)