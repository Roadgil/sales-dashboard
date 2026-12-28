import json
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# 사내 URL·로컬 경로는 저장소에 두지 않고 config.local.json(.gitignore 대상)에서 읽는다.
# 형식은 config.example.json 참고.
_local = json.loads((BASE_DIR / "config.local.json").read_text(encoding="utf-8"))

SF_REPORT_URL = _local["SF_REPORT_URL"]

# Firebase Admin SDK 서비스 계정 키 (2026-08-03 발급, .gitignore의 *firebase-adminsdk*.json
# 패턴으로 저장소에는 올라가지 않음).
FIREBASE_CRED_PATH = BASE_DIR / _local["FIREBASE_CRED_FILE"]

DOWNLOAD_DIR = BASE_DIR / "downloads"
STATE_PATH = BASE_DIR / "state" / "state.json"

# Salesforce 로그인은 회사 SSO(OS 계정 토큰)로 처리되므로 아이디/비밀번호를 따로 코드에
# 두지 않는다 - RMA/ICBL 자동화와 동일하게 "전용 포트 + 전용 프로필"의 Edge 인스턴스를
# 한 번 띄워두면 이후 실행에서 로그인 없이 리포트가 바로 열린다
# (9333=Oracle/ICBL, 9334=RMA, 9335=forecast-sync - 서로 겹치지 않는 별도 값).
EDGE_DEBUG_PORT = 9335
EDGE_PROFILE_DIR = _local["EDGE_PROFILE_DIR"]

# Time Frame 필터: From은 고정, To는 최초 2028-12-31에서 시작해 매 실행마다 +30일씩 확장
FROM_FIXED = date(2026, 7, 1)
FIRST_TO = date(2028, 12, 31)
TO_STEP_DAYS = 30

DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
