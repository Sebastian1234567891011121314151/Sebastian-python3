import os



filepath=os.getcwd()
fullpath=os.path.join(filepath,"task.txt")
print(fullpath)


def check_exists():
    if os.path.exists(fullpath):
        print(f"{fullpath} exists")
        print("Your file Exists")
        overwrite=input("Would u like to overwrite the file y/n").lower()
        if overwrite=="y":
            with open("task.txt","w") as file:
                file.write("My Task List\n")
                file.write("------------\n")
            print("File overwritten")
        elif overwrite=="n":
            print("File will not get overwritten")
    else:
        print(f"{fullpath} does not exists")
        with open("task.txt","w") as file:
            file.write("My Task List\n")
            file.write("------------\n")
        print("New task file created")

def initial_task():
    global amt_task
    amt_task=int(input("How many tasks would u like to add now"))
    for i in range(amt_task):
        new_task=input("What task would you like to add")
        with open("task.txt","a") as file:
            file.write(f"\n{new_task}")
        print(f"{new_task} has been added to your task list")
    return amt_task

def read():
    with open("task.txt","r") as file:
        lines=file.readlines()
        for i in range(len(lines)):
            if i < 3:
                print(f"{lines[i].strip()}")
            else:
                print(f"{i-2}. {lines[i].strip()}")

def add():
    global amt_task
    add_task=input("What other task would u like to add")
    amt_task+=1
    with open("task.txt","a") as file:
        file.write(f"\n{amt_task}. {add_task}")

def remove():
    remove_task=int(input("Which number task would u like to remove"))
    with open("task.txt","r") as file:
        content = file.readlines()

    with open("task.txt","w") as file:
        for i in range(len(content)):
            if i != remove_task + 2:
                file.write(content[i])


def mark():
    mark_task=int(input("Which number task would u like to mark as done"))
    with open("task.txt","r") as file:
        content2 = file.readlines()
    content3=content2[mark_task+2]
    content3=content3.strip()
    content3+="(Done)\n"
    content2[mark_task+2]=content3
    with open("task.txt","w")as file:
        file.writelines(content2)
                  


def menu():
    while True:
        print("1.Check if file exists")
        print("2.Read task list")
        print("3.Add an extra task")
        print("4.Remove an extra task")	
        print("5.Mark task as done")
        print("6.Exit")
        decision=input("Input:")
        if decision=="1":
            check_exists()
            initial_task()
        elif decision=="2":
            read()
        elif decision=="3":
            add()
        elif decision=="4":
            remove()
        elif decision=="5":
	        mark()
        elif decision=="6":
            print("bye")
            break
        else:
            print("Choose 1,2,3,4,5 or 6")

menu()