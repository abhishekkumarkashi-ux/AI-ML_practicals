% Practical 10: Simulated Annealing
objective(X, Value) :- Value is -((X - 3)*(X - 3)) + 10.

neighbor_value(X, Neighbor) :- random(Between), Neighbor is X + (Between - 0.5).

accept(CurrentValue, CandidateValue, Temperature, Accept) :-
    Difference is CandidateValue - CurrentValue,
    (Difference >= 0 -> Accept = true;
     Temperature > 0,
     random(R),
     Exp is exp(Difference / Temperature),
     R < Exp -> Accept = true; Accept = false).

simulated_annealing(X, Temperature, Cooling, Result) :-
    objective(X, CurrentValue),
    (Temperature > 0.001 ->
        neighbor_value(X, Candidate),
        objective(Candidate, CandidateValue),
        accept(CurrentValue, CandidateValue, Temperature, Accept),
        (Accept = true -> Next = Candidate; Next = X),
        NextTemperature is Temperature * Cooling,
        simulated_annealing(Next, NextTemperature, Cooling, Result);
     Result = X).
