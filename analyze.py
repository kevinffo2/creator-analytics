#!/usr/bin/env python3
"""
Creator Analytics
퀴즈/콘텐츠용 간단한 분석 예시 스크립트
"""

import json
from collections import Counter

def analyze_results(data: list) -> dict:
    """결과 리스트를 받아 유형별 분포를 계산합니다."""
    counter = Counter(data)
    total = len(data)
    result = {}
    for key, count in counter.items():
        result[key] = {
            "count": count,
            "percentage": round(count / total * 100, 1) if total > 0 else 0
        }
    return result

def main():
    # 예시 데이터 (실제로는 Google Sheets나 파일에서 불러올 수 있음)
    sample_results = [
        "리더형", "안정형", "리더형", "탐험형", 
        "안정형", "리더형", "안정형", "탐험형", "리더형"
    ]
    
    print("=== Creator Analytics 예시 ===\n")
    print(f"총 응답 수: {len(sample_results)}")
    
    analysis = analyze_results(sample_results)
    print("\n유형별 분포:")
    for type_name, stats in analysis.items():
        print(f"  {type_name}: {stats['count']}명 ({stats['percentage']}%)")
    
    print("\n완료!")

if __name__ == "__main__":
    main()
