% Practical 7: Greedy Best-First Search
edge(a, b, 1).
edge(a, c, 4).
edge(b, d, 2).
edge(c, d, 1).
edge(d, f, 3).
edge(c, f, 5).

neighbor(X, Y) :- edge(X, Y, _).
neighbor(X, Y) :- edge(Y, X, _).

heuristic(a, 5).
heuristic(b, 4).
heuristic(c, 2).
heuristic(d, 1).
heuristic(f, 0).

greedy(Start, Goal, Path) :-
    greedy_search([[Start]], Goal, Path).

greedy_search([[Goal|Rest]|_], Goal, Path) :-
    reverse([Goal|Rest], Path).
greedy_search([Path|Queues], Goal, Result) :-
    Path = [Node|Rest],
    findall(NextPath,
            (neighbor(Node, Next), \+ member(Next, [Node|Rest]),
             NextPath = [Next|[Node|Rest]]),
            NextPaths),
    append(Queues, NextPaths, Updated),
    predsort(by_heuristic, Updated, Sorted),
    greedy_search(Sorted, Goal, Result).

by_heuristic(Order, [A|_], [B|_]) :-
    heuristic(A, HA),
    heuristic(B, HB),
    (HA < HB -> Order = '<'; HA > HB -> Order = '>'; Order = '=').
