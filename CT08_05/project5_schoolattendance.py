# Imports, List, Dictionary-----------------------------------------------------------------------------
classmates={
    "John":[],
    "Johnny":[],
    "Johnathan":[],
    "Johnny2":[],
    "Johnson":[],
    "Johnathan2":[],
    "Johnny3":[],
    "Johnny4":[],
    "Stone":[],
    "Kingston":[],
    "Yohan":[]
    }

present=0
percentage=0

def take_attendance(classmates):
    while True:
        for name , attendance_list in classmates.items():
while True:
here=input(f"Is {name} here? ").lower().strip()
if here == "y":
classmates[name].append(True)
break
elif here == "n":
classmates[name].append(False)
break
else:
print("yes or no")
continue
break
return classmates

def attendance_per(classmates,name):
global present
present = 0

if name in classmates and len(classmates[name]) > 0:
for i in classmates[name]:
if i == True:
present += 1

percentage = (present / len(classmates[name])) * 100
return percentage
else:
return 0



def low_per_check(classmates,minpercent):
warning=[]
for name ,attedance_list in classmates.items():
percentage=attendance_per(classmates,name)
if percentage <= minpercent:
print(f"Warning! {name}'s attendance percentage is : {percentage:.2f}%")
warning.append(name)
return warning

def menu():
while True:
fivethings=input("Would u like to Take attendance, Calculate students attendance percentage, Notify low attendance, View attendance or Exit program (1,2,3,4,5)")
if fivethings=="1":
take_attendance(classmates)
elif fivethings=="2":
student=input("Which student")
print(attendance_per(classmates,student))
elif fivethings=="3":
min_per=int(input("What percentage would u like to check for students under it? "))
low_per_check(classmates,min_per)
elif fivethings=="4":
view_attendance()
elif fivethings=="5":
print("BYE BYE")
break
else:
print("1 2 3 4 or 5")

def view_attendance():
for name,attendance in classmates.items():
print(f"{name}: {attendance}")

}
# Main Code---------------------------------------------------------------------------------------------
# classmates=take_attendance(classmates)
# check_per=input("Which student would u like to check").lower().strip()
# percentage=attendance_per(classmates,check_per)
# if percentage != 101:
#     print(f"{percentage}%")
# else:
#     print(f"{check_per} is not in this class >:()")


# Build an interactive menu to access the
# attendance system's features.​
# Display a menu with the following options:​
# 1: Take Attendance​
# 2: Calculate Attendance Percentage for a Student​
# 3: Notify Low Attendance​
# 4: Exit Program​

# Based on the user’s choice:​
# Call the respective function with the necessary inputs.​
# Display the results of the chosen action.​


# Challenge:​
# Add a view_attendance() function. ​
# Params:​
# attendance_dict (dictionary): Attendance database with student names as keys and attendance records as values.​
# Return: none
menu()