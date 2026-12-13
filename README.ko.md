# Production Core v1.2
UX/UI 두 스킬만 유지한 안정화 버전. 일반 모델은 UNIVERSAL-PROMPT.md 또는 별도 TXT만 읽으면 된다. Unslop의 시각 설계 방법을 선별 반영하되 기존 디자인, 접근성, 작업 범위를 우선한다.

## GitHub 설치
프로젝트 폴더에서 `npx skills add Tasty-tofu/Slopjegeogi`를 실행한다. Node.js/npm 필요. `--skill production-ui`로 단일 스킬 선택, `-a claude-code` 또는 `-a codex`로 에이전트 지정 가능. CLI 설치는 실제 원격 배포 후 확인해야 한다.

## 설치
압축을 해제한 폴더에서 `python install.py --project "/프로젝트/경로" --agent claude --dry-run` 실행하고 확인 후 `--dry-run` 제거. `--agent shared`는 `.agents/skills`, `--agent all`은 양쪽에 복사한다. 현재 에이전트 버전의 지원 경로를 확인한다. `--only production-ui` 등으로 선택 설치 가능. 기존 스킬을 자동 교체하지 않는다. v1.0/v1.1 사용자는 백업 후 대상 두 폴더를 직접 이동하고 이전 자동 호출 규칙을 제거한다. 캐시 파일은 복사/비교에서 제외되지만 실제 내용 차이는 충돌로 처리한다. 자동 삭제, 네트워크 호출 없음.

## 적용
- UX: `production-ux를 적용해 현재 화면의 중복 문구와 사용 흐름만 개선해.`
- UI: `production-ui를 적용해 현재 화면의 시각적 일관성만 개선해.`
- 둘 다 필요한 경우에만 함께 요청. C1~C5는 동일하게 적용한다. 작은 수정에는 변경 범위만 검수한다.
- 일반 LLM: UNIVERSAL-PROMPT.md 또는 CORE-PROMPT.txt를 첨부한다. SOURCE-BUNDLE.txt는 소스 검토용이며 실행용이 아니다. 별도 파일이나 도구가 없으면 프롬프트 내에서만 작업한다.

## 검사와 테스트
`python skills/production-ux/scripts/scan_copy.py snapshot.txt` — UTF-8 렌더링 텍스트 후보 탐지. 빈 줄은 블록 구분. 한 번의 줄바꿈을 허용하므로 인접 문자열 오탐이 가능하다. 필수 안내, 개발자 도구, 오류 메시지는 문맥상 유지한다. 자동 삭제 없음.
`python tests/test_core.py` — 회귀 테스트, 공통 게이트, 프롬프트 크기, 설치 충돌 및 캐시 제외. 실제 모델 성능, 브라우저 제품 품질, Windows 동작은 검증하지 않았다.

## 출처 및 변경
시각 방향·디자인 토큰·안티패턴 일부를 Damir Sokolovsky(@heydamir)의 unslop (https://github.com/heydamir/unslop, 제공된 snapshot 97daa3eb365670ea3f87ed85356cbfcee18105a5)에서 각색. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); 라이선스 원문은 skills/production-ui/LICENSE-unslop.txt. 수치 선택화, 기존 브랜드 보호, 접근성·범위 제약 강화, 영상/이미지 생성 워크플로우 및 원본 이미지 제외. 원작자의 보증이나 승인을 의미하지 않는다.
