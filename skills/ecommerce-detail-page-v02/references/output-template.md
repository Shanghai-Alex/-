# Output Template

Use this structure for the planning and approval stage. Keep internal generation prompts and production-only SKU out of the user-facing plan.

## Contents

- Planning template
- Planning rules
- ASCII pattern
- Final delivery report

```markdown
# [상품명] 상세페이지 이미지 기획안

## 1. 카테고리 및 판매 맥락

| 항목 | 내용 |
|---|---|
| 카테고리 | verified/assumed |
| 모드·채널 |  |
| 주요 고객 |  |
| 핵심 구매 이유 |  |
| 예상 구매 불안 |  |
| 스타일 |  |
| 정확한 컷 수 |  |
| 사실 정보 상태 | verified/assumed/confirmation needed |

## 2. 상품 사진 분석 및 배치 추천

사진이 제공된 경우에만 작성한다.

| Source ID | 파일/크기 | 확인된 내용 | 점수 | 상태 | 최적 컷 | 금지 용도 | 처리 |
|---|---|---|---:|---|---|---|---|
| source-01 |  |  |  |  |  |  |  |

**누락된 중요 사진:**
**상품 고정값 요약:**
**제거할 공급처 문구·워터마크:**

## 3. 핵심 전략

- 고객 문제/욕구:
- 가장 강한 검증된 구매 이유:
- 구매 불안과 해소 근거:
- 설득 흐름:
- 제외한 불필요 섹션:

## 4. 공통 비주얼 시스템

| 토큰 | 승인 방향 |
|---|---|
| 팔레트 |  |
| 타이포 위계 |  |
| 그리드·안전영역 |  |
| 배경 |  |
| 조명·그림자 |  |
| 상품 점유율 |  |
| 반복 모티프 |  |

## 5. 이미지 컷별 제작안

### 컷 1. [컷 이름]

**역할/목적:**

**헤드라인:**

**서브카피:**

**라벨·필수 문구:**

**이미지 구성:** 배경, 카메라, 상품 위치·크기, 인물/소품, 텍스트 영역, 정보 블록을 설명한다.

**Source ID와 crop:**

**상품 고정값:** 이 컷에서 반드시 유지할 형태, 색상, 구성품, 패턴, 소재를 적는다.

**ASCII 레이아웃:** 승인용 위치 관계만 표시한다.

**검증된 사실:**

**금지 요소:**

**합격 기준:** 상품 정확도, 정확한 한글, 모바일 가독성, 비주얼 시스템, 채널, 준법 기준을 적는다.

**확인 필요:**

## 6. 메인이미지 세트 계획

| 메인이미지 | Source ID | 구성 | 금지 요소 | 출력 계약 |
|---|---|---|---|---|
| [옵션명] |  | 흰 배경, 완전한 상품, 균형 여백, 옵션 간 동일 배율 | 모든 추가 문자, 배지, 소품, 내부 코드 | 1000×1000 JPG, ≤1,000,000 bytes |
| 전체 옵션 |  | 모든 옵션을 같은 시점과 배율로 정렬 | 모든 추가 문자, 누락 옵션, 임의 색상, 장식 프레임 | 1000×1000 JPG, ≤1,000,000 bytes |

사용자가 요청하거나 승인한 메인이미지만 계획한다. 범위가 정해지지 않았다면 옵션별, 전체 옵션, 사용 장면 이미지를 추천할 수 있지만 승인 전에는 납품 범위로 확정하지 않는다. 옵션 사진이 없으면 임의 색상 변경을 계획하지 말고 `원본 사진 필요`로 표시한다.
메인이미지에는 헤드라인, 옵션명, 색상명, 캡션, 배지, 콜아웃, 로고, 페이지 번호, 워터마크, 홍보 문구, 장식 문자를 포함한 어떤 추가 문자도 렌더링하지 않는다. 실제 상품이나 패키지에 물리적으로 존재하는 진품 인쇄만, 제거 시 상품을 왜곡하는 경우에 한해 유지한다.

## 7. 준법·품질 게이트

- 근거가 필요한 주장:
- 카테고리별 필수 확인:
- 최종 컷 규칙:
- 상품·문구·언어·압축 QA 기준:

## 8. 다음 단계

A. 이 기획안 그대로 이미지 생성
B. 컷별 카피/구성 수정
C. 상품 사진 또는 사실 정보 추가 후 다시 기획
```

## Planning Rules

- Number cuts in the plan for review, but explicitly prohibit those numbers inside final artwork.
- Put photo analysis before strategy when photos exist.
- Keep the exact approved Korean copy separate from composition notes.
- Name source IDs and product invariants for every cut.
- Show why irrelevant generic sections were omitted.
- For Coupang and wholesale/B2B, make the final planned cut the factual product-detail/specification cut.
- For wholesale, keep one headline, one subcopy, and two to four short labels per cut.
- Include only the requested or approved main-image records. Every approved main image is a 1000x1000 JPG no more than 1,000,000 bytes.
- Do not expose internal prompt recipes, supplier codes, or internal SKU in this plan.

## ASCII Pattern

Use compact planning wireframes only:

```text
┌────────────────────┐
│ 헤드라인 / 서브카피 │
├────────────────────┤
│                    │
│   상품·사용 장면    │
│                    │
├────────────────────┤
│ 짧은 근거·정보 블록 │
└────────────────────┘
```

Never render ASCII boxes, placeholder labels, empty text bars, or wireframe markers in final images.

## Final Delivery Report

After production, provide:

```markdown
| 파일 | 유형 | 크기 | bytes | JPEG 품질 | RGB/sRGB | progressive | 기술 QA | 시각 QA | 비고 |
|---|---|---:|---:|---:|---|---|---|---|---|
| cut-01.jpg | detail | 1080x1920 |  |  |  |  |  |  |  |
```

Also list failed/retried cuts, unresolved confirmations, gallery path when requested, and only the approved delivery files.
