with open("sample.txt","wt") as f:#crating a file using w mode

        f.write("hello tutudude\n")
        f.write("i am currently doing 4th assignment\n")
        f.write("i know that i am gonna mistake \n")
        f.write("so please guide me\n")
        f.write("thank you")
"""
enumerate () is used when we want both index as well value
"""
#syntax-> for i,iterable_varible in enumerate(iterable_varible,start=1):
#                print(i,iterable_value)
try:
          with open("sample.txt","r") as f:
               print("Reading file content:")
               print("**********")
               for i,f in enumerate(f,start=1):
                    print(f"line no{i}:{f}")


except FileNotFoundError:
    print("File not found.Create a file using X or W mode and then try again")

finally:
    print("Done")

print("///////////////////////////")
print("second part of File handling")
#taking user input
with open("output.txt","w") as f:
    user_input = input("Enter text to add into the file:")
    f.write(user_input +"\n")
    print("data sucessfully added")
#using append mode
with open("output.txt","a") as f:
    user_input = input("Enter text to append:")
    f.write(user_input)
    print("data successfully appended")
#reading file content
with open("output.txt","r") as f:
    contents = f.read()
    print("final content of a output.txt")
    print(contents)