input("What programming language are you learning?\n")
print("Hello " + input("What is you name?\n"))

# Challenge (Adding !)

print("Hello" + " " + input("What is your name?\n") + "!")


# How is the code working?

# 1. Python sees print( ... ). Before it can call print, it must evaluate the stuff inside the parentheses.

# 2. Inside is "Hello " + input("What is your name?"). To do the +, Python must evaluate both sides.

# 3. Left side "Hello " is already known.

# 4. Right side calls input("What is your name?"):

# 5. input() prints the prompt (What is your name?) and waits for you to type.
# 6. When you press Enter, input() returns your text (e.g., "Pratyay").

# 7. Now Python concatenates: "Hello " + "Pratyay" → "Hello Pratyay".

# 8. Finally, it calls print(...) with that result, so you see Hello Pratyay.
