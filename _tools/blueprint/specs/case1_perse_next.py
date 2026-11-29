"""Persephazon 본진 다음 개발 (사이클 191 세이브 기준): 천연가스 발전실, 지오튜너, 치우개 거치대.

지형은 W의 사이클 191 세이브(빌드 764025)에서 tools/oni-save 로 뽑은 실제 셀입니다. 눈금 = 게임 셀 좌표.
기호: . 산소, p 오염된 산소, c 이산화탄소, n 천연가스, l 염소, h 수소, ' ' 진공,
w 물, d 오염된 물, N 핵폐기물, # 심성석(Abyssalite), X 중성자물질, m 는지렁이 곰팡이(Slime), A 조류,
Q 표백석, e 금속 광석, z 인회석, r 그 밖의 암석, = 타일, % 단열 타일, ~ 메시·통기 타일, H 사다리.
"""
from bp import BP, C

POWER = [
    "r%pHHplpppppppppppppppppcp=www=rHrrr#########..",
    "r%pHHpplppppppppppcppcpcpc=%w%=rHrrrrr########e",
    "r%%%%%%%%%%%%%%%%%%%%%%%%%%%%%rrHrrrrrrmmA#####",
    ".....p.............p........p.ppHrrrmerpprmmrer",
    "..............p...............p.Hrrrmennnmre...",
    "................................H.AmAennnme....",
    "................................H.Ammnnnnrr....",
    "HH.H.==========================.H.AAnnnnnnepHHH",
    "drrH............................H.mAnnnnnne....",
    "rrrH............................H..mnnnnnne....",
    "rrAH......................p.....H..mXXXXnr.....",
    "mAAH............................H..mmmerrr.m..m",
    "#..H.================###=======.H..HHHHHHHHHHHH",
    "#..H..................##rAp.....H.....c..c..H..",
    "#rrH..................###A.pcppcHcppcpcpc.p.H..",
    "#rrH..................###AccccccHccccccpcr..H..",
    "#rrH...................##mwwwwwwHmmmmAArrrc....",
    "#rrH.HHHHHHHHHHHHHHHHHH##eHHHHHwHmAmAAmmrrrrrcl",
    "#rrH...................##zwwwwwwHAAmmAmrrrpwpcl",
    "#rrHp.p..p..p...p.ppp..##zwwwwwwHwwpArrrccw===="
]
LAB = [
    "rrrHlllllllllllllllllllXXX",
    "rrrHlllllllllllllllllllXXX",
    "lllHpllllllllllllllcclXXXX",
    "lccHclccllcclccllccccccXXX",
    "HHHHcHHHHHHHHHHHHHcccccXXX",
    "rrrHcccccccccccccccccccXXX",
    "rrrHcccccccccccccccclclXXX",
    "rrrHcccccccccccccczz rQXXX",
    "rrrHNcccccccccccccwlcrrXXX",
    "reee==================zXXX",
    "eeeeeeeeeeerrrrcccczzzXXXX",
    "eeeeeeeerrzzerrrczzzzzzXXX",
    "reeeeeepprrreezzzezzz##XXX"
]
SWEEP = [
    ".HH..............c............H.c..",
    ".HH==ee===============eeeee==.H.===",
    ".HH.........................=.Hc=..",
    ".HH.........................=.H.=..",
    "cHH...........................H....",
    ".HH...........................H....",
    ".HH=====~==============~=====.H.===",
    ".HH.....c.....................H....",
    ".HH...........................H...."
]

TANK = [
    "...=.H............p.......",
    ".....H....................",
    ".c...H....................",
    "====.H.==eBB====c=========",
    "..c..H.=.BBBBBc.==pppppppp",
    ".....H.=rBBBBBBBB=pppppppp",
    "====.H.=BBBBBBBBB=pppppppp",
    ".....H.=BBBBBBBBB=pppppppp",
    ".....H.=HBBBBBBBB=========",
    "====.H.=HBBBBBBBB=...p....",
    ".....H.=HBBBBBBBB=........",
    ".....Hc=HBBBBBBBB=........",
    "c....H.=HBBBBBe=e=..p.....",
    "=e==.H.===================",
    ".....H.=..................",
    ".....H.=.......=..........",
    ".....H....................",
    ".....H.c..................",
    "ee==.H.===================",
    "...=.Hc=.................."
]

