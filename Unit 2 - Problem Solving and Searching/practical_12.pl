% Practical 12: N-Queens CSP
n_queens(N, Solution) :-
    length(Solution, N),
    place_queens(Solution, 1).

place_queens([], _).
place_queens([Row|Rest], Column) :-
    place_queen(Row, Column, Rest),
    NextColumn is Column + 1,
    place_queens(Rest, NextColumn).

place_queen(Row, Column, Rest) :-
    between(1, 100, Row),
    no_attack(Row, Column, Rest).

no_attack(_, _, []).
no_attack(Row, Column, [Other|Rest]) :-
    Other =\= Row,
    NextColumn is Column + 1,
    abs(Other - Row) =\= Column,
    no_attack(Row, NextColumn, Rest).
