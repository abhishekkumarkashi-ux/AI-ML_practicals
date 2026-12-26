% Practical 3: List operations
list_append([], L, L).
list_append([H|T], L, [H|R]) :- list_append(T, L, R).

list_reverse([], []).
list_reverse([H|T], R) :-
    list_reverse(T, RT),
    list_append(RT, [H], R).

list_member(H, [H|_]).
list_member(X, [_|T]) :- list_member(X, T).

list_length([], 0).
list_length([_|T], N) :-
    list_length(T, N1),
    N is N1 + 1.
