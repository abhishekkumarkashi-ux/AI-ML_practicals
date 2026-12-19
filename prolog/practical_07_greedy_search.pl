% Practical 7: Greedy Best-First Search (priority is h(node), not path cost).
:- use_module(library(pairs)).
edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(d,g). edge(e,g). edge(f,g).
h(a,7). h(b,6). h(c,3). h(d,4). h(e,2). h(f,2). h(g,0).
greedy(Start, Goal, Path) :- greedy_open([[Start]], Goal, Rev), reverse(Rev, Path).
greedy_open([[Goal|Rest]|_], Goal, [Goal|Rest]).
greedy_open([[N|Rest]|Q], Goal, Path) :-
    findall(H-[X,N|Rest], (edge(N,X), \+ member(X,[N|Rest]), h(X,H)), Added),
    findall(H-P, (member(P,Q), P=[Node|_], h(Node,H)), Existing),
    append(Existing,Added,All), keysort(All,Sorted), pairs_values(Sorted,Q1),
    greedy_open(Q1, Goal, Path).
main :- greedy(a,g,P), format('Greedy path: ~w~n',[P]).
