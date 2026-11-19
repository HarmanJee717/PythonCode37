classmates= ["Bob","Rohn","John","Max","Theo"]
print (len(classmates))
print (classmates)
print (classmates[4])
classmates.append("Connor")
print ("I added a new person",classmates)
classmates.sort()
print("This is my sorted list",classmates)
classmates.remove ("Rohn")
print ("after removing Rohn, heres my list",classmates)
print (classmates[2:4])
teacher = { "name": "Rickey",
           "experience": "11 years",
           "subject": "Physcology"}
print (teacher)
print("the name of teacher:",teacher.get ("name"))
print("the subject teacher teaches:",teacher.get ("subject"))
print("the experience of teacher:",teacher.get ("experience"))
teacher["experience"]= "reading" \
in (teacher)