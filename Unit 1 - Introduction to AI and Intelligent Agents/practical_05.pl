% Practical 5: Student performance rules
marks(rahul, 88).
marks(priya, 72).
marks(amit, 35).

topper(Student) :- marks(Student, Marks), Marks >= 80.
average(Student) :- marks(Student, Marks), Marks >= 40, Marks < 80.
fail(Student) :- marks(Student, Marks), Marks < 40.
