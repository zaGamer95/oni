"""Persephazon 벵이과실 농장 (사이클 274 세이브 기준): 포드 아래 둘째 층 방, 서쪽은 W가 쓰는 작업장.

지형은 W의 사이클 274 세이브(빌드 764961)에서 tools/oni-save 로 뽑은 실제 셀입니다. 눈금 = 게임 셀 좌표.
기호는 case1_perse_next.py 와 같습니다 (. 산소, p 오염된 산소, c 이산화탄소, h 수소, w 물, # 심성석, r 암석,
= 타일, % 절연 타일, ~ 메시·통기 타일, H 사다리). x 76 소방서 폴은 따로 그림.
"""
from bp import BP, C
import importlib.util as _u, os as _os
_sp = _u.spec_from_file_location('case1_perse_next', _os.path.join(_os.path.dirname(__file__), 'case1_perse_next.py'))
_m = _u.module_from_spec(_sp); _sp.loader.exec_module(_m)
terrain, old = _m.terrain, _m.old

# y 112 (맨 위) ~ y 99, x 72 ~ 107
GRUB = [
    "==.H.=====~==============~=====.H.==",
    ".=.H............................H...",
    ".=.H.................c.cc....c.cH..c",
    "cccH..cc..c.....c...cc.ccc..ccccHccc",
    ".c.Hccccccc..c.c.c.cccccccccccccHccc",
    "==.H.==========================cHc%H",
    "...H...............c.cc.ccc.c.ccHc%c",
    ".ccH..cc..c...c..cccccccccccccccHc%w",
    "cccHccccccccccccccccccccccccccccHc%w",
    "cccHcccccccccccccccccccccccccccccc%w",
    "%%cHc=======~===============%%%%%%%%",
    "r%cHcccccccccccc.ccc...c..cc%h.h.r##",
    "r%cHccccccccccccccccc....ccc%ppppr##",
    "r%cHcccccccccccccccccccccc=www=pHrrr",
]

FARM_X = list(range(85, 103))   # 재배 타일 18칸: x 85~99 타일 15 + x 100~102 절연 타일 3


def farm():
    gx, gy = 72, 112
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-grub-farm', cols=len(GRUB[0]), rows=len(GRUB), unit=22, game_x=gx, game_y=gy,
           title='벵이과실 농장 · 포드 아래 둘째 층 (사이클 274 세이브) · 서쪽 작업장 7×4는 그대로, 동쪽 21×4를 농장으로',
           note='지금 방: x 77~105, y 103~106 (29×4). 서쪽에 제작 스테이션·직물 직조기·탈취기 2대 (W가 쓰는 중), 동쪽은 비어 있음. 기체 26~30°C, 이산화탄소.\n'
                'x 84에 공압 문 + 위 타일 2칸 → 작업장 7×4 / 농장 21×4로 나눔. 크리터가 x 76 소방서 폴 통로로 떨어지지 않게 막는 벽이기도 함.\n'
                '재배 타일 18칸 = 벵이과실 식물 18그루 (황 180 kg/사이클). x 104 사다리 아래칸은 통로라 비우고, x 103 크리터 투하, x 105 사료 공급기.\n'
                '야생 벵이벵이 3마리 (하루 7그루씩 꽃가루받이 +50%). 단벌레는 넣지 않음: 단벌레 +5%가 붙으면 벵이벵이 +50%가 못 붙음.',
           legend_cols=2)
    terrain(d, GRUB)
    d.pole(X(76), 0, len(GRUB))
    # 지금 건물 (회색, 그대로)
    old(d, gx, gy, 79, 108, 4, 4, 'Rock_Crusher', '분쇄기')
    old(d, gx, gy, 83, 108, 3, 3, 'Geotuner', None, '지오튜너 (위층)')
    old(d, gx, gy, 77, 103, 1, 2, 'Deodorizer', None, '탈취기 (그대로)')
    old(d, gx, gy, 78, 103, 2, 2, 'Crafting_Station', None, '제작 스테이션 (그대로)')
    old(d, gx, gy, 81, 103, 4, 3, 'Textile_Loom', None, '직물 직조기 (그대로)')
    # 작업장 / 농장 칸
    d.room(X(77), Y(106), 7, 4, None, 'misc', dims='w', dim_w_at=Y(107) + .5)
    d.text(X(80.5), Y(106) + .75, '작업장 7×4', C['faint'], 9.5, bold=True, halo=True)
    d.room(X(85), Y(106), 21, 4, None, 'farm', dims='wh', dim_w_at=Y(107) + .5, dim_h_at=X(106) + .5)
    d.text(X(94), Y(106) + .8, '벵이과실 농장 21×4 = 84칸', ROOM_FARM, 11, bold=True, halo=True)
    # x 84: 탈취기 자리 → 공압 문 + 위 타일 2칸
    d.tiles(X(84), Y(106), 1, 2)
    d.door(X(84), Y(104))
    # 바닥: 재배 타일 18칸 + 벵이과실 식물
    for x in FARM_X:
        d.tiles(X(x), Y(102), 1, 1, 'farm')
        d.icon(X(x), Y(104), 1, 2, 'Grubfruit_Plant', title='벵이과실 식물 1×2 · 황 10 kg/사이클')
    d.dim(X(85), X(100), Y(101) + .5, '15 (타일 → 재배 타일)')
    d.dim(X(100), X(103), Y(101) + .5, '3')
    # 크리터 투하 1×3, 사료 공급기 1×2 (절연 타일 위)
    d.bld(X(103), Y(105), 1, 3, 'Critter_Drop-Off', None, color='#e8c070', title='크리터 투하 1×3')
    d.bld(X(105), Y(104), 1, 2, 'Critter_Feeder', None, color='#e8c070', title='크리터 사료 공급기 1×2 · 황 (야생은 25%만 먹음)')
    # 크리터
    for x in (88, 93, 98):
        d.icon(X(x), Y(106) + .1, 2, 1.6, 'Grubgrub', title='야생 벵이벵이 (+50%, 하루 약 7그루)')
    d.text(X(85), Y(110) + .3, '위층: 분쇄기·지오튜너 방 (그대로)', C['faint'], 9, anchor='start', halo=True)
    d.text(X(80), Y(100) + .3, '아래: 공업층 위 통로 (그대로)', C['faint'], 9, anchor='start', halo=True)
    d.key('icon', '벵이과실 식물 1×2 × 18 · 황 10 kg/사이클 · 빛·물 필요 없음', 'Grubfruit_Plant')
    d.key('tile', '재배 타일 18칸 (지금 타일 15 + 절연 타일 3을 뜯고)', 'farm')
    d.key('icon', '야생 벵이벵이 3마리 · 꽃가루받이 +50% 생장', 'Grubgrub')
    d.key('icon', '공압 문 · 작업장과 농장을 나눔 (크리터 못 지나감)', 'Pneumatic_Door')
    d.key('icon', '크리터 투하 1×3 · 잡아 온 벵이벵이를 여기 풀어 줌', 'Critter_Drop-Off')
    d.key('icon', '크리터 사료 공급기 · 황 (3마리 약 38 kg/사이클)', 'Critter_Feeder')
    d.key('dim', '치수선 (칸)')
    return d


ROOM_FARM = '#cdf248'


def build():
    return [farm()]
