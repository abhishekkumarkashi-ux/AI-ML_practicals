% Practical 9: Hill Climbing
% Objective: maximize f(x) = -(x - 3)^2 + 10
value(X, Value) :- Value is -(X - 3) * (X - 3) + 10.

hill_climb(Current, Step, Result) :-
    value(Current, CurrentValue),
    Left is Current - Step,
    Right is Current + Step,
    value(Left, LeftValue),
    value(Right, RightValue),
    (LeftValue > CurrentValue -> hill_climb(Left, Step, Result);
     RightValue > CurrentValue -> hill_climb(Right, Step, Result);
     Result = Current).
