---
title: "선순환 고리: 동식물·건물이 서로 먹여 살리는 구조"
nav_title: 선순환 고리
nav_order: 23.1
nav_num: "23-1"
nav_group: ref
nav_parent: sustainability
dlc: spaced-out
permalink: /guide/sustainability/cycles/
description: 동물이 식물을 먹고, 그 동물의 배설물이 다시 식물 비료가 되는 고리. 먹는 것보다 더 나오면 키울수록 남습니다. GCFungus 이슬내리개 영상의 고리, 같은 원리의 동식물 고리, 건물이 낀 고리, 닫히지 않는 고리까지.
---

* 목차
{:toc}

> **선순환 고리 = 한 단계의 출력이 다음 단계의 입력이 되어 한 바퀴 돌아오는 구조.** 동물·식물·건물·복제체 모두 고리의 한 칸이 될 수 있습니다. 고리를 한 바퀴 돌았을 때 남는 게 있으면 크게 늘려도 됩니다. 수치는 공식 위키 (2026-11-28 확인). 툴팁과 다르면 툴팁이 맞습니다.
{: .tip}

{: .ico-grid}
- {% include i.html n="Rhex" %} **이슬내리개 고리** 선사 팩 · 영상
- {% include i.html n="Megafrond" %} **+ 메가프론드** 남는 염소로 식량
- {% include i.html n="Lumb" %} **럼브 고리** 선사 팩 · 전력
- {% include i.html n="Pip" %} **잎람쥐 고리** 기본 게임 · 목재
- {% include i.html n="Ethanol_Distiller" %} **에탄올 발전** 건물 · +1,040 W
- {% include i.html n="Lavatory" %} **화장실 물** 건물 · 물이 늘어남
- {% include i.html n="Electrolyzer" %} **SPOM 전력** 건물 · 산소 + 전력
- {% include i.html n="Puft" %} **헐떡이 산소** 반쯤 닫힘

## 1. 영상의 고리: 이슬내리개 · 다틀 · 레크스

