% Practical 12: N-Queens CSP. List index is row, value is column.
queens(N, Positions) :- length(Positions,N), place(Positions,1,N).
place([],_,_).
place([C|Cs],Row,N) :- between(1,N,C), \+ attacks(C,Row,Cs,1),
    Next is Row+1, place(Cs,Next,N).
attacks(_,_,[],_).
attacks(C,R,[C2|Cs],D) :- C =\= C2, abs(C-C2) =\= D,
    D1 is D+1, attacks(C,R,Cs,D1).
main :- queens(8,Q), format('One 8-Queens solution (columns by row): ~w~n',[Q]).
