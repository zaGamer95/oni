# 고리 도식 스펙. 수치 출처: oxygennotincluded.wiki.gg (?action=raw, 2026-11-28 확인), GCFungus 영상.
# 노드: (id, x, y, 아이콘, 한글, 영문, loop|out|in)   화살표: (from, to, 라벨, loop|out|in[, 휨])

DIAGRAMS = [
    # 1. 영상의 고리: 레크스 1마리 기준
    dict(
        name='dew_loop', title='이슬내리개 · 다틀 · 레크스 고리', size=(900, 560),
        basis='레크스 1마리 기준, 길들인 상태',
        center=(330, 235, '레크스 1마리', '이슬내리개 12.8그루'),
        nodes=[
            ('rhex', 330, 70, 'Rhex', '레크스', 'Rhex', 'loop'),
            ('ice', 120, 190, 'Brine_Ice', '염수 얼음', 'Brine Ice', 'loop'),
            ('dew', 175, 400, 'Dew_Dripper', '이슬내리개', 'Dew Dripper', 'loop'),
            ('drip', 440, 410, 'Dewdrip', '이슬방울', 'Dewdrip', 'loop'),
            ('dartle', 540, 200, 'Dartle', '다틀', 'Dartle', 'loop'),
            ('fiber', 620, 70, 'Feather_Fiber', '깃털 섬유', 'Feather Fiber', 'out'),
            ('bleach', 790, 190, 'Bleach_Stone', '표백석', 'Bleach Stone', 'out'),
            ('cl', 790, 330, 'Chlorine', '염소 기체', 'Chlorine Gas', 'out'),
            ('pulv', 640, 420, 'Plant_Pulverizer', '식물 분쇄기', 'Plant Pulverizer', 'out'),
            ('brack', 820, 440, 'Brackene', '코사리', 'Brackene', 'out'),
        ],
        edges=[
            ('rhex', 'ice', '128 kg/사이클', 'loop'),
            ('ice', 'dew', '10 kg/그루', 'loop'),
            ('dew', 'drip', '6.4개/사이클', 'loop'),
            ('drip', 'dartle', '1개/마리', 'loop'),
            ('dartle', 'rhex', '1마리/사이클', 'loop'),
            ('rhex', 'fiber', '털 깎기', 'out'),
            ('dartle', 'bleach', '10 kg/마리', 'out'),
            ('dartle', 'cl', '10 kg/마리', 'out'),
            ('drip', 'pulv', '남는 3~5개', 'out'),
            ('pulv', 'brack', '2개→20 kg', 'out'),
        ],
    ),
    # 2. 확장: 다틀 염소로 메가프론드 (같은 −30°C 염소방)
    dict(
        name='dew_megafrond', title='다틀 염소로 메가프론드 키우기', size=(900, 510),
        basis='이슬내리개 12.8그루를 다틀 6.4마리가 다 먹는 경우',
        center=(300, 230, '−30°C 염소방', '0.5~2 kg 염소 기체'),
        nodes=[
            ('rhex', 300, 70, 'Rhex', '레크스', 'Rhex', 'loop'),
            ('ice', 110, 230, 'Brine_Ice', '염수 얼음', 'Brine Ice', 'loop'),
            ('dew', 300, 390, 'Dew_Dripper', '이슬내리개 ×12.8', 'Dew Dripper', 'loop'),
            ('dartle', 490, 230, 'Dartle', '다틀 ×6.4', 'Dartle', 'loop'),
            ('cl', 690, 100, 'Chlorine', '염소 기체', 'Chlorine Gas', 'out'),
            ('bleach', 690, 380, 'Bleach_Stone', '표백석', 'Bleach Stone', 'out'),
            ('mega', 835, 250, 'Megafrond', '메가프론드 ×1.2', 'Megafrond', 'out'),
        ],
        edges=[
            ('rhex', 'ice', '128 kg', 'loop'),
            ('ice', 'dew', '10 kg/그루', 'loop'),
            ('dew', 'dartle', '6.4개', 'loop'),
            ('dartle', 'rhex', '1마리/사이클', 'loop'),
            ('dartle', 'cl', '64 kg/사이클', 'out'),
            ('dartle', 'bleach', '64 kg/사이클', 'out'),
            ('bleach', 'cl', '1.8 kg 아래면\n염소로 승화', 'out'),
            ('cl', 'mega', '54 kg/그루', 'out'),
        ],
    ),
    # 3. 럼브 + 오바그로 + 이탄 연소기 (물 거의 그대로 돎)
    dict(
        name='lumb_loop', title='럼브 · 오바그로 · 이탄 연소기 고리', size=(900, 600),
        basis='럼브 3마리 = 이탄 연소기 1대',
        center=(430, 270, '럼브 3마리', '오바그로 마디 1.5개'),
        nodes=[
            ('ova', 400, 70, 'Ovagro_Node', '오바그로 마디', 'Ovagro Node', 'loop'),
            ('lumb', 690, 190, 'Lumb', '럼브', 'Lumb', 'loop'),
            ('peat', 690, 380, 'Peat', '이탄', 'Peat', 'loop'),
            ('burner', 420, 440, 'Peat_Burner', '이탄 연소기', 'Peat Burner', 'loop'),
            ('pw', 170, 430, 'Polluted_Water', '오염된 물', 'Polluted Water', 'loop'),
            ('water', 190, 210, 'Water', '물', 'Water', 'loop'),
            ('pow', 840, 470, 'Wire', '전력 480 W', 'Power', 'out'),
            ('wadd', 60, 70, 'Water', '+15 kg/사이클', '보충', 'in'),
        ],
        edges=[
            ('ova', 'lumb', '휘그 1,300 kcal/마리', 'loop'),
            ('lumb', 'peat', '200 kg/마리', 'loop'),
            ('peat', 'burner', '600 kg/사이클', 'loop'),
            ('burner', 'pw', '120 kg/사이클', 'loop'),
            ('pw', 'water', '물 체', 'loop'),
            ('water', 'ova', '135 kg/사이클', 'loop'),
            ('burner', 'pow', '', 'out'),
            ('wadd', 'water', '', 'in'),
        ],
    ),
    # 4. 잎람쥐 + 수목 나무 (흙이 돎)
    dict(
        name='pip_arbor', title='잎람쥐 · 수목 나무 고리', size=(900, 450),
        basis='수목 나무 1그루 기준, 길들인 상태',
        center=(380, 215, '나무 1그루', '잎람쥐 최대 12마리'),
        nodes=[
            ('tree', 380, 70, 'Arbor_Tree', '수목 나무', 'Arbor Tree', 'loop'),
            ('pip', 600, 300, 'Pip', '잎람쥐', 'Pip', 'loop'),
            ('dirt', 160, 300, 'Dirt', '흙', 'Dirt', 'loop'),
            ('pw', 100, 90, 'Polluted_Water', '오염된 물', 'Polluted Water', 'in'),
            ('wood', 660, 80, 'Wood', '목재', 'Wood', 'out'),
            ('eth', 830, 210, 'Ethanol_Distiller', '에탄올 증류기', 'Ethanol Distiller', 'out'),
        ],
        edges=[
            ('tree', 'pip', '가지 = 12.3마리분', 'loop'),
            ('pip', 'dirt', '1마리 = 나무 2그루분', 'loop'),
            ('dirt', 'tree', '10 kg/사이클', 'loop'),
            ('pw', 'tree', '70 kg/사이클', 'in'),
            ('tree', 'wood', '남는 가지', 'out'),
            ('wood', 'eth', '', 'out'),
        ],
    ),
]