FILL = {
    '.': '#1c3329', 'p': '#38381e', 'c': '#2e2e33', 'n': '#4c2a4e', 'l': '#33421c', 'h': '#45203c', ' ': '#07070c',
    'w': C['water'], 'B': C['brine'], 'd': C['polluted'], 'N': '#4f7a1a',
    '#': '#6a2f5c', 'X': '#1a1a1a', 'm': '#4d5a24', 'A': '#2a5a3e', 'Q': '#8d93a3', 'e': '#6a5230',
    'z': '#5b4a5e', 'r': C['rock'],
}


def terrain(d, rows, skip=()):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if (i, j) in skip:
                continue
            if ch in FILL:
                d.fill(i, j, 1, 1, FILL[ch])
            elif ch == '=':
                d.tiles(i, j, 1, 1)
            elif ch == '%':
                d.tiles(i, j, 1, 1, 'ins')
            elif ch == '~':
                d.tiles(i, j, 1, 1, 'airflow')
            elif ch == 'H':
                d.ladder(i, j, 1)


def old(d, gx, gy, x, y, w, h, icon, label, title=None):
    """지금 있는 건물 (회색). x, y = 게임 좌표 기준 셀(아래 가운데), 왼쪽 = x - (w-1)//2."""
    left = x - (w - 1) // 2
    d.bld(left - gx, gy - (y + h - 1), w, h, icon, label, color='#9aa0b8', op=.18, title=title or label, fs=7.5)


def gas_keys(d):
    d.key('fill', '산소 · 오염된 산소 · 이산화탄소 (지금 기체)', FILL['.'])
    d.key('fill', '천연가스 (분출구 방, 최대 5 kg/칸에서 멈춤)', FILL['n'])
    d.key('fill', '조류 (파도 됨) · 는지렁이 곰팡이 (파지 않음: 는지렁이허파 세균)', FILL['A'])
    d.key('fill', '심성석 (Abyssalite) · 건드리지 않음', FILL['#'])


