% Practical 4: College timetable knowledge base
timetable(monday, 9, cs101, dr_sharma, room_a).
timetable(monday, 11, dbms, dr_verma, room_b).
timetable(tuesday, 10, ai, dr_khan, room_c).
timetable(wednesday, 9, cs101, dr_sharma, room_a).

faculty_subject(Faculty, Subject) :- timetable(_, _, Subject, Faculty, _).
room_for(Subject, Room) :- timetable(_, _, Subject, _, Room).
faculty_at(Faculty, Day, Time) :- timetable(Day, Time, _, Faculty, _).
