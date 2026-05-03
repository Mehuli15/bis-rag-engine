# debug_check.py
from src.retriever import retrieve

res = retrieve("cement for road", k=5)
print(len(res))
print(res[0])