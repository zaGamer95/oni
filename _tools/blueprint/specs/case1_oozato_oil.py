"""Oozato 석유 발전소 (사이클 275 세이브 기준): 유정 B → 석유 정제소 → 석유 발전기, 물은 위 웅덩이 → 물 체.

지형은 W의 사이클 275 세이브(빌드 764961)에서 tools/oni-save 로 뽑은 실제 셀입니다. 눈금 = Oozato 월드 셀 좌표
(전체 클러스터 x = 월드 x + 374). 기호: . 산소, p 오염된 산소, c 이산화탄소, n 천연가스, l 염소, h 수소,
w 물, d 오염된 물, o 원유, E 에탄올, # 심성석(Abyssalite), e 금속 광석, r 그 밖의 암석, = 타일, % 단열 타일, H 사다리.
"""
from bp import BP, C

TER = [
    "wwwwwwww====epppp%.H=hphccpp.hp.=H.",
    "ddddddde==wwepppp%cH.............H.",
    "dddddddedwwwepppp%.Hc......c.....H.",
    "HHHHHHHedwwweee#l%===============HH",
    "dddddddeddwwe####%pHpppppppp.ppppH.",
    "dddddddeddwwe#####eHpppppppppppppHp",
    "dddddddeeeeee######HpppppppppppppHp",
    "dddddddre##########HpppppppppppppHp",
    "HHHHH#######r######HHHHHHHHHHHHHHHH",
    "err########ecc#####H#########ppprHp",
    "rr#####rreereee####HpppppccpccprrHp",
    "#rrrrrrrrrrrrrrr###HpppppppcccrrrHp",
    "peerrrrrrrrrrrrrr##H##########rr#Hp",
    "eeerrrrrrrrrreprrr#H#############HH",
    "rrrrpppppppppppppppHpppp#########Hp",
    "errrpppppppppppppppHpppppp#######Hp",
    "oop=eppppppppppppppHpppppppppppppHp",
    "eerrrppppppppppppppHpppppppppppppHp",
    "rreHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH",
    "ppeppppppppppppppppHpppppppppppppHc",
    "pppppppppppppppppooHpppppppppppppHp",
    "ppppppppppppppooo==HpppppppppppppHp",
    "pppppppppppppper===rpppppppppppppHp",
    "HHH====pHHHHHHrcerrHHHHHHHHHHHHHpHH",
    "opppppppppppppprrrpHpppppppppppppHp",
    "#ooooppppppppppppppHpppppppppppppHp",
    "#####ooopppppppppppHpppppppppppppHp",
    "########oopppppppppHpppppcpppppppHp",
    "##########HHHHHHHHHHHHHHHHHHHHHHpHr",
    "###########roooo=ooooooooooooppppHr",
    "rrr###########===========errrppppHp",
    "rrrrrr##########rrrrrrrrrrrrrcpppHp",
    "rrrrrrrr#########rrrrerepdddddddpHp",
    "reerrrrrrrr########pEEEEEEEEEEo#dHH"
]


FILL = {
    '.': '#1c3329', 'p': '#38381e', 'c': '#2e2e33', 'n': '#4c2a4e', 'l': '#33421c', 'h': '#45203c', ' ': '#07070c',
    'w': C['water'], 'd': C['polluted'], 'o': '#4a2e14', 'E': '#4a3a5a',
    '#': '#6a2f5c', 'e': '#6a5230', 'r': C['rock'],
}
CRUDE, PETRO, NG = '#e04848', '#c9a0ff', '#ff7ad9'
GX, GY = 78, 55                       # 0번 열 = 월드 x 78, 0번 행(맨 위) = 월드 y 55


def X(x):
    return x - GX


def Y(y):
    return GY - y


def terrain(d, skip):
    for j, row in enumerate(TER):
        for i, ch in enumerate(row):
            if (i + GX, GY - j) in skip:
                continue
            if ch in FILL:
                d.fill(i, j, 1, 1, FILL[ch])
            elif ch == '=':
                d.tiles(i, j, 1, 1)
            elif ch == '%':
                d.tiles(i, j, 1, 1, 'ins')
            elif ch == 'H':
                d.ladder(i, j, 1)


def new(d, xl, yb, w, h, icon, label, color, title, planned=False, fs=8):
    """새 건물. xl = 왼쪽 열(월드 x), yb = 맨 아래 행(월드 y)."""
    d.bld(X(xl), Y(yb + h - 1), w, h, icon, label, color=color, planned=planned, title=title, fs=fs)


def old(d, x, y, w, h, icon, label, title=None):
    """지금 있는 건물 (회색). x, y = 세이브의 기준 셀(아래 가운데), 왼쪽 = x - (w-1)//2."""
    left = x - (w - 1) // 2
    d.bld(X(left), Y(y + h - 1), w, h, icon, label, color='#9aa0b8', op=.18, title=title or label, fs=7.5)


def P(*pts):
    return [(X(x), Y(y)) for x, y in pts]


