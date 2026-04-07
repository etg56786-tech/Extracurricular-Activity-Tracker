#Extracurricular Activity List
import datetime
import json

extracurriculars = {
    "volunteer": [],
    "creative": [],
    "leadership": [],
    "stem": []
}
def saveProgram():
    try:
        toSave = {}

        for category in extracurriculars:
            toSave[category] = []

            for act in extracurriculars[category]:
                toSave[category].append(act.toDict())


        with open("extracurriculars.json", "w") as outfile:
            json.dump(toSave, outfile, default=str)
    except FileNotFoundError:
        print("File not found.")

def loadProgram():
    global extracurriculars
    try:
        with open("extracurriculars.json", "r") as outfile:
            extracurriculars = json.load(outfile)
            for category in extracurriculars:
                extracurriculars[category] = [
                    Activity(
                        act["name"],
                        act["category"],
                        act["role"],
                        datetime.datetime.strptime(act["startTime"], "%Y-%m-%d %H:%M:%S")
                    )
                    for act in extracurriculars[category]
                ]
            return extracurriculars
    except FileNotFoundError:
        print("File not found.")
        extracurriculars = {
            "volunteer": [],
            "creative": [],
            "leadership": [],
            "stem": []
        }
class Activity:
    def __init__(self, name, category, role, startTime):
        self.name = name
        self.category = category
        self.role = role
        self.startTime = startTime

    def getTime(self):
        now = datetime.datetime.now()
        start = now - self.startTime

        days = start.days
        years = days// 365
        months = (days % 365) // 30

        if years > 0:
            return f"{years}y {months}m"
        elif months > 0:
            return f"{months}m"
        else:
            return f"{days}d"

    def toDict(self):
        return {
            "name": self.name,
            "category": self.category,
            "role": self.role,
            "startTime": self.startTime.strftime("%Y-%m-%d %H:%M:%S")
        }
    def fullActivity(self):
        return [self.name, self.category, self.role, self.getTime()]
def addExtracurricular():
    name = input("Please enter the name: ")
    category = input("Please enter the category of the EC: ").lower().strip()
    role = input("Please enter the name of your role: ")
    startTime = input("Enter start time: ")
    try:
        startTime = datetime.datetime.strptime(startTime, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD format.")
    activity = Activity(name, category, role, startTime)
    adding = True
    while adding:
        if category not in extracurriculars:
            print("Invalid category.")
            category = input("Please enter the category of the EC: ").lower().strip()
        else:
            extracurriculars[category].append(activity)
            adding = False
    return activity

def checkCategoriesifequalZero():
    pass #implement the thingies from remove category

def viewCategory():
    category = input("Please enter the category of the EC: ")

    if category not in extracurriculars:
        print("Invalid category.")
        return

    print(f"{category}:\n")
    activity = extracurriculars[category]
    if not activity:
        print("There are no activities.")
        return

    for _, actions in enumerate(activity, 1):
        print(f"{_}: {actions.name} {actions.role} - {actions.getTime()}")


def viewExtracurriculars():
    for category in extracurriculars:
        cat = category.lower().strip()

        print(f"{cat[0:1].upper() + cat[1:]}:")
        activity = extracurriculars[category]
        if not activity:
            print("There are no activities.\n")

        for _, actions in enumerate(activity, 1):
            print(f"{_}: {actions.name} {actions.role} - {actions.getTime()}")

def removeExtracurricular():
    viewExtracurriculars()
    check = 0
    for category in extracurriculars:
        if len(extracurriculars[category]) == 0:
            check += 1
        else:
            continue

    if check == 4:
        print("There are no activities.")
    else:
        category = input("From which category do you want to remove the activity(s): ").lower().strip()
        while category not in extracurriculars:
            print("Invalid category.")
            category = input("Please enter the category of the EC: ").lower().strip()
        activity = extracurriculars[category]
        action = int(input("Please enter the number of the item you would like to remove.").lower().strip())
        try:
            extracurriculars[category].pop(action-1)
        except IndexError:
            print("Invalid number.")




def searchExtracurricular():
    viewExtracurriculars()
    check = 0
    for category in extracurriculars:
        if len(extracurriculars[category]) == 0:
            check += 1
        else:
            continue

    if check == 4:
        print("There are no activities.")
    else:
        found = False
        searchActivity = input("What activity would you like to search for? ")
        for category in extracurriculars:
            for activity in extracurriculars[category]:
                if searchActivity.lower() in activity.name.lower() or searchActivity.lower() in activity.role.lower():
                    print(f"{category.capitalize()}: {activity.name} ({activity.role}) - {activity.getTime()}")
                    found = True
            if not found:
                print("No activity of the sort found.")


def editExtracurricular():
    viewExtracurriculars()
    check = 0
    for category in extracurriculars:
        if len(extracurriculars[category]) == 0:
            check += 1
        else:
            continue

    if check == 4:
        print("There are no activities.")
    else:
        found = False
        searchActivity = input("What activity would you like to edit? ")
        for category in extracurriculars:
            for activity in extracurriculars[category]:
                if searchActivity.lower() in activity.name.lower() or searchActivity.lower() in activity.role.lower():
                    print(f"{category.capitalize()}: {activity.name} ({activity.role}) - {activity.getTime()}")
                    found = True
                    print("Name")
                    print("Role")
                    print("start time")
                    editActivity = input("What would you like to edit? ").lower().strip()
                    if editActivity == "name":
                        activity.name = input("Please enter the name of the activity: ")
                        print(f"{activity.name} has been changed!")
                    elif editActivity == "role":
                        activity.role = input("Please enter the role of the activity: ")
                        print(f"{activity.name} has been changed!")
                    elif editActivity == "starttime":
                        startTime = input("Please enter the start time of the activity: ")
                        try:
                            activity.startTime = datetime.datetime.strptime(startTime, "%Y-%m-%d")
                            print(f"{activity.name} has been changed!")
                        except ValueError:
                            print("Invalid start time.")
                    else:
                        print("Unable to perform the task.")
        if not found:
            print("No activity of the sort found.")

def sortExtracurriculars():
    for category in extracurriculars:
        extracurriculars[category].sort(key=lambda activity: activity.name.lower())
        for activity in extracurriculars[category]:
            print(f"{category.capitalize()}: {activity.name} ({activity.role}) - {activity.getTime()}")

def mainMenu():
    print("Date and Time accessed: \n" + str(datetime.datetime.now()))
    print()
    print("*EXTRACURRICULAR ACTIVITIES LIST*\n")
    print("Programmed by: Ethan Chen\n ")
    print("1.) View a specific category.")
    print("2.) Add an extracurricular.")
    print("3.) Remove an extracurricular.")
    print("4.) View all extracurriculars.")
    print("5.) Search for an extracurricular.")
    print("6.) Edit an Extracurricular.")
    print("7.) Sort extracurriculars.")
    print("8.) Exit the program.")

running = True
loadProgram()
while running:
    mainMenu()
    choice = input("What is your desired action? Please choose a number.\n")
    if choice == "1":
        viewCategory()
    elif choice == "2":
        addExtracurricular()
        saveProgram()
    elif choice == "3":
        removeExtracurricular()
    elif choice == "4":
        viewExtracurriculars()
    elif choice == "5":
        searchExtracurricular()
    elif choice == "6":
        editExtracurricular()
    elif choice == "7":
        sortExtracurriculars()
    elif choice == "8":
        saveProgram()
        running = False

print("Please come again!")