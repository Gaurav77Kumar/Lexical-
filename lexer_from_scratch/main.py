from nfa import *


a = create_symbol_nfa("a")

b = create_symbol_nfa("b")


ab = union(a,b)


print("Start:",ab.start)

print("Accept:",ab.accept)



def print_state(state):

    for symbol,next_state in state.transitions:
        print(
            state,
            "--",
            symbol,
            "-->",
            next_state
        )


print_state(ab.start)
print_state(a.accept)
print_state(b.accept)