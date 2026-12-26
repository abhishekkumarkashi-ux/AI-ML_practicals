% Practical 8: A* Search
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

a_star(Start, Goal, Cost, Path) :-
    heuristic(Start, H),
    astar_search([node(Start, [], 0, H)], Goal, Cost, Path).

astar_search([node(Goal, Rest, Cost, _)|_], Goal, Cost, Path) :-
    reverse([Goal|Rest], Path).
astar_search([node(Node, Rest, G, _)|Open], Goal, Cost, Path) :-
    findall(node(Next, [Node|Rest], NewG, F),
            (neighbor(Node, Next),
             \+ member(Next, [Node|Rest]),
             edge_cost(Node, Next, Step),
             NewG is G + Step,
             heuristic(Next, H),
             F is NewG + H),
            Children),
    append(Open, Children, Combined),
    predsort(by_f, Combined, Sorted),
    astar_search(Sorted, Goal, Cost, Path).

edge_cost(X, Y, C) :- edge(X, Y, C).
edge_cost(X, Y, C) :- edge(Y, X, C).

by_f(Order, node(_, _, _, F1), node(_, _, _, F2)) :-
    (F1 < F2 -> Order = '<'; F1 > F2 -> Order = '>'; Order = '=').
