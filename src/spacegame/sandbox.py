import builtins
import ast

class SandboxError(Exception):
    pass

def check(s):
    tree = ast.parse(s)
    for n in ast.walk(tree):
        match n:
            case ast.Attribute(attr=name) | ast.Name(id=name) | ast.alias(name=name) if name.startswith("_") and len(name) != 1:
                raise SandboxError(f"{n.lineno}行目: {name} は使えません")
            case ast.alias(asname=str() as name) if name.startswith("_"):
                raise SandboxError(f"{n.lineno}行目: {name} は使えません")
            case ast.ExceptHandler(type=None):
                raise SandboxError(f"{n.lineno}行目: expect: は使えません")

def player_import(name,*arrs,**kwargs):
    if name in SAFE_IMPORT:
        return builtins.__import__(name,*arrs,**kwargs)
    else:
        raise ImportError(f"{name}は利用できません")

SAFE_BUILTINS = {
    # 数値・計算
    "abs": abs,
    "divmod": divmod,
    "max": max,
    "min": min,
    "pow": pow,
    "round": round,
    "sum": sum,
    # 型・変換
    "bool": bool,
    "int": int,
    "float": float,
    "str": str,
    "list": list,
    "dict": dict,
    "tuple": tuple,
    "set": set,
    "isinstance": isinstance,
    # ループ・リスト操作
    "range": range,
    "len": len,
    "enumerate": enumerate,
    "zip": zip,
    "reversed": reversed,
    "sorted": sorted,
    "map": map,
    "filter": filter,
    "all": all,
    "any": any,
    # 例外
    "Exception": Exception,
    "ValueError": ValueError,
    "TypeError": TypeError,
    "KeyError": KeyError,
    "IndexError": IndexError,
    "ZeroDivisionError": ZeroDivisionError,

    #自作
    "__import__":player_import,
}
SAFE_IMPORT = {
    "math",
    "random",
    "heapq",
    "collections",
    "itertools",
}


