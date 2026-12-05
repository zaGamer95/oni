---
title: 스팀 업적
section: achieve
eyebrow: 스팀 업적
permalink: /achievements/
description: 산소미포함 Steam 업적 51개 전부. 게임 분류(명령·이니셔티브)와 DLC별로 나누고, 게임 안 진행 화면 기준으로 정확한 달성 조건을 적었습니다.
toc:
  - {id: imperatives, title: "명령 (Imperatives)"}
  - {id: survive, title: "생존·인구"}
  - {id: food, title: "식량"}
  - {id: living, title: "생활·방"}
  - {id: critter, title: "크리터"}
  - {id: explore, title: "탐험"}
  - {id: tech, title: "기술·설비"}
  - {id: so, title: "Spaced Out! 전용"}
  - {id: dlc, title: "다른 DLC"}
  - {id: sources, title: "출처"}
---
{%- assign A = site.data.achievements -%}
{%- assign D = A.dlc_names -%}

> **업적이 안 열리는 판**: 샌드박스 모드를 켰거나 디버그 명령을 쓴 콜로니(콜로니 요약 화면에 빨간 X). 모드는 상관없습니다. 진행 상황은 게임의 **콜로니 요약 (Colony Summary)** 화면에서 업적을 누르면 보입니다.
{: .warn}

<div class="ach-filter" markdown="0">
  <span>DLC 보기</span>
  <button type="button" data-f="all" class="on">전체 51</button>
  <button type="button" data-f="base">기본 33+2</button>
  <button type="button" data-f="so">Spaced Out! 10</button>
  <button type="button" data-f="frosty">Frosty 1</button>
  <button type="button" data-f="bionic">Bionic 2</button>
  <button type="button" data-f="prehistoric">Prehistoric 2</button>
  <button type="button" data-f="aquatic">Aquatic 1</button>
</div>

| 분류 | 기본 게임 | Spaced Out! | Frosty | Bionic | Prehistoric | Aquatic | 합계 |
|---|---|---|---|---|---|---|---|
| 명령 (Imperatives) | 2 | 1 | 1 | | 1 | 1 | 6 |
| 이니셔티브 (Initiatives) | 33 | 9 | | 2 | 1 | | 45 |

<h2 id="imperatives">명령 (Imperatives)</h2>

콜로니의 큰 목표입니다. 게임에선 프린팅팟 화면의 **고유 명령 (Hardwired Imperatives)** 으로 보이고, 하나를 채우면 승리 영상이 나옵니다. DLC 명령은 **특정 시작 행성**에서만 나옵니다.

<div class="ach-list" markdown="0">
{%- for a in A.imperatives -%}{% include ach-card.html a=a D=D %}{%- endfor -%}
</div>

{%- for t in A.themes %}

<h2 id="{{ t.id }}">{% if t.id == "so" or t.id == "dlc" %}{{ t.title }}{% else %}이니셔티브: {{ t.title }}{% endif %}</h2>

<div class="ach-list" markdown="0">
{%- for a in t.items -%}{% include ach-card.html a=a D=D %}{%- endfor -%}
</div>
{%- endfor %}

<h2 id="sources">출처</h2>

- **목록·영문 이름·DLC 묶음**: [Steam 업적 페이지](https://steamcommunity.com/stats/457140/achievements) (2026-12-05 확인, 51개)
- **한글 이름·조건 문구**: 게임 내장 공식 번역 (`strings_preinstalled_ko_klei.po`, 빌드 759457). 게임 안 이름이 Steam 이름과 다른 3개(피라미 찾기 = Better Together, 침대와 목욕 = One Bed One Bath, 미세 조정된 기계 = Tune Up For What?)는 둘 다 적었습니다.
- **세부 조건**: [Oxygen Not Included Wiki: Achievements](https://oxygennotincluded.wiki.gg/wiki/Achievements) (빌드 736649) 와 각 항목 문서
- 수치가 다르면 게임 안 진행 화면이 정답입니다.

<p class="credit">업적 아이콘 © Klei Entertainment · 비공식 팬 가이드</p>

<script>
(function () {
  var bs = document.querySelectorAll('.ach-filter button');
  bs.forEach(function (b) {
    b.addEventListener('click', function () {
      bs.forEach(function (x) { x.classList.toggle('on', x === b); });
      var f = b.dataset.f;
      document.querySelectorAll('.ach').forEach(function (c) {
        c.hidden = !(f === 'all' || c.dataset.dlc === f);
      });
      document.querySelectorAll('.ach-list').forEach(function (l) {
        var any = l.querySelector('.ach:not([hidden])');
        l.hidden = !any;
        var h = l.previousElementSibling; while (h && h.tagName !== 'H2') h = h.previousElementSibling;
        if (h) { h.hidden = !any; var p = h.nextElementSibling; if (p && p.tagName === 'P') p.hidden = !any; }
      });
    });
  });
})();
</script>
