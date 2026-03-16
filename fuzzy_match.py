#!/usr/bin/env python3
"""Fuzzy string matching with scoring."""
def fuzzy_score(query,text):
    if not query:return 1.0 if not text else 0
    if not text:return 0
    qi=0;matches=0
    for c in text:
        if qi<len(query) and c==query[qi]:matches+=1;qi+=1
    if qi<len(query):return 0
    return matches/max(len(query),len(text))
