# -*- coding: utf-8 -*-
"""Mod 名称匹配：精确名优先，归一化只在无歧义时兜底。"""
import re
from collections import Counter

_SEP_RE = re.compile(r"[ \-_\.]")


def exact_key(name: str) -> str:
    return (name or "").strip().casefold()


def loose_key(name: str) -> str:
    return _SEP_RE.sub("", exact_key(name))


def best_match(candidates, name: str):
    """从 candidates 中找与 name 对应的真实 key。

    精确匹配优先；无精确匹配时，仅当归一化候选唯一才认，
    多个候选视为歧义返回 None（绝不随便取第一个）。
    """
    items = list(candidates)
    exact = [c for c in items if exact_key(c) == exact_key(name)]
    if exact:
        return exact[0]
    loose = [c for c in items if loose_key(c) == loose_key(name)]
    return loose[0] if len(loose) == 1 else None


def loose_counts(names) -> Counter:
    return Counter(loose_key(n) for n in names if n)


def name_in_set(names: set, name: str) -> bool:
    return exact_key(name) in names or loose_key(name) in names
