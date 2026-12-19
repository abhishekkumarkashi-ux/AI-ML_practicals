% Practical 5: rule-based classification. Scores are percentages.
score(asha, 91).
score(rahul, 72).
score(mohan, 38).
performance(Name, topper) :- score(Name, S), S >= 85.
performance(Name, average) :- score(Name, S), S >= 50, S < 85.
performance(Name, fail) :- score(Name, S), S < 50.
main :- forall(performance(N, Category), format('~w: ~w~n',[N,Category])).
