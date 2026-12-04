# Creator Analytics

퀴즈와 콘텐츠 결과를 유형별로 집계하는 스크립트입니다.

한 줄에 결과 하나가 들어 있는 텍스트 파일을 읽어 인원수와 비율을 출력합니다.

## 사용법

```bash
git clone https://github.com/kevinffo2/creator-analytics.git
cd creator-analytics
python analyze.py results.txt
```

`results.txt` 예시는 아래와 같습니다.

```text
리더형
안정형
리더형
탐험형
```

파일을 생략하면 내장된 예시 데이터로 실행됩니다.

```bash
python analyze.py
```

## 라이선스

MIT License
