# text-utils

간단한 텍스트 처리 유틸리티 모음입니다.

## 기능

- `reverse(text)` — 문자열을 뒤집습니다
- `count_words(text)` — 단어 수를 셉니다
- `is_palindrome(text)` — 팰린드롬(앞뒤가 같은 문자열) 여부를 확인합니다
- `truncate(text, max_length)` — 지정한 길이로 문자열을 자릅니다

## 사용법

```python
from text_utils import reverse, count_words, is_palindrome, truncate

reverse("hello")          # "olleh"
count_words("hello world") # 2
is_palindrome("racecar")  # True
truncate("hello world", 5) # "hello..."
```

## 테스트 실행

```bash
python -m pytest tests/
```
