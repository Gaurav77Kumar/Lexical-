from lexer_from_scratch.nfa import EPSILON
from lexer_from_scratch.nfa_simulation import epsilon_closure, move


class DFAState:

    id_counter = 0

    def __init__(self, nfa_states):
        self.id = DFAState.id_counter
        DFAState.id_counter += 1

        # the SET of NFA states this DFA state stands for
        self.nfa_states = frozenset(nfa_states)
        self.transitions = {}
        self.is_accept = False
        self.token_type = None

    def add_transition(self, symbol, state):
        self.transitions[symbol] = state

    def __repr__(self):
        return f"DFAState({self.id})"

class DFA:

    def __init__(self, start):
        self.start = start


def collect_states(dfa):
    """
    Collect every DFA state reachable from the start
    """

    visited = set()
    stack = [dfa.start]

    while stack:
        state = stack.pop()

        if state in visited:
            continue
        visited.add(state)

        stack.extend(state.transitions.values())

    return visited


def collect_alphabet(nfa):
    """
    Collect every non ε symbol used by the NFA

    Examples:
       (a|b)*abb  ->  {"a", "b"}
    """

    alphabet = set()
    visited = set()
    stack = [nfa.start]

    while stack:
        state = stack.pop()

        if state in visited:
            continue
        visited.add(state)

        for symbol, next_state in state.transitions:
            if symbol != EPSILON:
                alphabet.add(symbol)

            stack.append(next_state)

    return alphabet


def nfa_to_dfa(nfa):
    """
    Convert an NFA into a DFA with the subset construction

    Each DFA state represents a SET of NFA states the machine
    could be in at the same moment

    Examples:
       (a|b)*abb  ->  one DFA state per reachable NFA subset
    """

    # the DFA starts in the ε closure of the NFA start
    start = DFAState(epsilon_closure({nfa.start}))
    start.is_accept = nfa.accept in start.nfa_states

    subsets = {start.nfa_states: start}
    pending = [start]
    alphabet = collect_alphabet(nfa)

    while pending:
        current = pending.pop()

        for symbol in alphabet:
            moved = move(current.nfa_states, symbol)

            if not moved:
                continue

            target_set = frozenset(epsilon_closure(moved))

            # an unseen subset becomes a new DFA state
            if target_set not in subsets:
                target = DFAState(target_set)
                target.is_accept = nfa.accept in target_set

                subsets[target_set] = target
                pending.append(target)

            else:
                target = subsets[target_set]

            current.add_transition(symbol, target)

    return DFA(start)
