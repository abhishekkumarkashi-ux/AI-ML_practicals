% Practical 3: append, reverse, member search and length.
append_list([], Ys, Ys).
append_list([X|Xs], Ys, [X|Zs]) :- append_list(Xs, Ys, Zs).
reverse_list(Xs, Ys) :- reverse_acc(Xs, [], Ys).
reverse_acc([], Acc, Acc).
reverse_acc([X|Xs], Acc, Ys) :- reverse_acc(Xs, [X|Acc], Ys).
member_search(X, [X|_]).
member_search(X, [_|Xs]) :- member_search(X, Xs).
list_length([], 0).
list_length([_|Xs], N) :- list_length(Xs, M), N is M+1.
main :- append_list([a,b], [c,d], Joined), reverse_list(Joined, Rev),
    list_length(Joined, N), format('append = ~w; reverse = ~w; length = ~w~n', [Joined,Rev,N]),
    (member_search(c, Joined) -> writeln('c is present') ; writeln('c is absent')).
