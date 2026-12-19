% Practical 11: Australia map-coloring CSP, backtracking with neighbor constraints.
colors([red,green,blue]).
adjacent(wa,nt). adjacent(wa,sa). adjacent(nt,sa). adjacent(nt,q).
adjacent(sa,q). adjacent(sa,nsw). adjacent(sa,v). adjacent(q,nsw). adjacent(nsw,v).
neighbors(A,B) :- adjacent(A,B); adjacent(B,A).
coloring(Assignment) :- Regions=[wa,nt,sa,q,nsw,v,ta], colors(Cs), assign(Regions,Cs,[],Assignment).
assign([],_,A,A).
assign([R|Rs],Cs,A,Out) :- member(C,Cs), \+ (neighbors(R,Other), memberchk(Other-C,A)),
    assign(Rs,Cs,[R-C|A],Out).
main :- coloring(A), reverse(A,Ordered), format('Color assignment: ~w~n',[Ordered]).
