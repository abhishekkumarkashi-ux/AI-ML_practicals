% Practical 11: Map Coloring CSP
adjacent(a, b).
adjacent(a, c).
adjacent(b, c).
adjacent(b, d).
adjacent(c, d).

color(red).
color(green).
color(blue).

compatible(X, CX, Y, CY) :-
    (adjacent(X, Y); adjacent(Y, X)) -> CX \= CY; true.

map_coloring(Vars) :-
    map_coloring([a,b,c,d], [], Vars).

map_coloring([], Assignment, Assignment).
map_coloring([Region|Rest], Assignment, Result) :-
    color(Color),
    \+ conflict(Region, Color, Assignment),
    map_coloring(Rest, [Region-Color|Assignment], Result).

conflict(Region, Color, Assignment) :-
    member(Other-OtherColor, Assignment),
    compatible(Region, Color, Other, OtherColor),
    Color == OtherColor.
