"""Типа тест пустой модуль (пока что)"""
import pprint as pp


x = range(1, 5)
y = range(5, 1, -1)
r = {a: b for a, b in zip(x,y)}

pp.pprint(r, width=15, indent=2, compact=False)