def power():
    gx, gy = 72, 99            # 0번 열 = 게임 x 72, 0번 행 = 게임 y 99
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-ng-power', cols=len(POWER[0]), rows=len(POWER), unit=19, game_x=gx, game_y=gy,
           title='① 천연가스 발전실 · 공업실 서쪽 빈칸 + 아래 오염된 물 집수조 (② 증기실은 나중, 점선)',
           note='천연가스 분출구 (110, 90): 분출 365 g/s · 916초 중 49% · 활동 179사이클 중 64% → 평균 113 g/s (사이클 191 세이브).\n'
                '발전기 2대 = 180 g/s 소비 → 평균 63% 가동 ≈ 1,000 W. 분출구 방 29칸 × 5 kg = 145 kg가 완충 (쉬는 468초 버팀).\n'
                '휴면 약 65사이클 동안은 가스가 없음 → 지금 석탄 발전기는 스마트 배터리에 물려 예비로 둠.\n'
                '오염된 물: 발전기 오른쪽 둘째 칸에서 바닥으로 떨어짐 → 메시 타일 → 집수조 6×3 (약 18 t, 평균 51 kg/사이클 → 약 350사이클).\n'
                '이산화탄소 28 g/s 평균: 기체 파이프로 위 탄소 스키머 방 (83, 98)으로.',
           legend_cols=2)
    # 집수조 자리 셀은 새 타일로 덮으니 지형 생략
    terrain(d, POWER)
    # 지금 건물
    old(d, gx, gy, 86, 88, 2, 2, 'Kiln', '가마')
    old(d, gx, gy, 88, 88, 2, 2, 'Kiln', '가마')
    old(d, gx, gy, 91, 88, 3, 3, 'Coal_Generator', '석탄')
    old(d, gx, gy, 94, 88, 3, 3, 'Coal_Generator', '석탄')
    old(d, gx, gy, 96, 88, 2, 2, 'Smart_Battery', None, '스마트 배터리')
    old(d, gx, gy, 99, 88, 1, 2, 'Oxygen_Diffuser', None, '산소 확산기')
    old(d, gx, gy, 101, 88, 3, 4, 'Metal_Refinery', '제련소')
    old(d, gx, gy, 79, 98, 3, 3, 'Coal_Generator', '석탄')
    old(d, gx, gy, 81, 98, 2, 2, 'Smart_Battery', None, '스마트 배터리')
    old(d, gx, gy, 83, 98, 2, 2, 'Carbon_Skimmer', '스키머')
    old(d, gx, gy, 88, 98, 3, 3, 'Coal_Generator', '석탄')
    for x in (92, 93, 94, 95):
        old(d, gx, gy, x, 98, 1, 2, 'Atmo_Suit_Dock', None, '환경 특수복 거치대')
    old(d, gx, gy, 98, 83, 2, 2, 'Liquid_Pump', None, '액체 펌프 (지금)')
    d.icon(X(108), Y(89), 4, 1, 'Natural_Gas_Geyser', title='천연가스 분출구 (110, 90)')
    d.text(X(110), Y(88) + .75, '분출구', '#ffb3ff', 8.5, halo=True)

    # ② 나중 증기실 (점선)
    d.room(X(86), Y(91), 17, 4, '② 나중: 증기실 (공업실 동쪽)', 'cool', dims='w', dashed=True,
           dim_w_at=Y(86) + .5, size_in_label=True)
    for k, x in enumerate((86, 91, 96)):
        d.bld(X(x), Y(95), 5, 3, 'Steam_Turbine', '터빈 %d' % (k + 1), color=C['cold'], planned=True, fs=8)
    d.dim(X(86), X(101), Y(96) + .5)

    # ① 새 건물
    d.tiles(X(85), Y(91), 1, 4, 'ins')                       # 증기실과 나누는 단열 벽
    d.room(X(77), Y(90), 8, 3, None, 'mech', dims='w', dim_w_at=Y(91) + .5)
    d.bld(X(77), Y(90), 4, 3, 'Natural_Gas_Generator', '발전기 A', color='#f4a442', fs=8)
    d.bld(X(81), Y(90), 4, 3, 'Natural_Gas_Generator', '발전기 B', color='#f4a442', fs=8)
    d.tiles(X(79), Y(87), 1, 1, 'mesh')
    d.tiles(X(83), Y(87), 1, 1, 'mesh')
    # 집수조: 바닥 y83, 벽 x77·x84, 안쪽 x78~83 y84~86
    d.tiles(X(77), Y(83), 8, 1, 'ins')
    d.tiles(X(77), Y(86), 1, 3, 'ins')
    d.tiles(X(84), Y(86), 1, 3, 'ins')
    d.room(X(78), Y(86), 6, 3, '집수조', 'water', dims='wh', dim_w_at=Y(83) + .5, label_at='mid', fill=C['polluted'])
    for x in (79, 83):
        d.line([(X(x), Y(88)), (X(x), Y(85))], 'dirty', arrow=True, dash='3 2')
    # 분출구 방 펌프 + 파이프
    d.bld(X(110), Y(92), 2, 2, 'Gas_Pump', None, color='#ff7ad9', title='기체 펌프 2×2 (분출구 방 안, 240 W)')
    d.tiles(X(106), Y(92), 2, 1, 'ins')                     # 조류 2칸을 파고 단열 타일로 다시 막음 (파이프는 타일 속으로)
    d.line([(X(110), Y(92)), (X(79), Y(92)), (X(79), Y(90))], 'gas', arrow=True)
    d.line([(X(82), Y(92)), (X(82), Y(90))], 'gas', arrow=True)
    d.line([(X(78), Y(89)), (X(78), Y(98)), (X(86), Y(98))], 'co2', arrow=True, dash='5 3')
    d.bld(X(86), Y(98), 1, 1, 'Gas_Vent', None, color='#9b9b9b', title='기체 배출구 (이산화탄소 → 탄소 스키머)')
    d.text(X(108) + .5, Y(93) + .2, '파기 2칸', '#ffe284', 8, halo=True)

    d.key('icon', '천연가스 발전기 4×3 · 800 W · 금속 광석 800 kg → 금아말감으로 (과열 125°C)', 'Natural_Gas_Generator')
    d.key('icon', '기체 펌프 2×2 · 240 W · 분출구 방 안', 'Gas_Pump')
    d.key('line', '천연가스 파이프 (천장 타일 줄 속, 약 32칸)', 'gas')
    d.key('dash', '이산화탄소 파이프 → 탄소 스키머 방 배출구', 'co2')
    d.key('tile', '메시 타일 2칸: 오염된 물이 아래 집수조로', 'mesh')
    d.key('tile', '단열 타일: 집수조 바닥·벽, 증기실 경계, 파낸 조류 2칸 막기', 'ins')
    d.key('icon', '② 나중: 증기 터빈 5×3 × 3 (정제 금속 800 kg + 개스킷 4 = 플라스틱 200 kg 씩)', 'Steam_Turbine')
    d.key('room', '② 증기실 후보 (점선)', 'cool')
    gas_keys(d)
    d.key('dim', '치수선 (칸)')
    return d


