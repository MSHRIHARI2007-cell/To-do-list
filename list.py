#import the excel sheet
from openpyxl import Workbook

#Create an empty list
list = []

#create the function
def to_do_list():
    while True:
        print("\n-------TO DO LIST-------")
        print("\n 1.Add the Task")
        print("\n 2.View the Task")
        print("\n 3.Delete the Task")
        print("\n 4.Exit")
        
        choice = int(input("Enter the choice: "))
        
        if choice == 1:
            add = input("Enter the Task: ")
            print("\n-----Add a Task-----")
            for i in range(choice):
                list.append(add)
            print("Task added Successfully !")

        elif choice == 2:
            print("\n-----View Task------")
            for number,plays in enumerate(list,start = 1):
                print(f"{number} {plays}")

        elif choice == 3:
            print("\n-----Delete Task------")
            value = int(input("Enter the number to delete the task: "))
            for k in range(len(list)):
                if k == value - 1:
                    del list[k]
                    print("Successfully Deleted !")
                    break
        elif choice == 4:
            print("You exited !")
            break
        else:
            print("Invalid choice !")
to_do_list()