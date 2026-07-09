# Ecommerce Detail Page Codex Skill

Codex에서 상품 상세페이지를 기획하고 이미지 컷으로 제작하기 위한 개인/팀용 스킬 저장소입니다.

## 포함된 주요 규칙

- 상세페이지 최종 이미지는 9:16 세로 비율로 제작합니다.
- 도매용 상세페이지 제작 모드를 제공합니다.
- 도매용은 메인카피, 서브카피, 짧은 제품 설명, 옵션, 구성, 규격 중심으로 텍스트를 줄입니다.
- 쿠팡용과 도매용 모두 이미지 안에 `1/7`, `2/7`, `PAGE 1`, `cut-01` 같은 페이지 번호를 넣지 않습니다.
- 쿠팡용과 도매용 모두 옵션, 구성, 규격, 소재 등 제품 상세 정보는 마지막 컷에 배치합니다.
- 상품 사진이 있으면 사진 분석 후 배치 추천을 먼저 수행합니다.
- 실제 판매용 이미지 생성 전 기획안을 먼저 보여주고 승인 후 제작합니다.

## 설치

PowerShell에서 저장소 루트 기준으로 실행합니다.

```powershell
.\install.ps1
```

수동 설치:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.codex\skills" | Out-Null
Copy-Item -Recurse -Force -Path ".\skills\ecommerce-detail-page" -Destination "$HOME\.codex\skills\ecommerce-detail-page"
```

## 업데이트

이 저장소에서 스킬 파일을 수정한 뒤 다시 설치합니다.

```powershell
.\install.ps1
```

## 폴더 구조

```text
skills/
  ecommerce-detail-page/
    SKILL.md
    agents/
    references/
    scripts/
```

## 사용 예시

Codex에서 다음처럼 요청합니다.

```text
상세페이지 제작
쿠팡 상세페이지 제작
도매용 상세페이지 제작
이 상품 사진으로 상세페이지 만들어줘
```
