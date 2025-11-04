# Week 5: LL(1) parser demo and produce a LALR (bison) sample grammar file.
# Run LL(1) predictive parser on simple grammar and write out lalr_sample.y for Bison.

from collections import defaultdict

# A small grammar for arithmetic (for LL(1) demo) in simplified form:
G = {
    "S": [["E"]],
    "E": [["T","E'"]],
    "E'":[["+","T","E'"],["ε"]],
    "T": [["F","T'"]],
    "T'":[["*","F","T'"],["ε"]],
    "F":[["(","E",")"],["id"]]
}

# FIRST/FOLLOW functions reuse week3 logic (concise for brevity)
def compute_first(grammar):
    first = defaultdict(set)
    changed=True
    while changed:
        changed=False
        for A, prods in grammar.items():
            for prod in prods:
                i=0; nullable=True
                while i<len(prod) and nullable:
                    X=prod[i]
                    if X not in grammar:
                        if X not in first[A]: first[A].add(X); changed=True
                        nullable=False
                    else:
                        before=len(first[A])
                        first[A].update(x for x in first[X] if x!='ε')
                        if 'ε' in first[X]: nullable=True; i+=1
                        else: nullable=False
                        if len(first[A])!=before: changed=True
                if nullable:
                    if 'ε' not in first[A]: first[A].add('ε'); changed=True
    return first

def compute_follow(grammar, first, start):
    follow=defaultdict(set); follow[start].add('$'); changed=True
    while changed:
        changed=False
        for A,prods in grammar.items():
            for prod in prods:
                trailer=set(follow[A])
                for sym in reversed(prod):
                    if sym in grammar:
                        before=len(follow[sym])
                        follow[sym].update(trailer)
                        if len(follow[sym])!=before: changed=True
                        if 'ε' in first[sym]:
                            trailer.update(x for x in first[sym] if x!='ε')
                        else:
                            trailer = set(x for x in first[sym] if x!='ε')
                    else:
                        trailer = {sym}
    return follow

def build_parse_table(grammar, first, follow):
    table = {}
    for A, prods in grammar.items():
        for prod in prods:
            # compute FIRST(prod)
            first_prod=set()
            nullable=True
            for X in prod:
                if X in grammar:
                    first_prod.update(x for x in first[X] if x!='ε')
                    if 'ε' in first[X]:
                        continue
                    else:
                        nullable=False; break
                else:
                    first_prod.add(X); nullable=False; break
            if nullable: first_prod.add('ε')
            for terminal in (first_prod - {'ε'}):
                table[(A,terminal)] = prod
            if 'ε' in first_prod:
                for b in follow[A]:
                    table[(A,b)] = prod
    return table

# Simple LL(1) parser driver
def parse(tokens, table, start='S'):
    stack = [ '$', start ]
    ip = 0
    tokens = tokens + ['$']
    while stack:
        top = stack.pop()
        cur = tokens[ip]
        if top == cur == '$': return True
        if top not in G:  # terminal
            if top == cur:
                ip += 1
                continue
            else:
                return False
        rule = table.get((top, cur))
        if not rule: return False
        for sym in reversed(rule):
            if sym != 'ε': stack.append(sym)
    return False

if __name__ == "__main__":
    first = compute_first(G)
    follow = compute_follow(G, first, "S")
    table = build_parse_table(G, first, follow)
    print("FIRST:", dict(first))
    print("FOLLOW:", dict(follow))
    print("Parsing table entries (sample):")
    for k,v in list(table.items())[:20]: print(k, "->", v)

    # test parse: id + id * id   -> tokens: id + id * id
    tokens = ['id','+','id','*','id']
    ok = parse(tokens, table, 'S')
    print("Parse result for", tokens, ":", ok)

    # write a sample Bison (LALR) grammar file to disk
    bison = r'''
%{
#include <stdio.h>
%}
%token ID NUM
%%
expr: expr '+' term { printf("plus\n"); }
    | term
    ;
term: term '*' factor { printf("mul\n"); }
    | factor
    ;
factor: '(' expr ')' | ID | NUM ;
%%
int main(){ yyparse(); return 0; }
'''
    with open('c:/Users/saiki/Desktop/Github Copiolet/CD/lalr_sample.y','w') as f:
        f.write(bison.strip())
    print("Wrote sample LALR grammar to lalr_sample.y (use bison to compile).")
