# Intake Flow

Use this flow only for information that remains unresolved. Ask one choice-based question at a time, record every answer, and skip facts the user already supplied.

## Contents

- Product photos
- Progress mode
- Category
- Product and core features
- Main customer
- Optional sales channel
- Style
- Exact cut count
- Required facts
- Fast path

## 1. Product Photos

Ask first unless photos are already attached.

```text
상품 사진이 있나요?

A. 있음, 첨부한 사진을 기준으로 제작
B. 있음, 곧 첨부할 예정
C. 없음, 상품명/카테고리 기준으로 판매용 초안 제작
```

- For A, inspect the files before the next question.
- For B, wait unless the user explicitly asks to proceed without them.
- For C, label generated visuals as `판매용 초안` until real product appearance and facts are supplied.

## 2. Progress Mode

```text
상세페이지 제작 방식을 골라주세요.

A. 상품명만 입력하고 추천 가정으로 기획
B. 항목을 하나씩 선택해서 정확하게 기획
C. 도매/B2B용 7페이지로 기획
```

- For A, use the fast path and ask only for the product name if absent.
- For B, continue through unresolved questions below.
- For C, default to exactly seven cuts, style H, concise factual copy, and a final specification cut.

## 3. Category

```text
상품 카테고리를 골라주세요.

A. 과일/농산물
B. 식품
C. 뷰티/화장품
D. 패션
E. 생활용품
F. 디지털/가전
G. 반려동물
H. 유아동
I. 건강기능식품
J. 기타/직접 입력
```

Infer and label the likely category when the user selects the fast path. Apply the stricter category when a product spans categories.

## 4. Product and Core Features

```text
상품명과 확인된 핵심 특징을 알려주세요.

A. 상품명만 입력
B. 상품명 + 핵심 특징 1~3개 입력
C. 아직 미정, 확인 필요로 진행
```

Do not convert a visual impression into a factual feature without evidence.

## 5. Main Customer

After the product or category is known, infer likely customers and mark one or two recommendations with a short reason.

```text
주요 고객을 골라주세요.

A. [상품 기준 추천 고객 1] (추천: 이유)
B. [상품 기준 추천 고객 2] (추천: 이유)
C. 가성비를 보는 고객
D. 품질·프리미엄을 보는 고객
E. 선물용 고객
F. 빠른 문제 해결을 원하는 고객
G. 재구매·생활 루틴 고객
H. 직접 입력
I. 추천 가정으로 진행
```

Browse only when the target is trend-sensitive, niche, expensive, regulated, or unfamiliar enough that current evidence would materially improve the decision. Mark inference as inference.

## 6. Optional Sales Channel

Skip this question unless the user names a channel or channel-specific constraints materially change the result.

```text
판매 채널까지 맞출까요?

A. 쿠팡
B. 스마트스토어
C. 자사몰/브랜드몰
D. 광고 랜딩
E. 채널 무관 모바일 상세페이지 (추천)
F. 직접 입력
```

## 7. Style

Recommend one or two options from `style-templates.md` after product, category, and customer are known.

```text
상세페이지 스타일을 골라주세요.

A. 쿠팡 실용 정보형
B. 네이버 브랜드 스토리형
C. 프리미엄 뷰티/감성형
D. 문제해결 인포그래픽형
E. 라이프스타일 사용장면형
F. 선물/패키지 강조형
G. 리뷰·신뢰 근거형
H. 도매용 미니멀 정보형
I. 추천 스타일
```

## 8. Exact Cut Count

```text
상세페이지 컷 수를 골라주세요.

A. 6컷 간단형
B. 12컷 기본형
C. 15컷 설득형
D. 도매용 7컷
E. 추천 가정으로 진행
```

Once selected or approved, preserve the exact count. The wholesale default is exactly seven; the general default is exactly twelve.

## 9. Required Facts

```text
반드시 넣어야 할 검증된 정보가 있나요?

A. 원산지/중량/구성
B. 인증/성분/시험자료
C. 배송/보관/교환
D. 리뷰/가격 혜택
E. 없음, 확인 필요로 표시
F. 직접 입력
```

Request evidence for certifications, reviews, rankings, tests, prices, or numeric claims. Treat missing evidence as `확인 필요`, not permission to invent.

## Fast Path

When only a product name is available:

1. Infer the likely category and customer.
2. Recommend a channel-neutral style and twelve cuts unless wholesale intent or another exact count is stated.
3. State assumptions at the top of the plan.
4. Use placeholders only for legally safe factual fields.
5. Mark output without verified photos and sale facts as `판매용 초안`.