def geotuner():
    gx, gy = 133, 86
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-geotuner', cols=len(LAB[0]), rows=len(LAB), unit=24, game_x=gx, game_y=gy,
           title='③ 지오튜너 · 재료 연구 터미널 방 (x 137~155, y 78~81) 빈칸 4×3',
           note='대상: SPOM 아래 서늘한 증기 벤트 (146, 93) · 평균 1,699 g/s. 지오튜너 1대 = 출력 +20% (+340 g/s ≈ 물 +204 kg/사이클), 증기 +20°C.\n'
                '재료 = 표백석 (Bleach Stone), 심성석 아님. 조율 1회 50 kg, 분출 600초 분량 → 이 벤트는 약 3사이클마다 1회 = 16 kg/사이클.\n'
                '표백석: 바닥 436 kg (102, 99) + 흩어진 것 약 450 kg + 이 방 동쪽 자연 표백석 칸 등 약 3.7 t → 1대로 약 270사이클.\n'
                '조건: 방이 연구소(Laboratory)로 잡혀야 함 (방 오버레이로 확인) · 현장 연구 스킬 (양자역학싫어요, 감자) · 120 W는 분출 중에만.',
           legend_cols=1)
    terrain(d, LAB)
    old(d, gx, gy, 139, 78, 5, 3, 'Materials_Study_Terminal', '재료 연구 터미널')
    old(d, gx, gy, 142, 78, 2, 2, 'Smart_Battery', None, '스마트 배터리')
    old(d, gx, gy, 145, 78, 3, 3, 'Coal_Generator', '석탄')
    for (x, y) in ((153, 78), (151, 80), (152, 80), (154, 80), (155, 80)):
        old(d, gx, gy, x, y, 1, 1, 'Flower_Pot', None, '화분')
    old(d, gx, gy, 153, 81, 1, 2, 'Radbolt_Generator', None, '래드볼트 생성기')
    d.room(X(147), Y(80), 4, 3, None, 'research', dims='wh', dim_w_at=Y(81) + .5)
    d.bld(X(147), Y(80), 4, 3, 'Geotuner', '지오튜너', color='#d38be0', fs=9)
    d.room(X(137), Y(81), 19, 4, None, 'research', dims='w', dashed=True, dim_w_at=Y(77) + .5)
    d.text(X(137) + .2, Y(81) + .8, '연구소 후보 19×4', '#d38be0', 10, anchor='start', halo=True)
    d.key('icon', '지오튜너 4×3 · 정제 금속 400 kg (구리 7.3 t 있음) · 120 W · 열 4.5 kDTU/s', 'Geotuner')
    d.key('icon', '표백석 50 kg/회 · 복제체가 이 방으로 배달', 'Bleach_Stone')
    d.key('fill', '이산화탄소 (방 안) · 위쪽은 염소: 복제체는 숨 참고 일함 (짧은 작업)', FILL['c'])
    d.key('fill', '표백석 자연 칸 (동쪽 끝)', FILL['Q'])
    d.key('dim', '치수선 (칸)')
    return d


def sweepy():
    gx, gy = 74, 118
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-sweepy', cols=len(SWEEP[0]), rows=len(SWEEP), unit=22, game_x=gx, game_y=gy,
           title='④ 치우개의 거치대 · 포드 옆 작업실 빈칸 2×2 (같은 바닥 x 77~103을 청소)',
           note='치우개 (Sweepy): 바닥의 고체·액체를 줍고 거치대에 모음 (한 번에 500 kg). 사다리는 못 탐 → 이 바닥 한 줄만 맡음.\n'
                '포드 방·작업실 바닥이 늘 깨끗 = 장식 감소 없음. 다른 층에도 쓰려면 층마다 거치대 하나.',
           legend_cols=2)
    terrain(d, SWEEP)
    for y in (113, 115):
        d.door(X(77), Y(y + 1))
        d.door(X(92), Y(y + 1))
    d.door(X(102), Y(114))
    old(d, gx, gy, 79, 113, 3, 3, 'Super_Computer', '슈퍼컴')
    old(d, gx, gy, 81, 113, 2, 2, 'Smart_Battery', None, '스마트 배터리')
    old(d, gx, gy, 84, 113, 3, 3, 'Printing_Pod', '포드')
    old(d, gx, gy, 87, 113, 2, 2, 'Research_Station', None, '연구소')
    old(d, gx, gy, 91, 113, 1, 2, 'Oxygen_Diffuser', None, '산소 확산기')
    old(d, gx, gy, 93, 113, 2, 2, 'Gas_Pump', None, '기체 펌프')
    old(d, gx, gy, 95, 113, 1, 2, 'Oxygen_Diffuser', None, '산소 확산기')
    old(d, gx, gy, 99, 113, 4, 3, None, '특수복 제작기')
    d.room(X(78), Y(116), 14, 4, '포드 방', 'research', dims='w', dashed=True, label_at='top')
    d.room(X(93), Y(116), 9, 4, '작업실', 'misc', dims='w', dashed=True, label_at='top')
    d.bld(X(96), Y(114), 2, 2, 'Sweepy_Dock', '거치대', color='#7cf0c0', fs=8)
    d.dim(X(96), X(98), Y(112) + .5)
    d.key('icon', '치우개의 거치대 2×2 · 정제 금속 75 kg · 240 W (충전할 때)', 'Sweepy_Dock')
    d.key('room', '치우개가 다니는 방 (점선)', 'misc')
    d.key('dim', '치수선 (칸)')
    return d


def aircon():
    """냉방실 + 탈염기: 공업실 아래 빈방(y 83~86)과 위층 통로(y 93~96)."""
    gx, gy = 72, 99
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-aircon-brine', cols=len(POWER[0]), rows=len(POWER), unit=19, game_x=gx, game_y=gy,
           title='⑤ 에어컨 + 염수 소모처 · 공업실 아래 냉방실 12×4 + 위층 탈염기',
           note='열 흐름: 공업층 공기 → 방사형 파이프 냉각수 루프 → 강철 열액체조화기 → 냉방실 오염된 물 웅덩이 → 염수 파이프가 열을 들고 → 탈염기 → 물·소금.\n'
                '염수 = 본진 수조가 넘치는 몫 (20°C, 평균 약 1 t/사이클). 웅덩이를 지나며 20 → 약 35°C로 데워져 열 약 85 kDTU/s를 들고 나감 (평균).\n'
                '증기 터빈 없이도 염수가 열을 가져가서 플라스틱이 필요 없음. 열이 염수 몫보다 커지면 그때 터빈 (플라스틱 200 kg/대).\n'
                '탈염기 1대 = 염수 5 kg/s 처리 → 지금 유입량이면 약 33% 가동: 물 약 700 kg/사이클 + 소금 약 300 kg/사이클 (1,000 kg 차면 복제체가 비움).\n'
                '①의 천연가스 발전기 2대가 메시 타일로 떨어뜨리는 오염된 물이 그대로 이 웅덩이로 들어감 (처음엔 옆 물탱크 아래 오염된 물로 2줄 채움).',
           legend_cols=2)
    terrain(d, POWER, skip={(X(x), Y(82)) for x in range(76, 90)})
    old(d, gx, gy, 86, 88, 2, 2, 'Kiln', '가마')
    old(d, gx, gy, 88, 88, 2, 2, 'Kiln', '가마')
    old(d, gx, gy, 91, 88, 3, 3, 'Coal_Generator', '석탄')
    old(d, gx, gy, 94, 88, 3, 3, 'Coal_Generator', '석탄')
    old(d, gx, gy, 96, 88, 2, 2, 'Smart_Battery', None, '스마트 배터리')
    old(d, gx, gy, 99, 88, 1, 2, 'Oxygen_Diffuser', None, '산소 확산기')
    old(d, gx, gy, 101, 88, 3, 4, 'Metal_Refinery', '제련소')
    old(d, gx, gy, 98, 83, 2, 2, 'Liquid_Pump', None, '액체 펌프 (지금)')
    # ①에서 계획한 천연가스 발전기 (흐리게)
    d.bld(X(77), Y(90), 4, 3, 'Natural_Gas_Generator', '① 발전기', color='#f4a442', planned=True, fs=7.5)
    d.bld(X(81), Y(90), 4, 3, 'Natural_Gas_Generator', '① 발전기', color='#f4a442', planned=True, fs=7.5)
    d.tiles(X(79), Y(87), 1, 1, 'mesh')
    d.tiles(X(83), Y(87), 1, 1, 'mesh')

    # 냉방실: 바닥 y82 (사다리 줄을 단열 타일로), 벽 x76·x89, 안 x77~88 y83~86
    d.tiles(X(76), Y(82), 14, 1, 'ins')
    d.tiles(X(76), Y(84), 1, 2, 'ins')
    d.door(X(76), Y(86))
    d.tiles(X(89), Y(86), 1, 4, 'ins')
    d.room(X(77), Y(86), 12, 4, '냉방실', 'cool', dims='wh', dim_w_at=Y(82) + .5, dim_h_at=X(89) + .5, label_at='top')
    d.fill(X(77), Y(84), 12, 2, C['polluted'], op=.9)
    d.text(X(80) + .5, Y(83) + .7, '오염된 물 2줄 ≈ 24 t', '#e8e0a0', 8.5, halo=True)
    d.bld(X(86), Y(84), 2, 2, 'Thermo_Aquatuner', '강철', color=C['cold'], fs=7.5)
    d.icon(X(85), Y(85), 1, 1, 'Liquid_Pipe_Thermo_Sensor', title='온도 센서 (웅덩이 90°C 넘으면 열액체조화기 끔)')
    # 염수 경로: 수조 → x104 → y89 → x88 아래로 → 웅덩이 지그재그 (y83 서쪽, y84 동쪽) → x84 위로 → 위층 y93 → 탈염기
    d.line([(X(104), Y(99)), (X(104), Y(89)), (X(88), Y(89)), (X(88), Y(83)), (X(78), Y(83)), (X(78), Y(84)),
            (X(84), Y(84)), (X(84), Y(93)), (X(85), Y(93))], '#5fe0c8', w=3.4, arrow=True)
    d.text(X(104) + .5, Y(99) + .8, '↑ 수조 (120, 130)에서', '#7fe0d0', 8.5, anchor='end', halo=True)
    # 냉각수 루프: 열액체조화기 → 공업실 천장 → 위층 천장 → x77로 내려와 돌아옴
    d.line([(X(87), Y(85)), (X(87), Y(91)), (X(103), Y(91)), (X(103), Y(96)), (X(77), Y(96))],
           'cold', w=2.6, dash='6 3')
    d.line([(X(77), Y(96)), (X(77), Y(85)), (X(86), Y(85))], 'ins_cold', w=2.6, arrow=True)
    # 위층 탈염기 + 물
    d.bld(X(85), Y(95), 4, 3, 'Desalinator', '탈염기', color='#7fe0d0', fs=8.5)
    d.dim(X(85), X(89), Y(96) + .5)
    d.line([(X(88), Y(94)), (X(101), Y(94)), (X(101), Y(86))], 'liquid', arrow=True)
    d.bld(X(101), Y(86), 1, 1, 'Liquid_Vent', None, color=C['liquid'], title='액체 배출구 → 물탱크 (x 98~103)')
    d.text(X(100), Y(85) + .4, '물탱크', '#cfe8ff', 8.5, halo=True)

    d.key('icon', '열액체조화기 2×2 · 강철 1,200 kg (2,100 kg 있음, 과열 325°C) · 1,200 W', 'Thermo_Aquatuner')
    d.key('icon', '탈염기 4×3 · 금속 광석 200 kg · 480 W · 염수 5 kg/s → 물 3.5 + 소금 1.5', 'Desalinator')
    d.key('line', '염수 파이프 (냉방실 안은 방사형 = 열을 받음)', '#5fe0c8')
    d.key('dash', '냉각수 루프: 공업실·위층 천장은 방사형 파이프 (열을 모음)', 'cold')
    d.key('ins', '냉각수 돌아오는 줄: 절연 액체 파이프', 'cold')
    d.key('line', '탈염기 물 → 물탱크', 'liquid')
    d.key('tile', '단열 타일: 냉방실 바닥 (지금 사다리 줄) · 벽', 'ins')
    d.key('room', '냉방실 (사방 단열)', 'cool')
    d.key('icon', '온도 센서 2개: 공업실 30°C 넘으면 켬 · 웅덩이 90°C 넘으면 끔', 'Liquid_Pipe_Thermo_Sensor')
    d.key('icon', '① 천연가스 발전기 (계획, 흐리게): 오염된 물이 웅덩이로', 'Natural_Gas_Generator')
    d.key('dim', '치수선 (칸)')
    return d


