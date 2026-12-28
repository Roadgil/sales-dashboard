# Salesforce Opportunity Owner(영문 풀네임) -> sales-dashboard의 member 코드 / team 매핑.
# 실명이 들어가므로 저장소에는 두지 않고 member_map.local.json(.gitignore 대상)에서 읽는다.
# 형식은 member_map.example.json 참고.
import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent / "member_map.local.json"
if not _PATH.exists():
    raise FileNotFoundError(f"{_PATH.name} 이 없습니다. member_map.example.json 을 복사해 채워주세요.")
_data = json.loads(_PATH.read_text(encoding="utf-8"))

OWNER_TO_MEMBER = _data["members"]
OWNER_TO_TEAM = _data["teams"]
