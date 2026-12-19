% Practical 4: timetable knowledge base and queries.
slot(monday, 9, 10, ai, dr_sen).
slot(monday, 10, 11, logic, prof_rao).
slot(tuesday, 9, 10, python, dr_sen).
slot(tuesday, 11, 12, networks, prof_khan).
room(monday, 9, lab_1).
room(monday, 10, room_204).
room(tuesday, 9, lab_2).
room(tuesday, 11, room_101).
faculty_teaches(F, S) :- slot(_, _, _, S, F).
classroom(D, H, R) :- slot(D, H, _, _, _), room(D, H, R).
main :- forall(slot(D,H,_,S,F), format('~w ~w:00 ~w taught by ~w~n',[D,H,S,F])),
    forall(classroom(D,H,R), format('Room: ~w ~w:00 -> ~w~n',[D,H,R])).