def brine_tank():
    gx, gy = 99, 135
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-brine-tank', cols=len(TANK[0]), rows=len(TANK), unit=22, game_x=gx, game_y=gy,
           title='⑤-1 염수 넘치는 몫 따기 · 본진 수조 (x 107~115, y 123~131)',
           note='수조는 지금 가득 (염수 약 76 t, 20°C). 들어오는 염수 줄 (y 130, 동쪽에서) 에 가지를 쳐서 탈염기로 보냄.\n'
                '탱크 쪽 줄엔 액체 중단 (Liquid Shutoff) + 탱크 맨 위 칸 액체 압력 센서: 맨 위 칸이 차 있으면 닫힘 → 염수가 모두 탈염기 쪽으로.\n'
                '수조 수위는 그대로라 비콘·연통 산호·따개비는 영향 없음. 내려가는 파이프는 사다리 통로 x 104를 따라 약 70칸.',
           legend_cols=1)
    terrain(d, TANK)
    d.room(X(107), Y(131), 9, 9, None, 'water', dims='wh', dashed=True, dim_w_at=Y(122) + .5, dim_h_at=X(106) + .5)
    d.text(X(111) + .5, Y(127) + .5, '수조 (염수)', '#e0fff8', 10, bold=True, halo=True)
    d.bld(X(115), Y(130), 1, 1, 'Liquid_Vent', None, color=C['liquid'], title='지금 있는 액체 배출구 (탱크 입구)')
    d.line([(X(124), Y(130)), (X(116), Y(130))], '#5fe0c8', w=3.4, arrow=True)
    d.icon(X(118), Y(130), 1, 1, 'Liquid_Shutoff', title='액체 중단 (탱크 줄)')
    d.icon(X(112), Y(131), 1, 1, 'Hydro_Sensor', title='액체 압력 센서 (탱크 맨 위 칸)')
    d.line([(X(112), Y(131)), (X(112), Y(132)), (X(118), Y(132)), (X(118), Y(130))], 'auto', w=1.6, dash='3 2')
    d.line([(X(120), Y(130)), (X(120), Y(119)), (X(104), Y(119)), (X(104), Y(116))], '#5fe0c8', w=3.4, arrow=True)
    d.text(X(120) + .5, Y(129) + .2, '가지', '#7fe0d0', 9, halo=True)
    d.text(X(104) + .5, Y(116) + .9, '↓ 냉방실로 (x 104, y 89)', '#7fe0d0', 9, anchor='start', halo=True)
    d.key('line', '염수 파이프 (들어오는 줄 · 새 가지)', '#5fe0c8')
    d.key('icon', '액체 중단: 탱크가 차면 닫힘', 'Liquid_Shutoff')
    d.key('icon', '액체 압력 센서 (탱크 맨 위 칸, 예: 500 kg 넘으면 초록 → NOT 거쳐 닫기)', 'Hydro_Sensor')
    d.key('dash', '자동화 와이어', 'auto')
    d.key('dim', '치수선 (칸)')
    return d


def build():
    return [power(), geotuner(), sweepy(), aircon(), brine_tank()]
