#TODO: Create a letter using starting_letter.txt 
# TODO: Create a letter using starting_letter.txt
# for each name in invited_names.txt


with open("././Input/Names/invited_names.txt", mode="r") as file:
    names = file.readlines()

with open("././Input/Letters/starting_letter.txt", mode="r") as data:
    line_list = data.read()
    for name in names:
        stripped_name = name.strip()
        final = line_list.replace("[name]", stripped_name)
        print(final)
        with open(f"././Output/ReadyToSend/{stripped_name}", mode="w") as mail:
            mail.write(final)


# invitees = ""
# invite = ""
# with open("././Input/Names/invited_names.txt", mode="r") as file:
#     content = file.read()
#     invitees += content
# new_list = invitees.split()
#
# with open("././Input/Letters/starting_letter.txt", mode="r") as data:
#     line_list = data.readlines()
#     for al in line_list:
#         invite += al
#
# for invit in new_list:
#     final = invite.replace("[name]",invit)
#     print(final)
#     with open(f"././Output/ReadyToSend/{invit}", mode="w") as mail:
#         mail.write(final)

#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp