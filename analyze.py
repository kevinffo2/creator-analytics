#!/usr/bin/env python3
"""퀴즈나 콘텐츠 결과를 유형별로 집계합니다."""

import argparse
from collections import Counter
from pathlib import Path


def analyze_results(data: list) -> dict:
    counter = Counter(data)
    total = len(data)
    result = {}
    for key, count in counter.items():
        result[key] = {
            "count": count,
            "percentage": round(count / total * 100, 1) if total > 0 else 0,
        }
    return result


def load_results(path: str) -> list:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip()]


def main():
    parser = argparse.ArgumentParser(description="결과 목록의 유형별 분포를 계산합니다.")
    parser.add_argument("file", nargs="?", help="한 줄에 결과 하나가 들어 있는 텍스트 파일")
    args = parser.parse_args()

    if args.file:
        data = load_results(args.file)
    else:
        data = [
            "리더형",
            "안정형",
            "리더형",
            "탐험형",
            "안정형",
            "리더형",
            "안정형",
            "탐험형",
            "리더형",
        ]
        print("파일을 주지 않아 예시 데이터로 계산합니다.\n")

    print(f"총 응답 수: {len(data)}")
    for name, stats in analyze_results(data).items():
        print(f"  {name}: {stats['count']}명 ({stats['percentage']}%)")


if __name__ == "__main__":
    main()
