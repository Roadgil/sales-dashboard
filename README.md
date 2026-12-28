# Sales Dashboard

**[English](#english) · [한국어](#한국어)**

---

## English

A real-time sales dashboard that counts revenue at shipment (Ship Confirm), not at CRM "Closed Won".

- Live: https://sales-dashboard-two-sooty.vercel.app (company login required)
- Case study: https://portfolio-tau-silk-27.vercel.app/portfolio_sales_dashboard.html

### Overview

Salesforce marks a deal Closed Won before it ships, so CRM figures and recognized revenue drift apart. This dashboard splits deals into Pending, Back up, ACT and Ship Confirm, and counts revenue only at Ship Confirm. It is used by a 15-person sales team and was rolled out with a one-year period of running alongside the existing spreadsheets.

### Key features

- **Real-time tracking**: per-member quarterly target vs. actual, synced through Firestore, with drag-to-sort rows
- **Scenario mode**: drag pending deals in to see what would close the gap to target; nothing is written to the database
- **Detail Report**: charts, presentation mode and A4 print layout
- **Executive report**: weekly cumulative results against quarterly targets
- **Salesforce sync**: a weekly Python job exports a report, groups lines by deal and queues candidates for one-click registration
- **Quarter rollover**: unshipped deals move to the current quarter automatically
- **Audit log**: before/after values and the user for each change
- **Korean / English** interface

### Tech stack

| Area | Tools |
|---|---|
| Front end | React 18 with in-browser Babel, Tailwind CSS (precompiled), Chart.js 4.4 |
| Data and login | Firebase Firestore, Firebase Auth |
| Sync job | Python, Selenium, pandas, firebase-admin |

### Project structure

| Path | Purpose |
|---|---|
| `index.html` | Main dashboard |
| `dashboard_26.html` | Detail Report |
| `report.html` | Executive report |
| `audit.html` | Audit log viewer |
| `forecast-sync/` | Weekly Salesforce to Firestore sync |

### Running it

**Web app** (no build step):

```bash
python -m http.server 8000
# open http://localhost:8000
```

Signing in needs an account in the connected Firebase project. To use your own project, replace `firebaseConfig` in each HTML file and set your own Firestore rules.

**Sync job** (Windows, Microsoft Edge):

```bash
cd forecast-sync
pip install -r requirements.txt
copy config.example.json config.local.json
copy member_map.example.json member_map.local.json
python run.py --dry-run "path\to\report.xls"   # parse only, no upload
python run.py                                  # full run
```

Fill in both `*.local.json` files and place a Firebase service account key in the same folder. These files are git-ignored.

### Data and privacy

No deal data is stored in this repository. Admin accounts are kept as SHA-256 hashes, and employee names, internal URLs and local paths are read from git-ignored files.

---

## 한국어

CRM의 Closed Won이 아니라 실제 출하(Ship Confirm)를 기준으로 매출을 집계하는 실시간 영업 대시보드입니다.

- 라이브: https://sales-dashboard-two-sooty.vercel.app (사내 계정 로그인 필요)
- 프로젝트 소개: https://portfolio-tau-silk-27.vercel.app/portfolio_sales_dashboard.html

### 프로젝트 개요

Salesforce는 출하 전에도 계약을 Closed Won으로 표시해 CRM 실적과 실제 매출 인식 시점이 어긋납니다. 이 대시보드는 계약을 Pending, Back up, ACT, Ship Confirm 단계로 나누고 Ship Confirm만 매출로 집계합니다. 영업팀 15명이 사용하며, 기존 엑셀과 함께 쓰는 1년의 유예기간을 두고 도입했습니다.

### 주요 기능

- **실시간 실적 관리**: 팀원별 분기 목표 대비 실적을 Firestore로 동기화, 행 드래그 정렬
- **시나리오 모드**: 미확정 건을 드래그로 얹어 목표 부족분을 계산, 실제 데이터는 변경하지 않음
- **Detail Report**: 차트, 발표 모드, A4 인쇄 레이아웃
- **경영진 보고 리포트**: 분기 목표 대비 주차별 누적 실적
- **Salesforce 동기화**: 매주 Python 작업이 리포트를 내려받아 계약 단위로 묶고, 클릭 한 번으로 등록할 후보를 생성
- **분기 자동 이월**: 출하되지 않은 건을 현재 분기로 이동
- **감사 로그**: 변경 전후 값과 실행자 기록
- **한국어 / 영어** 화면 전환

### 기술 스택

| 구분 | 사용 기술 |
|---|---|
| 프런트엔드 | React 18(브라우저 Babel), Tailwind CSS(사전 컴파일), Chart.js 4.4 |
| 데이터·로그인 | Firebase Firestore, Firebase Auth |
| 동기화 | Python, Selenium, pandas, firebase-admin |

### 폴더 구성

| 경로 | 역할 |
|---|---|
| `index.html` | 메인 대시보드 |
| `dashboard_26.html` | Detail Report |
| `report.html` | 경영진 보고 리포트 |
| `audit.html` | 감사 로그 조회 |
| `forecast-sync/` | Salesforce → Firestore 주간 동기화 |

### 실행 방법

**웹앱** (빌드 과정 없음):

```bash
python -m http.server 8000
# http://localhost:8000 접속
```

로그인하려면 연결된 Firebase 프로젝트의 계정이 필요합니다. 별도 프로젝트로 쓰려면 각 HTML의 `firebaseConfig`를 교체하고 Firestore 보안 규칙을 직접 설정하세요.

**동기화 작업** (Windows, Microsoft Edge):

```bash
cd forecast-sync
pip install -r requirements.txt
copy config.example.json config.local.json
copy member_map.example.json member_map.local.json
python run.py --dry-run "path\to\report.xls"   # 파싱만, 업로드 없음
python run.py                                  # 전체 실행
```

두 `*.local.json` 파일을 채우고 Firebase 서비스 계정 키를 같은 폴더에 둡니다. 모두 git에서 제외됩니다.

### 데이터와 보안

이 저장소에는 계약 데이터가 없습니다. 관리자 계정은 SHA-256 해시로만 보관하고, 직원 실명·사내 URL·로컬 경로는 git에서 제외된 파일에서 읽습니다.
