# Codex Skill Kit Anywhere

송원진의 PC에 설치돼 있던 **Codex 사용자 스킬 108개**를 다른 PC에서 선택 설치하기 위한 스냅샷입니다. 스킬을 전부 직접 제작했다는 의미가 아닙니다. 원본 제작자·라이선스와 설치본의 변경 여부를 함께 보존합니다.

- 스냅샷: 2026-12-02
- 가져온 범위: 기존 Codex 사용자 `skills/`의 108개 디렉터리, 총 321개 파일
- 주요 원본 묶음: https://github.com/kimcheolhui9846/skill_kit_kch
- `SKILL.md` 101개는 로컬 원본 묶음과 바이트 단위 동일, 7개는 설치본 변형입니다. `manifest.json`을 참고하세요.
- 인증 정보, 개인 전역 AGENTS.md/CLAUDE.md, 대화·메모리, Codex 앱 내장/캐시 플러그인과 `.system`은 포함하지 않았습니다.
- 별도 `~/.agents/skills`에서 발견한 find-skills·improve-astra-prompts 등은 이 스냅샷 범위에 포함하지 않았습니다. 이 저장소가 PC의 모든 확장 기능을 복제하지는 않습니다.

## 빠른 시작 (Windows PowerShell)

Git·Python 3.9 이상과 Codex가 필요합니다. 설치 스크립트는 Python 표준 라이브러리만 씁니다. 프로젝트 밖 작업 폴더에서 실행하세요.

```powershell
git clone https://github.com/raccoon0120-swj/codex-skill-kit-anywhere.git
cd codex-skill-kit-anywhere
python install.py
```

첫 명령은 복사 계획만 보여줍니다. 선택된 SKILL.md와 함께 사용할 scripts·references를 읽고, 적용하려면:

```powershell
python install.py --apply
python install.py --verify
```

기본 12개: systematic-debugging, verification-before-completion, receiving-code-review, requesting-code-review, test-driven-development, karpathy-guidelines, api-design, database-migrations, error-handling, frontend-design, accessibility, git-master.

전체 108개가 필요하면:

```powershell
python install.py --all
python install.py --all --apply
python install.py --all --verify
```

특정 스킬만 고르거나 구버전 환경의 경로를 지정할 수도 있습니다.

```powershell
python install.py --skills systematic-debugging api-design --apply
# 자신의 Codex가 이 경로를 사용하는 경우에만:
python install.py --dest "$HOME/.codex/skills" --apply
```

기본 목적지는 `~/.agents/skills`입니다. 기존 동명 폴더는 덮어쓰지 않고 SKIP합니다. SKIP은 최신본 설치 성공을 뜻하지 않으며, `--verify`가 다른 내용과 누락을 보고합니다. 기본·구버전 경로에 같은 이름을 중복 등록하지 마세요.

Linux/macOS/WSL에서는 같은 명령의 `python`을 `python3`로 바꿔 실행합니다.

## 인식과 의존성 확인

새 Codex 세션에서 `/skills` 또는 해당 UI의 스킬 목록을 확인하고 스킬 이름을 명시해 실제 읽은 경로를 보고하게 하세요. 안 보이면 재시작·도구 버전·설치 경로를 확인하세요. 공식 문서: https://developers.openai.com/codex/skills

이 스크립트는 파일만 복사하며 스킬의 실행 스크립트, MCP 서버, kit 명령, 브라우저, tmux, 플러그인, 모델, Codex 자체는 설치하지 않습니다. 특히 task-approval·session-recovery 및 oh-my-codex 관련 스킬은 원본 런타임/명령 의존성을 읽고 준비해야 합니다. 설치됐다고 모든 스킬이 즉시 실행 가능한 것은 아닙니다.

기존 개인 작성자·비밀번호·토큰·전역 설정을 다른 사람에게 복사하지 마세요. AI가 제안한 명령도 작업 범위와 승인 규칙을 확인하고 실행하세요.

## 스터디룸 2인 프로젝트에서 쓰기

프로젝트의 AGENTS.md·CLAUDE.md는 각자 로컬에 생성하고 `.gitignore`로 제외합니다. 해당 파일을 이 공개 배포 저장소나 프로젝트 GitHub에 올리지 않습니다. 설치기는 이 파일을 생성·수정하지 않습니다.

시작 프롬프트 예:

> 나는 고유민이고 송원진과 스터디룸 서비스를 개발한다. 로컬 AGENTS.md를 실제로 읽고 적용 경로·브랜치·테스트 규칙을 요약해 줘. systematic-debugging과 verification-before-completion을 실제로 읽고 적용해 줘. 최신 dev에서 yumin/feature-기능을 만들고 개인 브랜치에만 push해. dev/main은 상대 승인과 CI를 거친 PR로만 반영해. 리뷰 답신은 초안을 보여주고 내가 확인·승인한 뒤 게시해. 실제 실행한 테스트만 기록하고 Git 작성자는 실제 사람으로 정확하게 남겨.

## 출처·라이선스

`LICENSE`, `THIRD_PARTY_NOTICES.md`, `sources.lock.json`, `licenses/` 및 각 스킬에 포함된 라이선스를 함께 보존했습니다. 개별 출처의 라이선스가 우선하며 전부를 단일 신규 저작물로 주장하지 않습니다. `sources.lock.json`은 원본 묶음의 출처 기록이고, `manifest.json`은 이 배포 스냅샷의 파일 해시입니다.

`manifest.json`의 `upstream_skill_matches`는 로컬 원본 묶음에서 동일한 SKILL.md가 발견된 상대 경로입니다. 원본 저장소 최신판과 완전히 같다는 의미는 아닙니다. 파일 해시는 무결성 비교용이며 악성 코드 부재를 보증하지 않습니다.

## 업데이트

```powershell
git pull --ff-only
python install.py --verify
```

기존 스킬은 자동 덮어쓰지 않습니다. 차이를 검토하고 사용자가 백업·갱신한 후 재검증하세요.
