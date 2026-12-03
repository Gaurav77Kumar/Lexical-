EPSILON = "ε"

class State:
    id_counter = 0

    def __init__(self):
        self.id = State.id_counter
        State.id_counter += 1

        self.transitions = []


    def add_transition(self, symbol, state):
        self.transitions.append((symbol, state))

    def __repr__(self):
        return f"State({self.id})"

class NFA:

    def __init__(self, start, accept):
        self.start = start
        self.accept = accept

def create_symbol_nfa(symbol):
        
        start = State()
        accept = State()

        start.add_transition(symbol, accept)
        return NFA(start, accept)

def concatenate(nfa1, nfa2):
     nfa1.accept.add_transition(EPSILON, nfa2.start)

     return NFA(nfa1.start, nfa2.accept)

def union(nfa1, nfa2):

    start = State()
    accept = State()


    # start can go to either NFA
    start.add_transition(
        EPSILON,
        nfa1.start
    )


    start.add_transition(
        EPSILON,
        nfa2.start
    )


    # both NFAs finish here
    nfa1.accept.add_transition(
        EPSILON,
        accept
    )


    nfa2.accept.add_transition(
        EPSILON,
        accept
    )


    return NFA(start, accept)

def kleene_star(nfa):

    start = State()
    accept = State()


    # zero occurrence
    start.add_transition(
        EPSILON,
        accept
    )


    # enter original NFA
    start.add_transition(
        EPSILON,
        nfa.start
    )


    # repeat
    nfa.accept.add_transition(
        EPSILON,
        nfa.start
    )


    # finish
    nfa.accept.add_transition(
        EPSILON,
        accept
    )


    return NFA(start, accept)


    

    