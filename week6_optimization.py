# Week 6: Simple optimization transformations (loop unrolling and constant propagation)
# These routines operate on a toy intermediate representation (list of statements).

def loop_unroll(ir, loop_var, start, end, body, factor=2):
    """
    ir: list to append transformed code
    loop_var: variable name
    start,end: integer bounds (inclusive start, exclusive end)
    body: list of statements as strings containing '{i}' placeholder to replace loop_var value
    factor: unroll factor
    """
    i = start
    while i + factor <= end:
        for k in range(factor):
            for stmt in body:
                ir.append(stmt.format(i=i+k))
        i += factor
    # handle remainder
    while i < end:
        for stmt in body:
            ir.append(stmt.format(i=i))
        i += 1

def const_propagation(statements):
    """
    statements: list of simple assignments like 'a = 5', 'b = a + 2', 'c = b * 3'
    returns transformed statements with constants propagated where possible.
    """
    consts = {}
    out = []
    for s in statements:
        left, right = [x.strip() for x in s.split('=',1)]
        # substitute known constants in right
        for k,v in consts.items():
            right = right.replace(k, str(v))
        # evaluate if possible (simple numeric eval)
        try:
            val = eval(right, {}, {})
            consts[left] = val
            out.append(f"{left} = {val}  # propagated")
        except Exception:
            consts.pop(left, None)
            out.append(f"{left} = {right}")
    return out

if __name__ == "__main__":
    # demo loop unrolling
    ir = []
    loop_unroll(ir, 'i', 0, 7, ["A[{i}] = B[{i}] + 1;"], factor=3)
    print("Unrolled loop (factor=3):")
    for line in ir: print(line)

    # demo constant propagation
    stmts = ["a = 5", "b = a + 2", "c = b * 3", "d = x + 1", "a = 7", "e = a + b"]
    print("\nOriginal statements:")
    print("\n".join(stmts))
    print("\nAfter constant propagation:")
    for line in const_propagation(stmts): print(line)
