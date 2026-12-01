# 소유자 PC에서 GitHub에 최초 공개하기

이 파일은 최초 업로드가 차단된 경우의 수동 안내입니다. GitHub에 원격 저장소가 생성됐다는 증거가 아닙니다.

이미 만들어진 로컬 Git 저장소 폴더에서 본인 GitHub 계정으로 실행합니다. 다음 명령은 실제로 새 공개 저장소를 생성하고 파일을 게시합니다.

```powershell
gh auth login --hostname github.com
gh repo create raccoon0120-swj/codex-skill-kit-anywhere --public --source . --remote origin --push
gh repo view raccoon0120-swj/codex-skill-kit-anywhere --json nameWithOwner,visibility,url
```

현재 폴더에는 로컬 커밋이 준비되어 있습니다. ZIP으로 전달받은 경우 ZIP에는 `.git`을 넣지 않았으므로 먼저 초기화합니다. 실제 본인의 Git 작성자·GitHub 연결 이메일을 확인한 뒤 커밋합니다.

```powershell
git init -b main
git config user.name "본인의 실제 이름"
git config user.email "본인 GitHub에 연결된 이메일 또는 본인 noreply 이메일"
git add .
git diff --cached --stat
git commit -m "chore: package installed Codex skills for sharing"
```

이후 위 gh 명령으로 생성·게시합니다. 대상 이름이 이미 있다면 새로 만들거나 덮어쓰기 전에 소유자·현재 파일·가시성을 확인하세요. 인증 토큰을 명령 URL이나 README에 넣지 마세요.
