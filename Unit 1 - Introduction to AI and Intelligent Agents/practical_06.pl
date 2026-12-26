% Practical 6: Breadth-First Search for shortest path
edge(a, b).
edge(a, c).
edge(b, d).
edge(c, d).
edge(c, e).
edge(d, f).
edge(e, f).

neighbor(X, Y) :- edge(X, Y).
neighbor(X, Y) :- edge(Y, X).

bfs(Start, Goal, Path) :-
    bfs_queue([[Start]], Goal, Path).

bfs_queue([[Goal|Rest]|_], Goal, Path) :-
    reverse([Goal|Rest], Path).
bfs_queue([[Node|Rest]|Queues], Goal, Path) :-
    findall([Next,Node|Rest],
            (neighbor(Node, Next), \+ member(Next, [Node|Rest]),
             Next \= Goal),
            NewQueues),
    append(Queues, NewQueues, UpdatedQueues),
    bfs_queue(UpdatedQueues, Goal, Path).
bfs_queue([[_Node|_Rest]|Queues], Goal, Path) :-
    bfs_queue(Queues, Goal, Path).
