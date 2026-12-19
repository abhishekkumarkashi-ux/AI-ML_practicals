% Practical 2: arithmetic, recursive factorial, and Fibonacci sequence.
factorial(0, 1) :- !.
factorial(N, F) :- N > 0, N1 is N - 1, factorial(N1, F1), F is N * F1.

fibonacci(0, 0) :- !.
fibonacci(1, 1) :- !.
fibonacci(N, F) :- N > 1, A is N - 1, B is N - 2,
    fibonacci(A, FA), fibonacci(B, FB), F is FA + FB.

arithmetic(A, B, Sum, Difference, Product, Quotient) :-
    Sum is A+B, Difference is A-B, Product is A*B,
    (B =\= 0 -> Quotient is A/B ; Quotient = undefined).

fib_list(N, List) :- findall(F, (between(0, N, I), fibonacci(I, F)), List).
main :- arithmetic(12, 3, S, D, P, Q), format('12 and 3: +~w -~w *~w /~w~n', [S,D,P,Q]),
    factorial(5, F), format('5! = ~w~n', [F]), fib_list(8, Fs), format('Fibonacci: ~w~n', [Fs]).
