#!/usr/bin/env python3
"""전세가율·전월세 리포트 — 시군구·계약월의 전월세 거래로 전세 비중·중위 보증금·전세가율을 단지별로 정리합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
