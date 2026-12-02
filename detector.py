# BIS-EV-23-HS | Smell detector built on Python ast
import ast

LIMITS = {"lines": 40, "depth": 3, "branches": 10, "magic": 8}


def _depth(node, d=0):
    kids = [_depth(c, d + isinstance(c, ast.If)) for c in ast.iter_child_nodes(node)]
    return max([d] + kids)


def analyse(source):
    rows = []
    for fn in [n for n in ast.walk(ast.parse(source)) if isinstance(n, ast.FunctionDef)]:
        magic = sum(isinstance(n, ast.Constant) and isinstance(n.value, (int, float))
                    and not isinstance(n.value, bool) and n.value not in (0, 1)
                    for n in ast.walk(fn))
        m = {"function": fn.name, "lines": fn.end_lineno - fn.lineno + 1,
             "depth": _depth(fn), "branches": sum(isinstance(n, ast.If) for n in ast.walk(fn)),
             "magic": magic}
        m["smells"] = sum(m[k] > LIMITS[k] for k in LIMITS)
        rows.append(m)
    return rows


def total_smells(source):
    return sum(r["smells"] for r in analyse(source))
