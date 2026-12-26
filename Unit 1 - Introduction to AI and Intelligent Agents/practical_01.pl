% Practical 1: Student-Course Knowledge Base
student(rahul).
student(priya).
student(amit).

course(ai).
course(ml).
course(databases).

enrolled(rahul, ai).
enrolled(rahul, ml).
enrolled(priya, databases).
enrolled(amit, ai).

studies(Student, Course) :- enrolled(Student, Course).

% Example goals:
% ?- studies(rahul, Course).
