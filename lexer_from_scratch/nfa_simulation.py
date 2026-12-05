from lexer_from_scratch.nfa import EPSILON


def epsilon_closure(states):
    """
    Collect every state reachable from the given states through ε transitions only

    Examples:
       {start}  ->  {start, accept, ...}
    """

    closure = set(states)
    stack = list(states)

    while stack:
        state = stack.pop()

        for symbol, next_state in state.transitions:
            if symbol == EPSILON and next_state not in closure:
                closure.add(next_state)
                stack.append(next_state)

    return closure


def move(states, symbol):
    """
    Collect the states reached by reading one symbol from the given states

    Examples:
       ({start}, "a")  ->  {accept}
    """

    result = set()

    for state in states:
        for transition_symbol, next_state in state.transitions:
            if transition_symbol == symbol:
                result.add(next_state)

    return result


def simulate(nfa, text):
    """
    Check whether the NFA accepts the whole text

    Examples:
       (a|b)*abb  on  "aabb"  ->  True
       (a|b)*abb  on  "ab"    ->  False
    """

    current = epsilon_closure({nfa.start})

    for char in text:
        current = epsilon_closure(move(current, char))

        if not current:
            return False

    return nfa.accept in current
