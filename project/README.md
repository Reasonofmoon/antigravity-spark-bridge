# Antigravity Spark Bridge

`antigravity-spark-bridge`는 Google의 개발자 에이전트 오케스트레이션 엔진인 **Antigravity**와 개인용 비서 에이전트인 **Gemini Spark**를 유기적으로 연결하기 위한 오픈소스 브릿지 도구입니다.

이 도구는 **Model Context Protocol (MCP)** 서버 규격을 채택하여, Gemini Spark가 로컬 환경의 Antigravity CLI(`agy`) 및 에이전트 인프라에 접근해 명령을 실행하거나 제어할 수 있도록 도구(Tools)를 제공합니다.

## ✨ 주요 기능 (Exposed MCP Tools)
1. **`get_cli_version`**: 로컬에 설치된 `agy` CLI 버전을 확인합니다.
2. **`list_available_agents`**: 로컬 Antigravity 환경에 세팅된 에이전트(예: Coder, Writer, Researcher 등) 목록을 가져옵니다.
3. **`list_available_models`**: 지원되는 Gemini AI 모델 목록을 조회합니다.
4. **`run_prompt`**: 특정 에이전트와 모델을 선택하여 백그라운드 샌드박스 혹은 계획 모드로 프롬프트를 일회성으로 실행하고 결과를 텍스트로 즉시 반환받습니다.

---

## 🚀 빠른 시작 (Quick Start)

### 1. 사전 요구사항 (Prerequisites)
* **Python 3.13+** (또는 Python 3.10 이상)
* **uv** (파이썬 패키지 매니저)
* **Antigravity CLI (`agy`)**가 시스템 PATH에 설치되어 있어야 합니다.

### 2. 의존성 설치
프로젝트 폴더 내에서 아래 명령을 실행하여 필요한 라이브러리를 준비합니다.
```bash
uv sync
```

### 3. MCP 서버 구동
STDIO 전송 프로토콜을 사용하는 MCP 서버를 실행합니다.
```bash
uv run main.py
```

---

## 🔗 Gemini Spark 및 Antigravity 연동 구성

### Antigravity 2.0 및 타사 MCP 클라이언트 연동
MCP 설정 파일(예: `settings.json` 혹은 클라이언트의 MCP 서버 설정)에 아래와 같이 등록하여 로컬 에이전트가 이 브릿지를 도구로 사용할 수 있게 합니다.

```json
{
  "mcpServers": {
    "antigravity-spark-bridge": {
      "command": "uv",
      "args": [
        "--directory",
        "C:/Users/sound/orca/workspaces/antigravity-spark-bridge/project",
        "run",
        "main.py"
      ]
    }
  }
}
```

---

## 📜 라이선스 (License)
이 프로젝트는 [MIT 라이선스](./LICENSE)를 따릅니다.
