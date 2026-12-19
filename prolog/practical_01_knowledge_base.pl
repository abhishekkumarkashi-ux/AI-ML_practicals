% Practical 1: facts, predicates, rules and goals (SWI-Prolog).
student(abhishek).
student(riya).
course(ai).
course(machine_learning).
enrolled(abhishek, ai).
enrolled(riya, machine_learning).
likes(abhishek, prolog).

takes(Student, Course) :- enrolled(Student, Course).
classmate(X, Y) :- enrolled(X, C), enrolled(Y, C), X \= Y.

main :-
    forall(takes(S, C), format('~w takes ~w.~n', [S, C])),
    (likes(abhishek, prolog) -> writeln('Abhishek likes Prolog.') ; true).
