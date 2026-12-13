import sys

def tracer(frame, event, arg):
    check(frame.f_lineno)
    if event == "line":
        print("今の行:", frame.f_lineno)
    return tracer

def f():
    print("1の上だよー")
    a = 1
    print("1の下だよー")
    b = 2
    c = 3
    d = -1

def check(n):
    a = 11
    if n == a:
        raise ValueError(f"{a}はダメ")
    return n

sys.settrace(tracer)

try:
    f()
except ValueError as e:
    print("捕まえた:", e)   

sys.settrace(None)