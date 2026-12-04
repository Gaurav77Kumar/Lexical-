from lexer_from_scratch.ast_to_nfa import build_nfa
from lexer_from_scratch.dfa import collect_states, nfa_to_dfa
from lexer_from_scratch.lexer import Lexer
from lexer_from_scratch.minimize import minimize
from lexer_from_scratch.nfa_simulation import simulate
from regex_engine.parser import RegexParser
from regex_engine.regex_utils import preprocess


def count_nfa_states(nfa):

    visited = set()
    stack = [nfa.start]

    while stack:
        state = stack.pop()

        if state in visited:
            continue
        visited.add(state)

        for _, next_state in state.transitions:
            stack.append(next_state)

    return len(visited)


# Stage 2: insert explicit concatenation operators
tests = [
    "ab",
    "a|b",
    "(a|b)c",
    "ab*c",
    "a(b|c)",
    "(a|b)*c",
    "[a-c]x",
]

print("Stage 2: explicit concatenation")
for regex in tests:
    print(f"{regex:12} -> {preprocess(regex)}")


# Stages 5-9: regex -> AST -> NFA -> DFA -> minimal DFA
pattern = "(a|b)*abb"

ast = RegexParser(preprocess(pattern)).parse()
nfa = build_nfa(ast)
dfa = nfa_to_dfa(nfa)
minimal = minimize(dfa)

print()
print(f"Stage 5: AST of {pattern}  ->  {ast!r}")
print(f"Stage 6: NFA has {count_nfa_states(nfa)} states")

print("Stage 7: NFA simulation")
for text in ["aabb", "abababb", "abb", "a", ""]:
    print(f"   {pattern}  on  {text!r:10} -> {simulate(nfa, text)}")

print(f"Stage 8: DFA has {len(collect_states(dfa))} states")
print(f"Stage 9: minimized DFA has {len(collect_states(minimal))} states")


# Stages 10-11: longest match token engine and the complete lexer
source_code = """int x = 5;
while (x > 0) {
    x = x - 1;
}
"""

lexer = Lexer(source_code)

print()
print("Stage 10 + 11: tokenizing the source")
for token in lexer.get_tokens():
    print(f"   {token}")

try:
    Lexer("int a = 1; @").get_tokens()
except SyntaxError as error:
    print(f"   lexical error demo: {error}")
