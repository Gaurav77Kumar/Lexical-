from lexer_from_scratch.dfa import DFA, DFAState, collect_states


def find_partition(partitions, state):

    # a missing transition acts like a shared "dead" state
    if state is None:
        return None

    for index, partition in enumerate(partitions):
        if state in partition:
            return index

    return None


def minimize(dfa):
    """
    Merge equivalent states into a smaller DFA

    Two states are equivalent when every string read from them
    ends in the same acceptance outcome

    Examples:
       5 states  ->  3 states
    """

    states = collect_states(dfa)
    alphabet = set()

    for state in states:
        alphabet |= set(state.transitions)

    # first split: accepting states grouped by token type, the rest as one group
    non_accepting = set()
    accept_groups = {}

    for state in states:
        if state.is_accept:
            accept_groups.setdefault(state.token_type, set()).add(state)
        else:
            non_accepting.add(state)

    partitions = []

    if non_accepting:
        partitions.append(non_accepting)

    partitions.extend(accept_groups.values())

    # keep splitting groups until states in a group agree on every transition
    while True:
        new_partitions = []

        for partition in partitions:
            signatures = {}

            for state in partition:
                # states that move into the same groups stay together
                signature = tuple(
                    find_partition(partitions, state.transitions.get(symbol))
                    for symbol in sorted(alphabet)
                )

                signatures.setdefault(signature, set()).add(state)

            new_partitions.extend(signatures.values())

        if len(new_partitions) == len(partitions):
            break

        partitions = new_partitions


    # one fresh state per group, transitions copied between groups
    old_to_new = {}

    for partition in partitions:
        nfa_subset = set()

        for old in partition:
            nfa_subset |= old.nfa_states

        new_state = DFAState(nfa_subset)

        representative = next(iter(partition))
        new_state.is_accept = representative.is_accept
        new_state.token_type = representative.token_type

        for old in partition:
            old_to_new[old] = new_state

    for old_state in old_to_new:
        new_state = old_to_new[old_state]

        for symbol, target in old_state.transitions.items():
            new_state.add_transition(symbol, old_to_new[target])

    return DFA(old_to_new[dfa.start])
