# kakao_BE

카카오톡처럼 방을 만들고 대화하는 **채팅 서버 연습 프로젝트** (FastAPI + SQLAlchemy + PostgreSQL, 2025-08). 실시간 전송(WebSocket)은 없고 요청할 때마다 메시지를 읽는다.

## 실행

Python 3.10 과 PostgreSQL 이 필요하다.

```bash
git clone https://github.com/gyumingim/kakao_BE.git && cd kakao_BE
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt "psycopg[binary]"

createdb kakao
export DATABASE_URL="postgresql+psycopg://사용자:비밀번호@localhost:5432/kakao"
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python main.py                                       # http://localhost:8000/docs
```

표는 시작할 때 자동으로 만들어진다. `DATABASE_URL` 이 없으면 시작할 때 오류가 난다.

## API

| 주소 | 하는 일 | 보낼 값 |
|---|---|---|
| `POST /register`, `POST /login` | 가입, 로그인 | `domain/auth/schema.py` |
| `POST /create_room` | 방 만들기 | `name`, `type`, `create_by`(사용자 id) |
| `POST /rooms/join` | 방 들어가기 | `user_id`, `room_id` |
| `DELETE /rooms/{room_id}` | 방 없애기 | |
| `POST /send_message` | 메시지 보내기 | `sender_id`, `room_id`, `content` |
| `POST /get_messages` | 방 메시지 보기 | `room_id` |
| `GET /all_rooms`, `/all_messages`, `/all_accounts` | 전체 보기 (개발용) | |

## 구조

| 경로 | 내용 |
|---|---|
| `main.py` | 앱과 모든 주소 |
| `domain/auth`, `room`, `message` | 기능별 `model`(표) · `schema`(입력) · `crud`(DB) · `service`(규칙) |
| `database/database.py` | DB 연결 |
| `security/security.py` | JWT 만들기·확인 |
| `alembic/` | DB 변경 관리 (초기 설정) |
| `render.yaml`, `start.sh` | Render 배포. 환경 변수 `DATABASE_URL`, `SECRET_KEY` 를 대시보드에서 넣는다 |

## ⚠️ 공개 서비스로 쓰기 전에 반드시 고칠 것

1. **비밀번호를 그대로 저장하고 비교한다.** bcrypt 나 argon2 로 바꿔야 한다.
2. **로그인 확인이 없다.** 누구나 다른 사람 id 로 메시지를 보내고 전체 계정을 볼 수 있다. JWT 함수는 있지만 주소에 연결되지 않았다.
3. `/all_accounts`, `/all_messages` 를 없애거나 막는다.
4. CORS 가 모두 열려 있다.

## 이어서 할 일

위 네 가지 → WebSocket 으로 실시간 전송 → 메시지 나눠 읽기 → 자동 시험 추가