def oil_plant():
    d = BP('case1-oozato-oil', cols=len(TER[0]), rows=len(TER), unit=20, game_x=GX, game_y=GY,
           title='Oozato 석유 발전소 · 유정 B (82, 33) 오른쪽 사다리 사이 빈칸 13×8 (사이클 275 지형)',
           note='유정 1대 기준, 1사이클 = 600초. 물 600 kg → 원유 2,000 kg → 석유 1,000 kg → 1,000 kJ (석유 발전기 500초 가동).\n'
                '전력 소모 약 323 kJ (유정 144 · 정제소 96 · 원유 펌프 48 · 물 체 14 · 펌프 2대 14 · 액체 중단 6) → 순 약 677 kJ = 평균 약 1.1 kW.\n'
                '원유는 유정에서 바닥으로 흘러 지금 있는 원유 웅덩이(타일 바닥 y25, 약 70°C)로 모임 → 펌프 하나로 퍼 올림.\n'
                '물: 위 오염된 물 웅덩이 (약 100 t, 30°C) → 물 체 → 액체 중단 → 유정. 발전기 오염된 물 375 kg/사이클도 같은 물 체로 (모자란 225 kg만 웅덩이에서).\n''자동화: 원유 저장소 신호 → 액체 중단 (차면 유정 물 끊음), NOT 게이트 → 정제소 (차면 몰아서 정제), 스마트 배터리 → 석유 발전기.\n'
                '빈칸 공기 67°C → 발전기·정제소·펌프·물 체·저장소는 금 아말감(과열 +50°C = 125°C)으로. 본진에서 레일로 약 2.4 t.\n'
                '심성석은 건드리지 않음. 파는 칸은 보통 암석·금속 광석 5칸 (노란 점선). y32 사다리 x98~110은 철거.',
           legend_cols=2)
    skip = {(x, 32) for x in range(98, 111)} | {(99, 27), (100, 27)}
    terrain(d, skip)

    # 지금 건물
    old(d, 82, 33, 4, 4, 'Oil_Well', '유정 B', '유정 B (지금, 납, 61°C, 미가동)')
    old(d, 86, 50, 2, 2, 'Liquid_Pump', None, '액체 펌프 (지금, 물탱크 안)')
    for x in (104, 106, 108):
        old(d, x, 53, 2, 2, 'Smart_Battery', None, '스마트 배터리 (지금)')
    old(d, 98, 53, 1, 2, 'Pneumatic_Door', None, '문 (지금)')
    old(d, 110, 53, 1, 2, 'Pneumatic_Door', None, '문 (지금)')

    # 바닥·벽
    d.tiles(X(98), Y(28), 13, 1)                  # 아래층 바닥 y28
    d.tiles(X(98), Y(33), 9, 1)                   # 위층 바닥 y33 (정제소 위)
    d.tiles(X(107), Y(31), 1, 3)                  # 오염된 물 통 왼쪽 벽
    d.tiles(X(110), Y(31), 1, 3)                  # 오른쪽 벽
    d.tiles(X(108), Y(31), 2, 1, 'mesh')          # 통 뚜껑 = 그물 타일 (발전기 받침)
    d.dim(X(98), X(111), Y(28) + 1.5, '13')
    d.vdim(X(111) + .5, Y(36), Y(28), '8')

    # 아래층 y29~32
    new(d, 98, 29, 4, 4, 'Oil_Refinery', '정제소', CRUDE, '석유 정제소 4×4 · 480 W · 원유 10 kg/s → 석유 5 kg/s + 천연가스 90 g/s · 복제체 조작')
    new(d, 102, 29, 2, 3, 'Liquid_Reservoir', '원유', CRUDE, '액체 저장소 2×3 · 원유 5,000 kg 완충')
    new(d, 108, 29, 2, 2, 'Liquid_Pump', None, C['dirty'], '액체 펌프 2×2 · 발전기 오염된 물 통 (240 W)')
    new(d, 107, 32, 3, 4, 'Petroleum_Generator', '석유 발전', PETRO, '석유 발전기 3×4 · +2,000 W · 석유 2 kg/s → CO₂ 0.5 kg/s + 오염된 물 0.75 kg/s')
    # 위층 y34~36
    new(d, 98, 34, 4, 3, 'Water_Sieve', '물 체', C['liquid'], '물 체 4×3 · 120 W · 오염된 물 5 kg/s + 모래 1 kg/s → 물 5 kg/s')
    new(d, 102, 34, 1, 2, 'Liquid_Shutoff', None, C['liquid'], '액체 중단 1×2 · 10 W · 원유 저장소가 차면 유정 물을 끊음')
    new(d, 103, 34, 4, 3, 'Natural_Gas_Generator', '2단계', NG, '2단계: 천연가스 발전기 4×3 · +800 W (순수 천연가스 필요)', planned=True)
    # 원유 펌프 (웅덩이 안)
    new(d, 99, 26, 2, 2, 'Liquid_Pump', None, CRUDE, '액체 펌프 2×2 · 원유 웅덩이 안 (240 W, 10 kg/s)')
    # 물 펌프 (위 웅덩이 바닥)
    new(d, 83, 48, 2, 2, 'Liquid_Pump', None, C['dirty'], '액체 펌프 2×2 · 오염된 물 웅덩이 바닥 (240 W)')

    # 파는 칸 (보통 암석·금속 광석)
    for x, y in ((85, 53), (90, 53), (92, 33), (93, 33), (97, 33)):
        d.fill(X(x), Y(y), 1, 1, '#ffe284', op=.25, dash=True, stroke='#ffe284', layer='over')

    # 파이프
    d.line(P((84, 49), (84, 53), (97, 53), (97, 37), (98, 37), (98, 36)), 'dirty', arrow=True)          # 오염된 물 → 물 체
    d.line(P((101, 35), (102, 35)), 'liquid')                                                         # 물 체 → 액체 중단
    d.line(P((102, 34), (102, 33), (85, 33)), 'liquid', arrow=True)                                   # → 유정 B
    d.line(P((103, 31), (103, 34), (102.6, 34)), C['auto'], w=1.6, dash='4 2')                       # 저장소 신호 → 액체 중단
    d.line(P((100, 26), (101, 26), (101, 28), (102, 28), (102, 29)), CRUDE, arrow=True)                         # 원유 → 저장소
    d.line(P((102, 30), (101, 30)), CRUDE, arrow=True)                                                # 저장소 → 정제소
    d.line(P((100, 32), (106, 32), (107, 32)), PETRO, arrow=True)                                     # 석유 → 발전기
    d.line(P((109, 31), (109, 30)), C['dirty'], dash='3 2', arrow=True)                               # 발전기 오염된 물 → 통
    # 오염된 물 통 → 물 체 (오른쪽 벽·x111 사다리 칸을 따라 올라가 y38에서 웅덩이 줄과 합류)
    d.line(P((109, 29), (111, 29), (111, 38), (98, 38), (98, 37)), 'dirty', arrow=True)
    # 원유 흐름 (유정 → 웅덩이, 파이프 아님)
    d.line(P((85, 33), (88, 31), (91, 28), (95, 26)), CRUDE, dash='2 4', w=2)
    # 전력·자동화
    d.line(P((109, 34), (111, 34), (111, 53), (109, 53)), C['wire'], w=2.5)
    d.line(P((108, 36), (112, 36), (112, 52), (108, 52), (108, 53)), C['auto'], w=1.6, dash='4 2')
    d.text(X(84) + .5, Y(50) + .3, '물 펌프', C['ink'], 8, halo=True)
    d.text(X(99) + 1, Y(25) + .6, '원유 펌프', '#ffd9a0', 8, halo=True)
    d.text(X(88) + .5, Y(30) + .5, '원유가 흘러내림', '#ffd9a0', 8, halo=True)
    d.text(X(108) + 1, Y(28) + .7, '오염된 물 통', C['ink'], 7.5, halo=True)
    d.text(X(106) + .5, Y(53) + .2, '배터리 (지금)', C['ink'], 8, halo=True)

    d.key('icon', '유정 4×4 · 240 W · 물 1 → 원유 3.33 kg/s', 'Oil_Well')
    d.key('icon', '석유 정제소 4×4 · 480 W · 원유 10 → 석유 5 kg/s', 'Oil_Refinery')
    d.key('icon', '석유 발전기 3×4 · +2,000 W · 석유 2 kg/s', 'Petroleum_Generator')
    d.key('icon', '물 체 4×3 · 120 W · 모래 1 kg당 물 5 kg', 'Water_Sieve')
    d.key('icon', '액체 저장소 2×3 · 원유 5 t 완충', 'Liquid_Reservoir')
    d.key('icon', '액체 펌프 2×2 × 3대 · 240 W', 'Liquid_Pump')
    d.key('icon', '2단계: 천연가스 발전기 4×3 · +800 W', 'Natural_Gas_Generator')
    d.key('line', '원유 파이프', CRUDE)
    d.key('line', '석유 파이프', PETRO)
    d.key('line', '오염된 물 파이프 → 물 체', 'dirty')
    d.key('line', '물 파이프 → 유정 B', 'liquid')
    d.key('line', '전도성 와이어 (납) → 배터리', C['wire'])
    d.key('dash', '자동화 (배터리 → 발전기, 저장소 → 액체 중단)', C['auto'])
    d.key('icon', '액체 중단 1×2 · 10 W', 'Liquid_Shutoff')
    d.key('tile', '타일: 바닥 y28·y33, 통 벽', 'tile')
    d.key('tile', '그물 타일 (오염된 물이 통으로)', 'mesh')
    d.key('fill', '심성석 · 건드리지 않음', FILL['#'])
    d.key('fill', '원유 · 오염된 물 · 물', FILL['o'])
    d.key('dim', '치수선 (칸)')
    return d


def build():
    return [oil_plant()]
