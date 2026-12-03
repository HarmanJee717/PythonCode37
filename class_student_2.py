# Class Student - 2 (starter, activity 2, DSCM2L3). Python 3 standard library only.
# Run: python class_student_2.py  (or paste into one Google Colab cell and press Run)
# Lines marked (given) are done for you. Your job is TODO 1 to TODO 3. Do them in order
# and run the file after each one. It already runs now; each TODO changes what it prints.
# Errors appear at the bottom of the terminal (or under the Colab cell); read the last line first.


class student:
    school = "Sunrise School"                                  # (given) A: class variable

    def introduction(self):
        """A method: a function inside the class. self is the object it is called on."""
        # TODO 1: return the text "Hi, I am a student at " followed by
        return "Hi, I am a student at" + self.school
        #   the school, read through self.
        #   Check: "Hi, I am a student at Sunrise School".
        return "(introduction not written yet)"  # (given) placeholder: replace this line

    def details(self):
        # TODO 2: return an f-string
        #   "My name is <name> and I study in grade <grade>." using self.name and self.grade.
        #   Check: "My name is Anna and I study in grade 10."
        return "My name is {self.name} and I study in grade {self.grade}"  # (given) placeholder: replace this line


anna = student()                                               # (given) B: one object
anna.name = input("Student name? ")                                             # (given) C: data stored on
anna.grade = int(input("Grade? "))                                                # (given)    this object only
print(anna.introduction())
print(anna.details())
print(student.details(anna))   # (given) D: the same call written out; self is anna

# TODO 3: create ryan, set his name to "Ryan" and his
ryan = student()
ryan.name = "ryan"
ryan.grade = 9
#   grade to 9, then print ryan.details().
#   Check: "My name is Ryan and I study in grade 9." (same method, different self).
  # (given) placeholder: replace this line
