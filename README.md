# Codex Skill Kit Anywhere

## 준비물

- Git
- Python 3.9 이상
- Codex

Windows PowerShell 기준 명령입니다. Linux·macOS·WSL에서는 `python` 대신 `python3`를 사용하세요.

## 다운로드

프로젝트 밖의 작업 폴더에서 실행하세요.

```powershell
git clone https://github.com/raccoon0120-swj/codex-skill-kit-anywhere.git
cd codex-skill-kit-anywhere
```

Git 없이 받으려면 [ZIP 다운로드](https://github.com/raccoon0120-swj/codex-skill-kit-anywhere/archive/refs/heads/main.zip)를 누르고 압축을 푼 뒤, 해당 폴더에서 터미널을 여세요.

## 설치 및 확인

기본 12개 스킬을 설치하려면 다음 명령을 순서대로 실행하세요.

```powershell
python install.py
python install.py --apply
python install.py --verify
```

첫 명령은 설치 계획만 표시하고, `--apply`가 파일을 복사하며, `--verify`가 설치된 파일을 확인합니다.

전체 108개 스킬을 설치하려면 다음 명령을 사용하세요.

```powershell
python install.py --all
python install.py --all --apply
python install.py --all --verify
```

특정 스킬만 설치할 수도 있습니다.

```powershell
python install.py --skills systematic-debugging api-design --apply
python install.py --skills systematic-debugging api-design --verify
```

기본 설치 위치는 `~/.agents/skills`입니다. 기존에 같은 이름의 폴더가 있으면 덮어쓰지 않고 건너뜁니다. 검증 결과에서 누락이나 차이를 확인하세요.

Codex가 다른 스킬 경로를 사용하는 환경에서는 설치와 검증에 같은 경로를 지정하세요.

```powershell
python install.py --dest "$HOME/.codex/skills" --apply
python install.py --dest "$HOME/.codex/skills" --verify
```

## Codex에서 사용

설치 후 Codex를 새로 시작하고 스킬 목록을 확인하세요. 작업 요청에 사용할 스킬 이름을 함께 적으세요.

```text
systematic-debugging 스킬을 읽고 적용해서 현재 오류의 원인을 찾아줘.
```

설치기는 스킬 파일만 복사합니다. 개별 스킬에 별도 도구나 실행 환경이 필요하면 해당 스킬의 `SKILL.md`에 따라 준비하세요.
