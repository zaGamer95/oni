"""Persephazon 벵이과실 농장 (사이클 191 세이브 기준): 포드 아래 둘째 층 빈방.

지형은 W의 사이클 191 세이브(빌드 764025)에서 tools/oni-save 로 뽑은 실제 셀입니다. 눈금 = 게임 셀 좌표.
기호는 case1_perse_next.py 와 같습니다 (. 산소, p 오염된 산소, c 이산화탄소, h 수소, w 물, # 심성석, r 암석,
= 타일, % 단열 타일, ~ 메시 타일, H 사다리).
"""
from bp import BP, C
import importlib.util as _u, os as _os
_sp = _u.spec_from_file_location('case1_perse_next', _os.path.join(_os.path.dirname(__file__), 'case1_perse_next.py'))
_m = _u.module_from_spec(_sp); _sp.loader.exec_module(_m)
terrain, old = _m.terrain, _m.old

GRUB = [
    "==.H.=====~==============~=====.H.==",
    ".=.H......c.....................H...",
    ".=.H............................H...",
    "...H............................H...",
    "c..H..c.............p......c....H...",
    "==.H.==========================.Hc%H",
    "...H............................H.%.",
    "c..H............................Hc%w",
    "...H...............c.c.c...c.cccHc%w",
    "...H..............cccc.ccccccccccc%w",
    "%%.H.=======~===============%%%%%%%%",
    "r%.H............p.p....p..pp%hhh.r##",
    "r%.Hp.p.p...cpp...ppppppp.p.%ppppr##",
    "r%pHpplpppppppppppppppppcp=www=rHrrr",
]

FARM_X = list(range(79, 84)) + list(range(85, 100))   # 재배 타일 20칸 (x 84 메시 타일은 그대로)


def farm():
    gx, gy = 72, 112
    X = lambda x: x - gx
    Y = lambda y: gy - y
    d = BP('case1-perse-grub-farm', cols=len(GRUB[0]), rows=len(GRUB), unit=22, game_x=gx, game_y=gy,
           title='벵이과실 농장 · 포드 아래 둘째 층 빈방 (x 78~101, y 103~106) 24×4 = 96칸',
           note='지금: 탈취기 2대만 있는 빈방, 기체 21~23°C (벵이과실 15~50°C, 벵이벵이·단벌레 10~40°C 안). 바닥이 이산화탄소라 복제체는 숨 참고 일함.\n'
                '재배 타일 20칸 = 벵이과실 식물 20그루 → 황 200 kg/사이클. x 84 메시 타일과 그 위 탈취기는 그대로 둠.\n'
                '꽃가루받이: 벵이벵이 1마리가 하루 4~8그루 (+50% 생장, 1사이클). 처음엔 단벌레 3마리를 같이 넣어 호리호리한 식물을 빨리 바꿈.\n'
                '공간: 벵이벵이 16칸, 단벌레 12칸 → 96칸에 벵이벵이 6마리까지. 문 2개는 크리터가 사다리 통로로 떨어지지 않게 막는 용도.',
           legend_cols=2)
    terrain(d, GRUB)
    d.pole(X(76), 0, len(GRUB))
    # 지금 건물 (회색)
    old(d, gx, gy, 79, 108, 4, 4, 'Rock_Crusher', '분쇄기')
    old(d, gx, gy, 84, 103, 1, 1, 'Deodorizer', None, '탈취기 (그대로)')
    # 벽·문: x 77, x 102 (문 1×2 + 위 타일 2칸)
    for x in (77, 102):
        d.tiles(X(x), Y(106), 1, 2)
        d.door(X(x), Y(104))
    d.room(X(78), Y(106), 24, 4, None, 'farm', dims='wh', dim_w_at=Y(107) + .5)
    d.text(X(90), Y(104) + .2, '벵이과실 농장 24×4', ROOM_FARM, 11, bold=True, halo=True)
    # 바닥: 재배 타일 20칸 + 벵이과실 식물
    for x in FARM_X:
        d.tiles(X(x), Y(102), 1, 1, 'farm')
        d.icon(X(x), Y(104), 1, 2, 'Grubfruit_Plant', title='벵이과실 식물 1×2 · 황 10 kg/사이클')
    d.dim(X(79), X(84), Y(101) + .5, '5')
    d.dim(X(85), X(100), Y(101) + .5, '15')
    # 크리터 투하 (1×3) + 옮긴 탈취기 + 나중 사료 공급기 자리
    d.bld(X(78), Y(105), 1, 3, 'Critter_Drop-Off', None, color='#e8c070', title='크리터 투하 1×3 · 한도 4')
    d.bld(X(101), Y(103), 1, 1, 'Deodorizer', None, color='#9aa0b8', title='탈취기 (x 77 문 자리에서 옮김)')
    d.bld(X(100), Y(104), 1, 2, 'Critter_Feeder', None, color='#e8c070', planned=True,
          title='나중: 크리터 사료 공급기 (길들일 때만)')
    # 크리터
    for (x, ic, t) in ((86, 'Grubgrub', '벵이벵이 (+50%)'), (93, 'Sweetle', '단벌레 (+5%, 처음만)'),
                       (81, 'Sweetle', '단벌레'), (97, 'Sweetle', '단벌레')):
        d.icon(X(x), Y(106) + .1, 2, 1.6, ic, title=t)
    d.text(X(84), Y(110) + .3, '위층: 분쇄기 방 (그대로)', C['faint'], 9, anchor='start', halo=True)
    d.text(X(80), Y(100) + .3, '아래: 공업층 위 통로 (그대로)', C['faint'], 9, anchor='start', halo=True)
    d.key('icon', '벵이과실 식물 1×2 × 20 · 황 10 kg/사이클 · 빛·물 필요 없음', 'Grubfruit_Plant')
    d.key('tile', '재배 타일 20칸 · 흙 100 kg 씩 (지금 타일을 뜯고 다시)', 'farm')
    d.key('icon', '벵이벵이: 꽃가루받이 +50% 생장 · 야생이면 먹이 없음', 'Grubgrub')
    d.key('icon', '단벌레: +5% · 호리호리한 식물을 바꾸고 벵이벵이 알 확률을 올림 (처음만)', 'Sweetle')
    d.key('icon', '크리터 투하 1×3 · 마이메가 잡아 온 크리터를 여기 풀어 줌', 'Critter_Drop-Off')
    d.key('icon', '공압 문 2개 · 크리터가 사다리 통로로 못 나감', 'Pneumatic_Door')
    d.key('dim', '치수선 (칸)')
    return d


ROOM_FARM = '#cdf248'


def build():
    return [farm()]
