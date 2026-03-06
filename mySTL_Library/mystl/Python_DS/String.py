print("I am starting a String Function and Methods")
name = 'Hello Abdullah'
print(name)
name = "Abdullah"
print(name)
name = '''Abdullah Dangerous Coder'''
print(name)

# String Indexing 
name = "Abdullah"

print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[5])
print(name[6])
print(name[7])

print(name[-1])
print(name[-2])
print(name[-3])
print(name[-4])
print(name[-5])
print(name[-6])
print(name[-7])
print(name[-8])

print("To convert a negative string indexing to positive")
print(name[-1+8])
print(name[-2+8])
print(name[-3+8])
print(name[-4+8])
print(name[-5+8])
print(name[-6+8])
print(name[-7+8])
print(name[-8+8])

mess = "Abdullah0912"

print(mess[0:2])
print(mess[0:3])
print(mess[0:4])
print(mess[0:5])
print(mess[0:6])
print(mess[0:7])
print(mess[0:8])
print(mess[0:9])
print(mess[0:10])
print(mess[0:11])
print(mess[0:12])

print(mess[0:-1]) # -1+11 11 is the total length
print(mess[0:-2])
print(mess[0:-3])
print(mess[0:-4])
print(mess[0:-5])
print(mess[0:-6])
print(mess[0:-7])
print(mess[0:-8])
print(mess[0:-9])
print(mess[0:-10])
print(mess[0:-11])
print(mess[0:-12])

# Replacing Between Numbers
print(mess[0:12:1])
print(mess[0:12:2])
print(mess[0:12:3])
print(mess[0:12:4])
print(mess[0:12:5])

print(mess[:12]) # Replace the First Number with Zero
print(mess[0:]) # Replace the Last Number with the total length of the String

print("Hello I am using the String Methods")
text = "Abdullah"
print(len(text))
print(text.upper() , text)
print(text.lower() , text)
print(text.title() , text)
print(text.capitalize() , text)

txt = "\nHarry\n"
print(txt.strip())
print(txt.lstrip())
print(txt.rstrip())

message = "Abdullah You are Awsome and a very Dangerous Coder"
print(message.find("You"))
print(message.replace("You" , "Hey"))
print(message.split(","))
print(",".join(['Abdullah You are Awsome and a Dangerous Coder']))

tct = "Abdullah0912"
print(tct.isalpha())
print(tct.isalnum())
print(tct.isdecimal())
print(tct.isdigit())
print(tct.isspace())

print("Hello I am using the String Formating")
template = "Hello {} I am very happy today. You are a very great guy and you are very Awsome. Take this ${} bag today"
s = "Abdullah"
s1 = 1000
z1 = "Ali Hassan"
z2 = 100

a = template.format(s , s1)
print(a)
b = template.format(z1 , z2)
print(b)

# f String 
print(f"Hi {s} Good to see you. Take this ${s1} bag today")