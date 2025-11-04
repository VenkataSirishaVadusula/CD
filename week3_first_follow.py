# Week 3: FIRST and FOLLOW computation simulator for a grammar.
# Usage: python week3_first_follow.py
# Edit the grammar dict below to try other grammars.

from collections import defaultdict

# Grammar: dictionary LHS -> list of RHS lists
# Example: simple expression grammar
grammar = {
    "E": [["T","E'"]],
    "E'":[["+","T","E'"],["ε"]],
    "T":[["F","T'"]],
    "T'":[["*","F","T'"],["ε"]],
    "F":[["(","E",")"],["id"]]
}

def first_of_symbol(sym, first, grammar):
    if sym == "ε": return {"ε"}
    if sym not in grammar:
        return {sym}
    return first[sym]

def compute_first(grammar):
    first = defaultdict(set)
    changed = True
    while changed:
        changed = False
        for A, productions in grammar.items():
            for prod in productions:
                i = 0
                produce_epsilon = True
                while i < len(prod) and produce_epsilon:
                    sym = prod[i]
                    if sym == "ε":
                        if "ε" not in first[A]:
                            first[A].add("ε"); changed=True
                        produce_epsilon = False
                        break
                    if sym not in grammar:
                        if sym not in first[A]:
                            first[A].add(sym); changed=True
                        produce_epsilon = False
                        break
                    # add FIRST(sym) - {ε}
                    before = len(first[A])
                    first[A].update(x for x in first[sym] if x != "ε")
                    if len(first[A]) != before: changed=True
                    if "ε" in first[sym]:
                        produce_epsilon = True; i += 1
                    else:
                        produce_epsilon = False
                if produce_epsilon:
                    if "ε" not in first[A]:
                        first[A].add("ε"); changed=True
    return first

def compute_follow(grammar, first, start_symbol):
    follow = defaultdict(set)
    follow[start_symbol].add("$")
    changed = True
    while changed:
        changed = False
        for A, productions in grammar.items():
            for prod in productions:
                trailer = set(follow[A])
                for sym in reversed(prod):
                    if sym in grammar:
                        before = len(follow[sym])
                        follow[sym].update(trailer)
                        if len(follow[sym]) != before: changed=True
                        if "ε" in first[sym]:
                            trailer.update(x for x in first[sym] if x != "ε")
                        else:
                            trailer = set(x for x in first[sym] if x != "ε")
                    else:
                        trailer = {sym}
    return follow

if __name__ == "__main__":
    start = "E"
    first = compute_first(grammar)
    follow = compute_follow(grammar, first, start)
    print("FIRST sets:")
    for nt in grammar:
        print(nt, ":", first[nt])
    print("\nFOLLOW sets:")
    for nt in grammar:
        print(nt, ":", follow[nt])

# Note: Implement lexical analyzer using JLex/flex: reuse lex files from week1/week2; for JLex create .lex
# (This script focuses on FIRST/FOLLOW simulation.)