출처: GCFungus, [Plant Tutorial Bites - Dew drippers](https://www.youtube.com/watch?v=q9wVWGMIYk0) (4:06~5:11). 선사 행성 팩 (Prehistoric Planet Pack), **깃털 생물군계 (Feather Biome)** 의 동식물.

<div class="cyc-wrap" markdown="0">{% include cyc/dew_loop.svg %}</div>

{: .ico-grid}
1. {% include i.html n="Rhex" %} **레크스 (Rhex)** 다틀을 잡아먹고 염수 얼음 128 kg
2. {% include i.html n="Dew_Dripper" %} **이슬내리개 (Dew Dripper)** 염수 얼음 10 kg 먹고 2사이클에 하나
3. {% include i.html n="Dewdrip" %} **이슬방울 (Dewdrip)** 다틀이 식물에서 바로 따 먹음
4. {% include i.html n="Dartle" %} **다틀 (Dartle)** 1마리/사이클씩 레크스 먹이

> **왜 선순환인가.** 레크스 1마리가 이슬내리개 12.8그루를 먹이고, 그 그루들이 이슬방울을 6.4개 냅니다. 다틀이 먹는 건 그중 1~3개뿐이라 **나머지는 코사리 (Brackene)** 가 됩니다. 남으니까 레크스를 늘리면 그만큼 다 커집니다.
{: .tip}

{: .ico-grid}
- **−35~5°C** 이슬내리개 생장 온도
- **250 g~2 kg** 기압. 기체 종류는 상관없음
- {% include i.html n="Farm_Tile" %} **재배 타일 뒤집기** O 키로 돌려 천장에 매달기
- {% include i.html n="Auto-Sweeper" %} **자동정리기** 이슬방울 → 다틀, 염수 얼음 → 컨베이어 용기
- {% include i.html n="Critter_Fountain" %} **크리터 파운틴** 남는 코사리로 다틀·레크스 행복
- {% include i.html n="Brine_Ice" %} **얼음이 녹지 않게** 약 −22.5°C 위면 염수로 녹음

<details class="nums" markdown="1">
<summary>레크스 1마리 고리 수치 (영상 vs 위키)</summary>

| 단계 | 수치 | 근거 |
|---|---|---|
| 레크스 → 염수 얼음 | 살아 있는 먹이 1마리/사이클 → **128 kg/사이클** (고기를 주면 64 kg) | 위키 Rhex |
| 염수 얼음 → 이슬내리개 | 그루당 10 kg/사이클 → **12.8그루** | 위키 Dew Dripper |
| 이슬내리개 → 이슬방울 | 길들이면 2사이클에 1개 (야생 8사이클) → **6.4개/사이클** | 위키 Dewdrip |
| 이슬방울 → 다틀 | 다틀 1마리가 **1개/사이클** = 이슬내리개 2그루 | 위키 Dartle, 영상 5:24 |
| 다틀 → 레크스 | 레크스는 다틀 1마리/사이클. 다틀은 800 kcal라 레크스가 남기지 않고 먹는 유일한 먹이 | 위키 Rhex |
| 다틀 수 | 영상: **1.33마리** (크리터 콘도 + 크리터 파운틴 가정). 위키의 "행복하면 3사이클에 알 1개"로 계산하면 약 3마리 | 툴팁으로 확인 |
| 남는 이슬방울 | 6.4 − 다틀 1.33~3 = **3.4~5.1개/사이클** | 계산 |
| 이슬방울 → 코사리 | 식물 분쇄기에서 2개 → 20 kg (물 필요 없음) → **34~51 kg/사이클** = 크리터 파운틴 7~10마리분 (5 kg/회) | 위키 Brackene |
| 다틀 부산물 | 마리당 표백석 10 kg + 염소 기체 10 kg/사이클 (칸 기압 2 kg 미만일 때만) | 위키 Dartle |
| 레크스 부산물 | 털 깎기로 깃털 섬유, 죽으면 질긴 고기 5 kg (스모커로 부드러운 양지머리) | 위키 Rhex |

> **영상 수치 한 곳이 위키와 다름.** 영상 도식은 다틀 1.33마리가 이슬방울을 **2.66개** 먹는다고 했지만, 위키와 영상 자신의 "다틀 1마리당 이슬내리개 2그루"(5:24)로는 **1.33개**입니다. 그래서 영상의 남는 코사리 37.4 kg 대신 약 51 kg. 게임 툴팁으로 확인하세요.
{: .warn}

</details>

<details class="nums" markdown="1">
<summary>레크스 없이 염수 얼음 만들기 (영상 1:45~3:55)</summary>

| 방법 | 수치 | 메모 |
|---|---|---|
| {% include i.html n="Cool_Salt_Slush_Geyser" %} 서늘한 소금 슬러시 분출구 (Cool Salt Slush Geyser) | 평균 1.5 kg/s 염수, −10°C. 영상: 평균 900 kg/사이클 → **이슬내리개 90그루분** | 이미 차가워서 조금만 식히면 됨. 표백석을 지오튜너 (Geotuner) 연료로 쓰면 더 나옴 |
| 염수 얼리기 | 액체 벤트로 차가운 금속 타일 위에 조금씩 떨어뜨림. 액체 압력 센서 80 kg (800 kg 넘으면 고체 타일이 돼서 안 됨, 750 kg 아래면 OK) | 열액체조화기 + 증기 터빈, 파이프 온도 센서 −35°C |
| 냉매 | **초냉각제가 최선.** 초반엔 에탄올·원유·석유. 물 계열은 얼어 버림 | 염수는 약 −22.5°C에서 얼음 |
| 운반 | 컨베이어 레일이 더운 곳을 지나면 녹음 → 단열 타일 속으로, 농장 가까이 | |
| 코사리를 다시 염수로 | 글리너 (Brackwax Gleaner): 코사리 1 kg → 코왁스 90 g + 염수 810 g + 이산화탄소 100 g | 이슬방울 → 코사리 → 염수만으로는 **비료가 모자람** (영상 3:55) |

</details>

## 2. 확장: 남는 염소로 메가프론드

영상엔 없는 **제 설계 아이디어**입니다. 인게임에서 아직 확인하지 않았습니다. 다틀이 내는 염소 기체와 표백석을 **메가프론드 (Megafrond)** 비료로 씁니다. 메가프론드도 깃털 생물군계 식물이고, 온도 구간이 겹칩니다.

<div class="cyc-wrap" markdown="0">{% include cyc/dew_megafrond.svg %}</div>

{: .ico-grid}
- **−30°C 한 방** 염소 액화(−34.6°C) 위, 얼음 녹는 온도 아래
- {% include i.html n="Chlorine" %} **염소 0.5~2 kg** 메가프론드 최소, 이슬내리개·다틀 최대
- {% include i.html n="Megafrond_Grain" %} **낟알이 안 상함** 산소에서만 상함
- {% include i.html n="Atmo_Suit" %} **복제체는 특수복** 염소방 작업

<details class="nums" markdown="1">
<summary>메가프론드 확장 수치</summary>

| 항목 | 수치 | 근거 |
|---|---|---|
| 이슬내리개 12.8그루를 다 먹는 다틀 | **6.4마리** (위키 Rhex의 "꽉 채움" 계산) | 위키 Rhex |
| 염소 기체 | 6.4 × 10 = **64 kg/사이클** (칸 기압 2 kg 미만일 때만 나옴) | 위키 Dartle |
| 표백석 | 6.4 × 10 = 64 kg/사이클. 기압 1.8 kg 아래에서 염소로 승화 | 위키 Bleach Stone |
| 메가프론드 | 길들이면 염소 54 kg/사이클을 공기에서 흡수, 9사이클에 낟알 36개 | 위키 Megafrond |
| 그루 수 | 64 ÷ 54 = **약 1.2그루** | 계산 |
| 식량 | 서리빵 (Frost Bun) 기준 그루당 1,600 kcal/사이클 → 약 1,900 kcal = 복제체 약 2명분 | 위키 Megafrond |
| 온도 | 이슬내리개 −35~5°C, 메가프론드 −45~15°C, 다틀 −40~20°C | 위키 |
| 주의 | 레크스는 다틀을 1마리/사이클만 먹음. 다틀 6.4마리면 알이 남으니 고기로 쓰거나 다틀 목장을 나누기 | |

</details>

## 3. 같은 원리의 다른 고리

### 럼브 · 오바그로 · 이탄 연소기 (선사 팩)

<div class="cyc-wrap" markdown="0">{% include cyc/lumb_loop.svg %}</div>

{: .ico-grid}
- {% include i.html n="Lumb" %} **럼브가 직접 수확** 발 구르기, 복제체 일 없음
- {% include i.html n="Peat_Burner" %} **480 W 상시** 럼브 3마리 = 연소기 1대
- {% include i.html n="Water" %} **물은 거의 순환** +15 kg/사이클만 보충
- {% include i.html n="Blum_Lumb" %} **블럼 럼브면 산소** 1마리 = 복제체 2명분

<details class="nums" markdown="1">
<summary>럼브 고리 수치</summary>

| 항목 | 수치 | 근거 |
|---|---|---|
| 럼브 먹이 | 오바그로 휘그 (Ovagro Fig) 1,300 kcal/사이클 | 위키 Lumb |
| 오바그로 마디 | 덩굴 24개까지 자람 = 럼브 2마리분, 물 90 kg/사이클 (마리당 45 kg) | 위키 Lumb, Ovagro Node |
| 이탄 연소기 | 이탄 600 kg/사이클 → 480 W + 오염된 물 120 kg/사이클 + 이산화탄소 | 위키 Lumb |
| 물 수지 | 들어감 135 kg, 돌아옴 120 kg (물 체로 거름) → **+15 kg/사이클 보충** | 위키 Lumb |
| 블럼 럼브 | 이탄 대신 조류 (Algae). 2마리가 물 90 kg으로 조류 264 kg → 산소 확산기로 산소 240 kg/사이클 | 위키 Lumb |
| 더 좋게 | 꽃가루받이나 비료를 쓰면 물이 남는 고리가 됨 | 위키 Lumb |

</details>

### 잎람쥐 · 수목 나무 (기본 게임)

<div class="cyc-wrap" markdown="0">{% include cyc/pip_arbor.svg %}</div>

{: .ico-grid}
- {% include i.html n="Pip" %} **가지를 먹고 흙** 나무 비료가 그대로 돎
- {% include i.html n="Polluted_Water" %} **오염된 물만 넣기** 70 kg/사이클/그루
- {% include i.html n="Wood" %} **남는 목재** 에탄올 증류기 · 목재 히터

<details class="nums" markdown="1">
<summary>잎람쥐 고리 수치</summary>

| 항목 | 수치 | 근거 |
|---|---|---|
| 수목 나무 (Arbor Tree) | 길들이면 흙 10 kg + 오염된 물 70 kg/사이클, 15~40°C | 위키 Arbor Tree |
| 나무 1그루 | 잎람쥐 12.3마리를 먹임. 외양간 최대 크기면 0.65그루로 충분하고 목재가 약 117 kg/사이클 남음 | 위키 Arbor Tree |
| 잎람쥐 1마리 | 흙으로 나무 2그루 (또는 끼니나무 2그루) 비료 | 위키 Pip |
| 덤 | 잎람쥐가 씨앗을 자연 타일에 심고, 나무 씨앗도 떨어뜨림 | 위키 Pip |

</details>

### 시콰인 · 클램펌 · 어람쥐 (수중 행성 팩)

<div class="cyc-wrap" markdown="0">{% include cyc/seaquine_loop.svg %}</div>

{: .ico-grid}
- {% include i.html n="Clampum" %} **모래로 진주** 클램펌 1그루 = 시콰인 2마리 먹이
- {% include i.html n="Caviar" %} **캐비아 사기 +3** 1회 200 g, 시콰인 2마리면 약 20회/사이클
- {% include i.html n="Merpip" %} **고리를 닫는 칸** 어람쥐가 캐비아를 코퀴나로 → 쇄석기로 모래
- {% include i.html n="Slime" %} **는지렁이는 물속이라 괜찮음** 시콰인이 마리당 12 kg/사이클 누지만, 잠겨 있으면 오염된 산소를 못 뿜음

<details class="nums" markdown="1">
<summary>시콰인 고리 수치</summary>

| 단계 | 수치 | 근거 |
|---|---|---|
| 클램펌 (Clampum) | {% include i.html n="Wide_Hydroponic_Farm" %} 넓은 수경 농장 (Wide Hydroponic Farm)에만, 3×3 전부 액체에 잠김, 25~45°C. 모래 35 kg/사이클, 8사이클에 진주 50 kg → **6.25 kg/사이클** | 위키 Clampum |
| 클램펌 수확 | 2단계: 껍데기 열기(농부 스킬 복제체 또는 쑤심딱지 (Pokeshell)) → 진주 줍기(아무나) | 위키 Clampum |
| 시콰인 (Seaquine) | 진주 3.1 kg/사이클 → 는지렁이 12 kg/사이클. 0~60°C, 마리당 8칸 | 위키 Seaquine |
| 착유 | 수생 착유 스테이션 (Aquatic Milking Station): 1회 오볼린 100 kg. 행복·길듦·번식 75% 이상일 때만, 하면 번식 −50%. 크리터 사육 II + 기초 수영 스킬 필요 | 위키 Seaquine, 게임 문구 |
| 착유 간격 | 치장하면 번식 100%까지 6사이클 → 50% 채우는 데 3사이클 → **마리당 약 33 kg/사이클** | 계산, 툴팁으로 확인 |
| 글리너 (Gleaner) | 오볼린 1 kg/s → 캐비아 90 g + 뮤신 810 g + 이산화탄소 100 g, 480 W. 66 kg은 1분 남짓 | 위키 Gleaner |
| 캐비아 | 식탁에 넣으면 1회 200 g, 사기 +3·스트레스 −10%/사이클 (식탁용 소금과 같이 쓰면 +4) | 위키 Caviar |
| 어람쥐 (Merpip) | 캐비아 1 kg/사이클 → 코퀴나 20 kg/사이클. 잎람쥐에게 캐비아를 먹이면 어람쥐로 바뀜 (되돌릴 수 없음) | 위키 Pip |
| 쇄석기 | 코퀴나 100 kg → 모래 100 kg | 위키 Rock Crusher |
| 수지 | 캐비아 5.9 kg − 어람쥐 1.75 kg = **4.1 kg 남음 ≈ 20회** (9명 하루 1~2끼) | 계산 |
| 남는 것 | 뮤신 53 kg (미생물 걸죽기·식물 분쇄기에서 물 대신), 는지렁이 24 kg, 이산화탄소 6.6 kg | 위키 Mucin |
| 는지렁이 | 액체에 잠기면 오염된 산소를 안 뿜음 (기체 1.8 kg/칸 이상이어도 안 뿜음). 물속에 쌓아 두면 됨. 꺼낼 땐 조류 추출기 (Algae Distiller): 600 g/s → 조류 200 g + 오염된 물 400 g. 시콰인 똥에 세균이 있는지는 위키에 없음 (헐떡이 똥은 세균 없음) | 위키 Slime |
| 다른 길 | 다이아몬드 프레스 (Diamond Press): 코퀴나 40 kg + 라드볼트 200개 → 진주 20 kg. 클램펌 없이 어람쥐 → 진주 | 위키 Coquina |

</details>

> **W 판엔 아직 못 씀.** 사이클 191 세이브에 시콰인·클램펌이 하나도 없고 진주 1개만 있습니다. 둘 다 **암초 생물군계 (Reef Biome)**에서 나와서, 그 바이옴이 있는 소행성이 있어야 시작할 수 있어요. 는지렁이는 수조 바닥에 잠긴 채로 두면 문제없습니다. 모래는 쇄석기로 아무 돌에서나 나오니, 실제 이득은 **캐비아 사기 +3**입니다.
{: .warn}

## 4. 건물이 낀 고리

건물도 고리의 한 칸입니다. 건물은 전력을 먹으니 **전력까지 셈해서 남아야** 선순환입니다.

### 수목 나무 에탄올 발전 (기본 게임)

<div class="cyc-wrap" markdown="0">{% include cyc/ethanol_loop.svg %}</div>

{: .ico-grid}
- {% include i.html n="Petroleum_Generator" %} **순 +1,040 W** 증류기 1대당 +260 W
- {% include i.html n="Arbor_Tree" %} **나무 7.2그루** 증류기 1대에 1.8그루
- {% include i.html n="Lavatory" %} **화장실 8회분 보충** 오염된 물 54 kg
- {% include i.html n="Compost" %} **흙은 퇴비 1.2개** 오염된 흙은 많이 남음

<details class="nums" markdown="1">
<summary>에탄올 고리 수치 (석유 발전기 1대)</summary>

| 단계 | 수치 | 근거 |
|---|---|---|
| 석유 발전기 | 에탄올 2 kg/s → **2,000 W**, 오염된 물 750 g/s (450 kg/사이클), 이산화탄소 500 g/s | 위키 Petroleum Generator |
| 에탄올 증류기 ×4 | 대당 목재 1 kg/s → 에탄올 500 g/s + 오염된 흙 333 g/s + 이산화탄소 167 g/s, **240 W** | 위키 Ethanol Distiller |
| 수목 나무 | 길들이면 목재 333 kg/사이클 (복제체 수확) → 증류기 1대에 1.8그루, 4대에 **7.2그루** | 위키 Arbor Tree |
| 나무 비료 | 그루당 흙 10 kg + 오염된 물 70 kg → 7.2그루에 흙 72 kg + 오염된 물 504 kg | 위키 Arbor Tree |
| 오염된 물 수지 | 발전기 450 kg − 나무 504 kg = **−54 kg/사이클** → 화장실 오염된 물로 보충 (1회 11.7 kg) | 계산 |
| 흙 수지 | 증류기 오염된 흙 800 kg/사이클 → 퇴비 1.2개(개당 60 kg/사이클)로 72 kg만 흙으로. 나머지 약 730 kg은 남음 | 위키 Compost |
| 전력 수지 | 2,000 − 4 × 240 = **+1,040 W** (전력제어스테이션 (Power Control Station) 튠업이면 +2,040 W) | 위키 Ethanol Distiller |
| 남는 것 | 이산화탄소 약 700 kg/사이클 → 미끌이 35마리분 또는 탄소 스키머 | 위키 Slickster |

</details>

### 화장실 · 물 체 물 고리 (복제체가 한 칸)

<div class="cyc-wrap" markdown="0">{% include cyc/toilet_loop.svg %}</div>

> **화장실은 넣은 물보다 많이 냅니다.** 물 5 kg → 오염된 물 11.7 kg. 물 체로 거르면 1회에 물이 6.7 kg씩 늘어납니다. 복제체 8명이면 사이클당 약 54 kg. 위 에탄올 고리의 부족분과 같은 양입니다.
{: .tip}

<details class="nums" markdown="1">
<summary>화장실 고리 수치</summary>

| 단계 | 수치 | 근거 |
|---|---|---|
| 화장실 (Lavatory) | 1회 물 5 kg → 오염된 물 11.7 kg (37°C) | 위키 Lavatory |
| 물 체 (Water Sieve) | 오염된 물 5 kg/s + 모래 1 kg/s → 물 5 kg/s + 오염된 흙 200 g/s, 120 W | 위키 Water Sieve |
| 1회 수지 | 물 +6.7 kg, 모래 −2.3 kg, 오염된 흙 +0.5 kg | 계산 |
| 주의 | 오염된 물에 식중독 세균. 물 체를 거치면 세균은 그대로 → 염소방이나 고온으로 소독 | 위키 Lavatory |

</details>

### 전해조 · 수소 발전기 (SPOM)

<div class="cyc-wrap" markdown="0">{% include cyc/spom_loop.svg %}</div>

전해조가 만든 수소로 수소 발전기를 돌려, 전해조와 펌프 전력을 스스로 댑니다. 물은 밖에서 넣어야 하니 **전력만 닫힌 고리**. 설계는 [발전소]({{ '/guide/core-base/power/' | relative_url }})와 [SPOM 설계]({{ '/guide/sustainability/' | relative_url }}#산소-spom) 참고.

<details class="nums" markdown="1">
<summary>SPOM 수치 (전해조 1대)</summary>

| 단계 | 수치 | 근거 |
|---|---|---|
| 전해조 | 물 1 kg/s → 산소 888 g/s + 수소 112 g/s, 120 W, 70°C | 위키 Electrolyzer |
| 수소 발전기 | 수소 100 g/s → 800 W → 112 g/s면 896 W | 위키 Hydrogen Generator |
| 순 전력 | 물 1 kg/s당 **+280~740 W** (펌프 수에 따라) | 위키 Hydrogen Generator |
| 산소 | 888 g/s = 복제체 약 8.9명분 | 위키 Electrolyzer |
| 물 | 복제체 1명분 산소에 물 67.5 kg/사이클 | 위키 Electrolyzer |

</details>

### 헐떡이 · 조류 추출기 (반쯤 닫힘)

<div class="cyc-wrap" markdown="0">{% include cyc/puft_loop.svg %}</div>

오염된 물이 기체로 날아가며 생기는 오염된 산소를 헐떡이 (Puft)가 먹고 는지렁이 (Slime)를 냅니다. 조류 추출기가 다시 오염된 물을 돌려주지만 **양이 모자라** 음눈 (Morb) 같은 다른 오염된 산소가 필요합니다. 생활구역 오염된 산소 청소 + 산소 약간.

<details class="nums" markdown="1">
<summary>헐떡이 고리 수치</summary>

| 단계 | 수치 | 근거 |
|---|---|---|
| 헐떡이 | 오염된 산소를 마시고 95%를 는지렁이로. 7.5마리 ≈ 오염된 산소 375 kg → 는지렁이 360 kg/사이클 | 위키 Puft, Algae Distiller |
| 조류 추출기 | 는지렁이 600 g/s → 조류 200 g/s + 오염된 물 400 g/s. 360 kg이면 조류 120 kg + 오염된 물 240 kg | 위키 Algae Distiller |
| 조류 → 산소 | 산소 확산기로 산소 110 kg (조류 테라리움이면 160 kg, 테라리움 7개) | 위키 Algae Distiller |
| 모자람 | 오염된 물 240 kg이 다 날아가도 375 kg에 135 kg 모자람. 헐떡이 1마리당 음눈 약 4.2마리 | 위키 Puft |
| 주의 | 오염된 물이 날아가는 속도가 느려 넓은 수면이 필요 | 위키 Puft |

</details>

## 5. 고리 한눈에

{: .ico-grid}
- **닫힘** 한 바퀴 돌고 남음
- **반쯤** 하나를 밖에서 계속 넣음
- **안 닫힘** 고리처럼 보여도 줄어듦

| 고리 | DLC | 판정 | 남는 것 | 밖에서 넣는 것 | 더 보기 |
|---|---|---|---|---|---|
| {% include i.html n="Rhex" %} 이슬내리개 · 다틀 · 레크스 | 선사 | 닫힘 | 코사리, 표백석, 염소, 깃털 섬유 | 처음 염수 얼음 조금 | 1장 |
| {% include i.html n="Megafrond" %} + 메가프론드 | 선사 | 닫힘 (미검증) | 식량 (낟알) | 없음 | 2장 |
| {% include i.html n="Ethanol_Distiller" %} 수목 나무 에탄올 발전 | 기본 | 닫힘 | 전력 +1,040 W, 오염된 흙, 이산화탄소 | 오염된 물 54 kg (화장실) | 4장 |
| {% include i.html n="Lavatory" %} 화장실 · 물 체 | 기본 | 닫힘 | 물 +6.7 kg/회 | 모래 | 4장 |
| {% include i.html n="Seaquine" %} 시콰인 · 클램펌 · 어람쥐 | 수중 | 닫힘 (는지렁이는 물속에 둠) | 캐비아 (사기 +3), 뮤신, 는지렁이 | 없음 (처음 모래 조금) | 3장 |
| {% include i.html n="Pip" %} 잎람쥐 · 수목 나무 | 기본 | 반쯤 | 목재 | 오염된 물 70 kg/그루 | 3장 |
| {% include i.html n="Pip" %} 잎람쥐 · 끼니나무 | 기본 | 반쯤 | 식량 | 없음 (잎람쥐 1마리 = 끼니나무 2그루 흙). 잎람쥐 먹이는 따로 | 위키 Pip |
| {% include i.html n="Lumb" %} 럼브 · 오바그로 · 이탄 연소기 | 선사 | 반쯤 | 전력 480 W (또는 산소) | 물 15 kg/사이클 | 3장 |
| {% include i.html n="Electrolyzer" %} 전해조 · 수소 발전기 | 기본 | 반쯤 (전력만) | 산소, 전력 | 물 1 kg/s | 4장 |
| {% include i.html n="Puft" %} 헐떡이 · 조류 추출기 | 기본 | 반쯤 | 산소 약간 | 오염된 산소 135 kg | 4장 |
| {% include i.html n="Beakon" %} 스타나클 · 비콘 · 연통산호 | 수중 | 반쯤 | 산소 | 코퀴나 또는 인광석, 소금물 | [사례 1-2]({{ '/guide/case/terrania-1/persephazon/cycle-160/' | relative_url }}) |
| {% include i.html n="Gassy_Moo" %} 가스질 음메 · 가스풀 | 기본 | 반쯤 | 천연가스 10 kg, 코사리 50 kg/사이클 | 액체 염소 500 g/그루, 빛 | 다틀 염소를 −34.6°C 아래로 식히면 이어짐 |
| {% include i.html n="Fertilizer_Synthesizer" %} 비료 합성기 + 잎람쥐·기끌이·화장실 | 기본 | 반쯤 | 비료 72 kg, 천연가스 → 88 W | 잎람쥐 2마리(흙), 기끌이 1.6마리(인광석), 화장실 2회 | 위키 Fertilizer Synthesizer |
| {% include i.html n="Spigot_Seal" %} 스피곳물범 → 에탄올 → 플룸 스쿼시 | 서리 | 반쯤 | 식량, 수지 (Tallow) | 봉봉나무 꿀(눈 100 kg/그루) | 물범 1마리 에탄올 40 kg/사이클 |
| {% include i.html n="Glossy_Drecko" %} 번질한 기끌이 · 끼니나무 | 기본 | 안 닫힘 | 플라스틱, 인광석 | 흙 | [기끌이 목장]({{ '/guide/case/terrania-1/drecko-ranch/' | relative_url }}) |
| {% include i.html n="Slickster" %} 미끌이 → 원유 → 석유 발전기 | 기본 | 안 닫힘 (6%) | — | 석유 대부분 | 발전기 이산화탄소 → 미끌이 15마리 → 연료 약 1/16만 돌아옴 |
| {% include i.html n="Squeaky_Puft" %} 찍찍거리는 헐떡이 ↔ 표백석 | 기본 | 안 닫힘 | 표백석 (지오튜너 연료) | 염소 | 염소 → 표백석 95%, 표백석은 다시 염소로 승화 |

> **W 판에 쓰려면.** 선사 팩 고리는 클러스터에 **깃털 생물군계**나 럼브가 있어야 씨앗·알을 얻습니다. Terrania에 있는지는 아직 확인 안 함. 기본 게임 고리(에탄올·화장실·SPOM)는 바로 쓸 수 있고, W의 8명 화장실이 에탄올 고리 부족분을 딱 채웁니다.
{: .tip}
