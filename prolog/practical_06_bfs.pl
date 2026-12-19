% Practical 6: BFS returns a shortest path in an unweighted graph.
edge(a,b). edge(a,c). edge(b,d). edge(c,d). edge(c,e). edge(d,f). edge(e,f).
neighbors(Node, Ns) :- findall(N, edge(Node,N), Out), findall(P, edge(P,Node), In), append(Out,In,Ns).
bfs(Start, Goal, Path) :- bfs_queue([[Start]], Goal, Rev), reverse(Rev, Path).
bfs_queue([[Goal|Rest]|_], Goal, [Goal|Rest]).
bfs_queue([[Node|Rest]|Queue], Goal, Path) :-
    neighbors(Node, Ns), findall([N,Node|Rest], (member(N,Ns), \+ member(N,[Node|Rest])), New),
    append(Queue, New, Q2), bfs_queue(Q2, Goal, Path).
main :- (bfs(a,f,P) -> format('Shortest path a -> f: ~w~n',[P]) ; writeln('No path')).
