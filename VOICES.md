# IL LABS VOICE 선택표

**[022 팀 선택실 사용법](TEAM.md)** · [청취 의견 남기기](TEAM.md#feedback) · [수정 전후 비교](TEAM.md#compare)

제작실이 설치된 PC에서는 `team.py find "홈쇼핑"`처럼 장면을 찾아 A/B를 듣고 작업방끼리 의견을 공유할 수 있습니다. 공개 ZIP은 감상용입니다.

[첫 화면](README.md) · [화자와 연기](#voices) · [제작 명령](#commands) · [영어 연출](#english) · [전체 장면](#scenes)

**먼저 장면을 고르고 A와 B의 같은 대사를 들어보세요.** 장면 ID와 시안 문자를 함께 적으면 다른 편집자도 같은 출발점을 찾을 수 있습니다. 예를 들어 `nv01 A`는 차분한 쇼호스트, `nv01 B`는 밝게 제안하는 쇼호스트입니다.

175개 콘셉트에 연결된 350개 비교 음원은 공개된 합성 음성입니다. 같은 화자가 여러 역할을 연기합니다. 나이와 성별은 연출을 위한 인상 분류이며 실제 인물 정보가 아닙니다. 공개 ZIP은 청취용입니다. 아래 제작 명령은 IL LABS VOICE가 설치된 작업 환경에서 사용합니다.

## 목적별 빠른 선택

| 필요한 장면 | ID | 먼저 듣기 | 비교하기 | 들어볼 부분 |
|---|---|---|---|---|
| 홈쇼핑 쇼호스트 · 추가 구성 안내 | `nv01` | [A · 차분한 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/fine.mp3) | [B · 밝은 제안](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/01.mp3) | 혜택 수량이 들리는지, 끝말이 과하게 올라가지 않는지 |
| 홈쇼핑 쇼호스트 · 손님과 쇼호스트 | `nv02` | [A · 반문과 대답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/duet.mp3) | [B · 시연 중 짧은 응답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/02.mp3) | 질문과 답 사이에 끼어들 틈이 있는지 |
| 라디오 DJ · 퇴근길 안부 | `nv03` | [A · 한숨 섞인 독백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/r2.mp3) | [B · 나지막한 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/03.mp3) | 낮게 말해도 끝 음절이 남는지 |
| 에디터 · 좁은 현관 뒤의 반전 | `ar01` | [A · 선을 살린 매거진 톤](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar01-A.mp3) | [B · 공간을 따라가는 저음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar01-B.mp3) | 공간이 열리는 컷과 강조어가 만나는지 |
| 크리에이터 · 결과부터 보여 주기 | `rl01` | [A · 시작부터 툭 던지기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl01-A.mp3) | [B · 눈을 크게 뜬 발견](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl01-B.mp3) | 첫 한 호흡 안에 결과가 드러나는지 |
| 내레이터 · 향수의 잔향 | `br01` | [A · 귀에 닿는 고백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br01-A.mp3) | [B · 무게를 남긴 끝](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br01-B.mp3) | 브랜드명 뒤에 여백이 남는지 |
| 안내원 · 파일 업로드 완료 | `ux01` | [A · 반복해도 편한 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux01-A.mp3) | [B · 짧은 확인](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux01-B.mp3) | 짧게 반복해도 피곤하지 않은지 |
| 선생님 · 첫 수업의 질문 | `ed01` | [A · 긴장을 푸는 도입](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed01-A.mp3) | [B · 먼저 겪어 본 선배](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed01-B.mp3) | 질문 뒤 생각할 틈이 있는지 |
| 스포츠 캐스터 · 막판 역전 | `jb03` | [A · 흐름을 짚는 중계](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb03-A.mp3) | [B · 결승선의 함성](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb03-B.mp3) | 흥분해도 숫자가 뭉개지지 않는지 |
| 항공 승무원 · 도착 인사 | `jb05` | [A · 정돈된 기내 방송](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb05-A.mp3) | [B · 여행의 첫 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb05-B.mp3) | 안내가 음악 위에서도 잘 들리는지 |
| 캐릭터 · 문을 여는 주문 | `gm01` | [A · 장엄한 소환](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm01-A.mp3) | [B · 낮은 음의 주문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm01-B.mp3) | 작은 스피커에서도 대사가 들리는지 |
| 배우 · 늦은 사과 | `dr01` | [A · 자책하는 고백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr01-A.mp3) | [B · 담담한 사과](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr01-B.mp3) | 감정보다 대사가 먼저 들리는지 |

<a id="voices"></a>
## 화자와 연기

화자는 목소리의 바탕이고 스타일은 말하는 방식입니다. 밝기가 부족하면 먼저 같은 목소리의 `bright`와 `clean`을 비교하세요. 말끝만 아쉽다면 `soft`를 시험하고, 음높이는 그다음에 반음 단위로 조절합니다.

| 화자 코드 | 엔진 | 음색과 쓰임 | 해당 화자가 나오는 공개 예시 |
|---|---|---|---|
| `F1` | supertonic | 밝은 안내 | [br07 A 친환경 리필](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br07-A.mp3) · [sh03 A 선택을 돕는 비교](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh03-A.mp3) |
| `F2` | supertonic | 선명한 대화 | [sh04 A 마감 카운트다운](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh04-A.mp3) · [fd03 B 불판 위의 순간](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd03-B.mp3) |
| `F3` | supertonic | 낮고 담백한 톤 | [br02 B 밤길의 자동차](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br02-B.mp3) · [br06 A 카메라와 눈맞춤](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br06-A.mp3) |
| `F4` | supertonic | 또렷한 소개 | [br03 B 시계 장인의 손](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br03-B.mp3) · [br08 B 엔드카드 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br08-B.mp3) |
| `F5` | supertonic | 차분한 근접음 | [br04 A 헤드폰의 고요](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br04-A.mp3) · [br05 B 세대가 바뀌는 가게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br05-B.mp3) |
| `M1` | supertonic | 단정한 진행 | [sh02 A 가격표를 읽는 컷](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh02-A.mp3) · [fd04 B 레시피의 마지막 한 수](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd04-B.mp3) |
| `M2` | supertonic | 묵직한 설명 | [br03 A 시계 장인의 손](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br03-A.mp3) · [sh08 B 원단 실사용 후기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh08-B.mp3) |
| `M3` | supertonic | 일상 대화 | [sh01 B 신제품 첫 공개](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh01-B.mp3) · [sh05 A 배송 박스 도착](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh05-A.mp3) |
| `M4` | supertonic | 가벼운 진행 | [br04 B 헤드폰의 고요](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br04-B.mp3) · [sh03 B 선택을 돕는 비교](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh03-B.mp3) |
| `M5` | supertonic | 낮은 내레이션 | [br01 B 향수의 잔향](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br01-B.mp3) · [br08 A 엔드카드 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br08-A.mp3) |
| `Aiden` | qwen | 담백한 반응 | [br06 B 카메라와 눈맞춤](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br06-B.mp3) · [sh06 B 장바구니 유도](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh06-B.mp3) |
| `Dylan` | qwen | 편안한 이야기 | [sh07 B 무료 구성 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh07-B.mp3) · [rl03 B 기대와 현실](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl03-B.mp3) |
| `Eric` | qwen | 힘 있는 반응 | [sh04 B 마감 카운트다운](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh04-B.mp3) · [fd03 A 불판 위의 순간](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd03-A.mp3) |
| `Ono_Anna` | qwen | 여린 감정 | [fd08 A 밤의 디저트](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd08-A.mp3) · [ar08 A 퇴근 뒤의 작은 집](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar08-A.mp3) |
| `Ryan` | qwen | 호흡이 긴 저음 | [br02 A 밤길의 자동차](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br02-A.mp3) · [st04 A 재단하는 손](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st04-A.mp3) |
| `Serena` | qwen | 맑은 인사 | [nv01 B 추가 구성 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/01.mp3) · [sh01 A 신제품 첫 공개](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh01-A.mp3) |
| `Sohee` | qwen | 섬세한 대화 | [nv01 A 추가 구성 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/fine.mp3) · [nv03 A 퇴근길 안부](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/r2.mp3) |
| `Uncle_Fu` | qwen | 낮고 둥근 톤 | [br05 A 세대가 바뀌는 가게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br05-A.mp3) · [fd06 A 골목 노포의 국물](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd06-A.mp3) |
| `Vivian` | qwen | 뚜렷한 질문 | [st01 A 립 컬러 발색](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st01-A.mp3) · [ar02 B 평면도 위의 동선](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar02-B.mp3) |

### 연기 스타일 31개

| 용도 | 코드와 뜻 |
|---|---|
| 안내와 판매 | `clean` 스튜디오 · `bright` 밝은 소개 · `quick` 빠른 설명 · `guide` 제품 안내 · `service` 상담 첫인사 · `numbers` 수치와 단위 · `firm` 또렷한 공지 |
| 도입과 연결 | `hook` 첫 문장 · `link` 뒷말 연결 · `signature` 브랜드 마무리 · `cinema` 다큐 도입 |
| 질문과 대화 | `ask` 궁금한 질문 · `know` 떠보는 질문 · `smile` 웃음기 · `react` 뜻밖의 반응 · `caught` 당황 · `dry` 덤덤한 농담 |
| 독백과 이야기 | `close` 가까운 독백 · `warm` 다정한 제안 · `air` 숨을 낮춰 · `slow` 회상 · `story` 이야기 · `soft` 차분한 끝맺음 |
| 배역과 감정 | `little` 어린 배역 · `elder` 연륜 있는 인물 · `guard` 경계 · `urgent` 다급한 외침 · `whisper` 속삭임 · `relief` 안도 · `worry` 걱정 · `angry` 낮게 따지기 |

<a id="commands"></a>
## 제작 명령

### 1. 장면과 목소리 찾기

설치된 제작실 폴더에서 PowerShell을 엽니다. `sample`은 두 후보의 청취 경로를 보여줍니다. 실제 원고를 넣기 전에 두 파일을 들어보세요.

```powershell
$v = (Resolve-Path ./voice.py).Path
$a = (Resolve-Path ./atlas.py).Path
python -I -X utf8 $v list 건축
python -I -X utf8 $v sample nv01
python -I -X utf8 $a --role 홈쇼핑 --solo --limit 2
python -I -X utf8 $a 건축 --gender 여성 --solo --limit 4 --json
python -I -X utf8 $a --pitch 저음 --duo
```

장면 검색기는 자연 발화 3개와 분야별 152개를 다룹니다. 기본 20개는 `voice.py list`에서 찾습니다. 검색어를 여러 개 넣으면 모두 포함하는 장면으로 좁혀집니다.

| 찾을 항목 | atlas.py 필터 |
|---|---|
| 직업·장르·화자 | `--role` · `--group` · `--voice` |
| 성별·연령대·인원 | `--gender` · `--age` · `--solo` 또는 `--duo` |
| 감정·활력·높이 | `--tone` · `--energy` · `--pitch` |
| 호흡·말 빠르기·샘플 최대 길이 | `--tempo` · `--speed` · `--seconds` |

### 2. 원고에 맞는 경로 선택

- **짧은 한국어 대사, 화자 선택도 맡길 때** — `quality`로 시작합니다. 새 대사에 맞춰 후보를 고르므로 공개 샘플과 화자가 달라질 수 있습니다. `--plan`을 빼면 합성합니다.
- **특정 목소리·톤·자막 시간이 중요할 때** — `plan`으로 읽기와 화자를 확인하고 같은 인수로 `make`를 실행합니다. A/B 비교는 `--pick AB`를 씁니다. 화자를 직접 지정할 때는 A 또는 B 한쪽씩 실행합니다.
- **두 사람 대화** — 각 줄을 `1>`과 `2>`로 구분하고 같은 엔진의 두 화자를 고릅니다. `--voice2`와 `--style2`는 두 번째 배역 설정입니다.

```powershell
python -I -X utf8 $v quality nv01 --text "오늘은 한 상자 더 드려요." --plan
python -I -X utf8 $v plan ar01 --pick AB --text "문을 열면 앞마당이 보입니다."
python -I -X utf8 $v plan product --voice F1 --style guide --pitch 1 --pace 1.03 --text "버튼을 눌러 주세요."
python -I -X utf8 $v plan nv02 --pick B --text "1> 이 색도 있나요?`n2> 네, 두 가지예요."
```

### 3. 같은 화자를 세밀하게 조절하기

| voice.py 옵션 | 범위와 사용법 |
|---|---|
| `--pitch` | −3~+3반음. 먼저 0과 +1을 비교합니다. 검색기의 저음·고음 필터와 단위가 다릅니다. |
| `--amount` | 0~1.5. 말투가 과장되면 줄입니다. |
| `--pace` / `--speed` | 공통 재생 속도 배율 0.86~1.15 / Supertonic 합성 속도 0.81~1.19. 한 번에 하나씩 조절합니다. |
| `--gap` / `--duration` | TXT 대사 사이 0~5000ms / 전체 0초 초과 900초 이하. SRT는 원본 구간으로 쉼을 정합니다. |
| `--ess` / `--lufs` | 치찰음 완화 0~1.6 / 음성 목표 −24~−14 LUFS. 배경 합성 후 최종 음량은 따로 확인합니다. |
| `--take` / `--boost` | 0~999 테이크 번호 / 추가 테이크 비교. 음질이나 연기 점수를 보장하지 않습니다. |
| `--file` / `--say` | UTF-8 TXT·SRT / 표기=읽기. 고유명사는 여러 번 지정할 수 있습니다. |
| `--direct` | 1부터 시작하는 대사 번호별 JSON 파일. 예시 `{"2":{"style":"soft","pace":0.97},"3":{"read":"한 세트 더 드려요."}}` |

직업 장면 `jb01`~`jb08`은 같은 화자에게 다른 연출을 적용했습니다. 기본 A는 0반음, B는 +2반음입니다. 직접 지정한 높이가 우선합니다. 시간표가 빡빡하면 원고를 줄이거나 자막 구간을 넓히세요.

<a id="english"></a>
## 015 영어 연출

영어 TXT·SRT는 로컬 `plan`과 `make`에서 `--lang en`을 지정합니다. F1~F5, M1~M5를 지원합니다. 영어 예시는 로컬 기능 안내이며 아래 공개 샘플은 한국어입니다.

```powershell
python -I -X utf8 $v plan product --lang en --voice F1 --acting countdown --text "One!`nTwo!`nThree!"
python -I -X utf8 $v plan product --lang en --voice F1 --file input.srt --say "BlueHarbor=Blue Harbor"
```

- `--acting neutral`은 기본 연출입니다. `countdown`은 물음표로 끝나는 질문, 한 줄씩 분리한 One / Two / Three, She's home이 들어간 반응에 적용됩니다. 다른 숫자를 자유롭게 세는 기능은 없습니다.
- 자막의 `1.95 seconds`는 유지하고 음성은 소수점 뒤를 한 자리씩 읽습니다. 줄별 연출이 프리셋보다 우선합니다.
- 이전 작업과 같은 원음으로 비교하려면 `revise 작업ID --acting countdown --note "연기 비교" --now`를 사용합니다. 고유명사와 숫자는 자동 인식 결과와 실제 음성을 함께 확인합니다.

### 다른 편집자에게 넘길 때

> 건축 릴스 · 한국어 15초 · ar01 A · 목소리 유지 · 첫 문장은 담백하게 · 두 번째 문장 앞에서 한 박자 쉬기 · 자막 시간 고정 · WAV와 SRT 필요

장면 ID, A/B, 언어, 길이, 고정할 요소, 바꿀 요소를 남기면 됩니다. 실제 의뢰는 로컬 `request`로 접수하고 생성된 번호를 보관합니다. 공개 이슈에는 비공개 대사나 고객 파일을 올리지 마세요. 사용 전 [음원 출처와 조건](audio/README.md)을 확인하세요.



<a id="scenes"></a>
## 전체 장면 175개

[자연 발화 3](#g0) · [브랜드·시네마 8](#g1) · [구매·커머스 8](#g2) · [푸드·카페 8](#g3) · [뷰티·리빙 8](#g4) · [건축·공간 8](#g5) · [여행·라이프 8](#g6) · [다큐·교양 8](#g7) · [뉴스·리포트 8](#g8) · [강의·튜토리얼 8](#g9) · [앱·안내 8](#g10) · [기업·서비스 8](#g11) · [스포츠·아웃도어 8](#g12) · [릴스·예능 8](#g13) · [미스터리·긴장 8](#g14) · [게임·판타지 8](#g15) · [감정 연기 8](#g16) · [가족·낭독 8](#g17) · [대화·인터뷰 8](#g18) · [직업·현장 8](#g19) · [기본 콘셉트 20](#g20)

각 칸의 첫 링크에서 MP3를 들을 수 있습니다. 두 명일 때는 대본의 1번과 2번 순서입니다. 음높이와 속도는 예시의 인상입니다. `jb01 B`는 비교 보관용이므로 새 홈쇼핑 작업에서는 `nv01`부터 들어보세요.

<a id="g0"></a>
### 자연 발화

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `nv01` | 추가 구성 안내 홈쇼핑 쇼호스트 | [차분한 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/fine.mp3)<br>Sohee · clean · 여성 · 성인 · 고음 · 자연 | [밝은 제안](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/01.mp3)<br>Serena · clean · 여성 · 성인 · 고음 · 자연 |
| `nv02` | 손님과 쇼호스트 홈쇼핑 쇼호스트 | [반문과 대답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/duet.mp3)<br>Serena / Sohee · clean / clean · 여성 / 여성 · 청년 / 성인 · 혼합 · 자연 | [시연 중 짧은 응답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/02.mp3)<br>Serena / Sohee · clean / clean · 여성 / 여성 · 청년 / 성인 · 혼합 · 자연 |
| `nv03` | 퇴근길 안부 라디오 DJ | [한숨 섞인 독백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/012/r2.mp3)<br>Sohee · clean · 여성 · 성인 · 고음 · 느긋 | [나지막한 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/013/03.mp3)<br>Sohee · clean · 여성 · 성인 · 고음 · 느긋 |

<a id="g1"></a>
### 브랜드·시네마

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `br01` | 향수의 잔향 내레이터 | [귀에 닿는 고백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br01-A.mp3)<br>Sohee · close · 여성 · 청년 · 고음 · 느긋 | [무게를 남긴 끝](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br01-B.mp3)<br>M5 · signature · 남성 · 중년 · 저음 · 자연 |
| `br02` | 밤길의 자동차 내레이터 | [넓게 퍼지는 저음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br02-A.mp3)<br>Ryan · cinema · 남성 · 성인 · 저음 · 느긋 | [절제된 한 줄](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br02-B.mp3)<br>F3 · clean · 여성 · 성인 · 중음 · 자연 |
| `br03` | 시계 장인의 손 내레이터 | [무게감 있는 증언](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br03-A.mp3)<br>M2 · firm · 남성 · 중년 · 저음 · 느긋 | [공정을 짚는 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br03-B.mp3)<br>F4 · story · 여성 · 성인 · 고음 · 느긋 |
| `br04` | 헤드폰의 고요 내레이터 | [차분한 독백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br04-A.mp3)<br>F5 · close · 여성 · 성인 · 중음 · 느긋 | [편하게 웃는 체험담](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br04-B.mp3)<br>M4 · warm · 남성 · 청년 · 저음 · 자연 |
| `br05` | 세대가 바뀌는 가게 내레이터 | [주인장이 건네는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br05-A.mp3)<br>Uncle_Fu · elder · 남성 · 시니어 · 저음 · 느긋 | [단골의 다정한 기억](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br05-B.mp3)<br>F5 · warm · 여성 · 중년 · 중음 · 느긋 |
| `br06` | 카메라와 눈맞춤 내레이터 | [편집인의 짧은 관찰](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br06-A.mp3)<br>F3 · cinema · 여성 · 성인 · 중음 · 자연 | [옆자리의 부드러운 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br06-B.mp3)<br>Aiden · soft · 남성 · 성인 · 중음 · 자연 |
| `br07` | 친환경 리필 내레이터 | [맑은 캠페인 제안](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br07-A.mp3)<br>F1 · bright · 여성 · 청년 · 중음 · 자연 | [조용한 초대](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br07-B.mp3)<br>Sohee · warm · 여성 · 성인 · 고음 · 자연 |
| `br08` | 엔드카드 한마디 내레이터 | [안정적인 저음 서명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br08-A.mp3)<br>M5 · signature · 남성 · 성인 · 저음 · 느긋 | [또렷하고 짧은 마침](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/br08-B.mp3)<br>F4 · soft · 여성 · 성인 · 중음 · 자연 |

<a id="g2"></a>
### 구매·커머스

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `sh01` | 신제품 첫 공개 쇼호스트 | [반가운 첫 소식](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh01-A.mp3)<br>Serena · bright · 여성 · 청년 · 고음 · 경쾌 | [빠른 동료의 추천](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh01-B.mp3)<br>M3 · hook · 남성 · 청년 · 저음 · 경쾌 |
| `sh02` | 가격표를 읽는 컷 쇼호스트 | [차분하게 끊는 숫자](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh02-A.mp3)<br>M1 · numbers · 남성 · 성인 · 중음 · 자연 | [군더더기 없는 가격](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh02-B.mp3)<br>F4 · firm · 여성 · 성인 · 중음 · 경쾌 |
| `sh03` | 선택을 돕는 비교 쇼호스트 | [실용적인 조언](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh03-A.mp3)<br>F1 · guide · 여성 · 청년 · 고음 · 자연 | [다음 장면을 여는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh03-B.mp3)<br>M4 · link · 남성 · 성인 · 중음 · 자연 |
| `sh04` | 마감 카운트다운 쇼호스트 | [짧게 재촉하는 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh04-A.mp3)<br>F2 · quick · 여성 · 청년 · 고음 · 경쾌 | [장내 공지처럼 선명하게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh04-B.mp3)<br>Eric · firm · 남성 · 성인 · 고음 · 자연 |
| `sh05` | 배송 박스 도착 쇼호스트 | [예상 밖의 발견](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh05-A.mp3)<br>M3 · know · 남성 · 청년 · 저음 · 자연 | [반가움을 머금은 후기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh05-B.mp3)<br>Sohee · smile · 여성 · 성인 · 고음 · 자연 |
| `sh06` | 장바구니 유도 쇼호스트 | [낮게 권하는 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh06-A.mp3)<br>F5 · service · 여성 · 성인 · 중음 · 자연 | [자연스러운 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh06-B.mp3)<br>Aiden · guide · 남성 · 청년 · 중음 · 자연 |
| `sh07` | 무료 구성 안내 쇼호스트 | [밝은 한 줄 보너스](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh07-A.mp3)<br>F1 · smile · 여성 · 성인 · 고음 · 경쾌 | [직접 꺼내며 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh07-B.mp3)<br>Dylan · link · 남성 · 청년 · 고음 · 자연 |
| `sh08` | 원단 실사용 후기 쇼호스트 | [늦게 털어놓는 후기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh08-A.mp3)<br>Sohee · story · 여성 · 성인 · 고음 · 자연 | [오래 써 본 사람의 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sh08-B.mp3)<br>M2 · warm · 남성 · 중년 · 저음 · 느긋 |

<a id="g3"></a>
### 푸드·카페

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `fd01` | 오븐에서 꺼낸 빵 리뷰어 | [가벼운 권유](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd01-A.mp3)<br>F5 · ask · 여성 · 청년 · 중음 · 자연 | [주방에서 내미는 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd01-B.mp3)<br>Aiden · smile · 남성 · 성인 · 중음 · 자연 |
| `fd02` | 커피 향의 첫인상 리뷰어 | [첫 향을 들려주는 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd02-A.mp3)<br>F5 · warm · 여성 · 성인 · 중음 · 느긋 | [차분한 테이스팅](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd02-B.mp3)<br>M4 · clean · 남성 · 성인 · 중음 · 자연 |
| `fd03` | 불판 위의 순간 리뷰어 | [칼같이 끊는 현장감](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd03-A.mp3)<br>Eric · hook · 남성 · 성인 · 고음 · 자연 | [요리하는 친구의 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd03-B.mp3)<br>F2 · guide · 여성 · 청년 · 고음 · 자연 |
| `fd04` | 레시피의 마지막 한 수 리뷰어 | [또박또박 단계 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd04-A.mp3)<br>F1 · guide · 여성 · 성인 · 고음 · 자연 | [천천히 따라가는 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd04-B.mp3)<br>M1 · soft · 남성 · 중년 · 중음 · 느긋 |
| `fd05` | 바삭한 단면 리뷰어 | [귀 가까이 낮춘 권유](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd05-A.mp3)<br>Sohee · whisper · 여성 · 청년 · 고음 · 느긋 | [기다리게 하는 저음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd05-B.mp3)<br>M5 · guard · 남성 · 성인 · 저음 · 자연 |
| `fd06` | 골목 노포의 국물 리뷰어 | [단골의 오래된 기억](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd06-A.mp3)<br>Uncle_Fu · story · 남성 · 시니어 · 저음 · 느긋 | [다큐멘터리 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd06-B.mp3)<br>F3 · cinema · 여성 · 중년 · 중음 · 느긋 |
| `fd07` | 매운맛 반응 리뷰어 | [울먹임 섞인 반문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd07-A.mp3)<br>Serena · caught · 여성 · 청년 · 고음 · 자연 | [무심한 농담](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd07-B.mp3)<br>M3 · dry · 남성 · 청년 · 저음 · 경쾌 |
| `fd08` | 밤의 디저트 리뷰어 | [사적인 작은 배려](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd08-A.mp3)<br>Ono_Anna · warm · 여성 · 청년 · 고음 · 느긋 | [늦은 밤의 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/fd08-B.mp3)<br>M5 · close · 남성 · 중년 · 저음 · 느긋 |

<a id="g4"></a>
### 뷰티·리빙

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `st01` | 립 컬러 발색 큐레이터 | [생동감 있는 리뷰](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st01-A.mp3)<br>Vivian · bright · 여성 · 청년 · 고음 · 자연 | [차분한 색감 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st01-B.mp3)<br>F3 · soft · 여성 · 성인 · 중음 · 자연 |
| `st02` | 피부에 닿는 제형 큐레이터 | [촉감을 낮게 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st02-A.mp3)<br>F5 · air · 여성 · 성인 · 중음 · 느긋 | [가까이 털어놓는 감탄](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st02-B.mp3)<br>Sohee · close · 여성 · 청년 · 고음 · 자연 |
| `st03` | 출근 룩 전환 큐레이터 | [반응을 이끄는 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st03-A.mp3)<br>F2 · ask · 여성 · 청년 · 고음 · 경쾌 | [슬쩍 확인하는 어조](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st03-B.mp3)<br>Aiden · know · 남성 · 청년 · 중음 · 자연 |
| `st04` | 재단하는 손 큐레이터 | [장인다운 한 문장](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st04-A.mp3)<br>Ryan · signature · 남성 · 중년 · 저음 · 느긋 | [관찰자의 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st04-B.mp3)<br>F4 · story · 여성 · 성인 · 중음 · 자연 |
| `st05` | 침구와 아침 햇살 큐레이터 | [기억 속 아침](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st05-A.mp3)<br>F3 · slow · 여성 · 성인 · 중음 · 느긋 | [편안한 생활 후기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st05-B.mp3)<br>M4 · warm · 남성 · 성인 · 저음 · 자연 |
| `st06` | 수납 정리 전후 큐레이터 | [짧고 빠른 팁](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st06-A.mp3)<br>M3 · quick · 남성 · 청년 · 저음 · 경쾌 | [직접 해 보는 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st06-B.mp3)<br>F1 · guide · 여성 · 성인 · 고음 · 자연 |
| `st07` | 홈 조명의 변화 큐레이터 | [긴장이 풀리는 저녁](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st07-A.mp3)<br>Sohee · relief · 여성 · 성인 · 고음 · 느긋 | [고른 호흡의 저음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st07-B.mp3)<br>M2 · close · 남성 · 중년 · 저음 · 자연 |
| `st08` | 세탁 후 촉감 큐레이터 | [의외라는 가벼운 감탄](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st08-A.mp3)<br>Serena · react · 여성 · 청년 · 고음 · 자연 | [만족감을 누른 미소](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/st08-B.mp3)<br>F5 · smile · 여성 · 중년 · 중음 · 자연 |

<a id="g5"></a>
### 건축·공간

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `ar01` | 좁은 현관 뒤의 반전 에디터 | [선을 살린 매거진 톤](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar01-A.mp3)<br>F3 · clean · 여성 · 성인 · 중음 · 자연 | [공간을 따라가는 저음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar01-B.mp3)<br>Ryan · story · 남성 · 중년 · 중음 · 자연 |
| `ar02` | 평면도 위의 동선 에디터 | [설계자의 짧은 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar02-A.mp3)<br>M4 · guide · 남성 · 청년 · 저음 · 자연 | [함께 걷는 시선](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar02-B.mp3)<br>Vivian · link · 여성 · 성인 · 고음 · 자연 |
| `ar03` | 천창과 그림자 에디터 | [빛을 지켜보는 독백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar03-A.mp3)<br>Sohee · cinema · 여성 · 성인 · 고음 · 느긋 | [낮고 느린 시선](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar03-B.mp3)<br>M5 · slow · 남성 · 중년 · 저음 · 느긋 |
| `ar04` | 철거 전과 후 에디터 | [짧게 확인하는 변화](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar04-A.mp3)<br>M1 · firm · 남성 · 성인 · 저음 · 자연 | [반전을 꺼내는 도입](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar04-B.mp3)<br>F4 · hook · 여성 · 청년 · 중음 · 경쾌 |
| `ar05` | 월세 방 체크 에디터 | [차분한 실전 팁](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar05-A.mp3)<br>F5 · guide · 여성 · 성인 · 중음 · 자연 | [옆에서 챙겨 주는 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar05-B.mp3)<br>Aiden · service · 남성 · 청년 · 저음 · 자연 |
| `ar06` | 자재의 결 에디터 | [목수의 소박한 대답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar06-A.mp3)<br>Uncle_Fu · warm · 남성 · 중년 · 중음 · 느긋 | [설계 의도를 전하는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar06-B.mp3)<br>F3 · story · 여성 · 성인 · 중음 · 자연 |
| `ar07` | 옛 건물의 새 쓰임 에디터 | [오래된 도시의 기록](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar07-A.mp3)<br>F4 · cinema · 여성 · 중년 · 중음 · 느긋 | [단정한 건축 리포트](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar07-B.mp3)<br>Ryan · clean · 남성 · 성인 · 중음 · 자연 |
| `ar08` | 퇴근 뒤의 작은 집 에디터 | [작은 자랑을 건네듯](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar08-A.mp3)<br>Ono_Anna · close · 여성 · 청년 · 고음 · 느긋 | [친근한 집주인](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ar08-B.mp3)<br>M3 · smile · 남성 · 청년 · 저음 · 자연 |

<a id="g6"></a>
### 여행·라이프

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `tr01` | 기차 여행의 출발 여행자 | [빠른 여행 일기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr01-A.mp3)<br>F2 · bright · 여성 · 청년 · 고음 · 경쾌 | [혼자 떠나는 아침](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr01-B.mp3)<br>M5 · story · 남성 · 성인 · 저음 · 자연 |
| `tr02` | 낯선 골목의 발견 여행자 | [발걸음에 맞춘 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr02-A.mp3)<br>Aiden · ask · 남성 · 청년 · 저음 · 자연 | [가이드의 산뜻한 권유](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr02-B.mp3)<br>F1 · link · 여성 · 성인 · 고음 · 자연 |
| `tr03` | 비 때문에 바뀐 일정 여행자 | [체념 섞인 농담](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr03-A.mp3)<br>M3 · dry · 남성 · 청년 · 저음 · 자연 | [웃음으로 넘긴 난감함](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr03-B.mp3)<br>Serena · caught · 여성 · 청년 · 고음 · 자연 |
| `tr04` | 파도 앞의 잠시 멈춤 여행자 | [잔물결처럼 낮은 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr04-A.mp3)<br>Sohee · air · 여성 · 성인 · 중음 · 느긋 | [꾸밈없는 감상](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr04-B.mp3)<br>M4 · soft · 남성 · 성인 · 저음 · 자연 |
| `tr05` | 숙소 첫인상 여행자 | [숨이 살짝 오른 순간](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr05-A.mp3)<br>Vivian · react · 여성 · 청년 · 고음 · 자연 | [가볍게 덧붙인 후기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr05-B.mp3)<br>M3 · smile · 남성 · 청년 · 저음 · 자연 |
| `tr06` | 길을 잃은 날 여행자 | [뒤늦은 깨달음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr06-A.mp3)<br>M3 · dry · 남성 · 청년 · 저음 · 자연 | [민망하게 실토하는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr06-B.mp3)<br>F2 · caught · 여성 · 청년 · 고음 · 경쾌 |
| `tr07` | 시골 장터 사람들 여행자 | [단골 어른의 기억](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr07-A.mp3)<br>Uncle_Fu · elder · 남성 · 시니어 · 저음 · 느긋 | [주민의 익숙한 이야기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr07-B.mp3)<br>F5 · story · 여성 · 중년 · 중음 · 느긋 |
| `tr08` | 여행 끝의 독백 여행자 | [뒤늦게 꺼내는 회상](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr08-A.mp3)<br>M2 · slow · 남성 · 중년 · 저음 · 느긋 | [남겨 둔 짧은 작별](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/tr08-B.mp3)<br>Ono_Anna · soft · 여성 · 청년 · 고음 · 자연 |

<a id="g7"></a>
### 다큐·교양

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `dc01` | 자연 다큐의 새벽 해설자 | [깊고 넓은 관찰](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc01-A.mp3)<br>M5 · cinema · 남성 · 중년 · 저음 · 느긋 | [숲 가까이에서 건넨 이야기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc01-B.mp3)<br>Sohee · story · 여성 · 성인 · 고음 · 자연 |
| `dc02` | 시간을 거슬러 해설자 | [절제한 역사 기록](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc02-A.mp3)<br>F3 · cinema · 여성 · 중년 · 중음 · 느긋 | [마을 어른의 기억](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc02-B.mp3)<br>M5 · elder · 남성 · 시니어 · 저음 · 느긋 |
| `dc03` | 우주의 스케일 해설자 | [깊은 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc03-A.mp3)<br>M4 · ask · 남성 · 성인 · 저음 · 느긋 | [과학 교실의 첫 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc03-B.mp3)<br>F1 · ask · 여성 · 청년 · 고음 · 자연 |
| `dc04` | 박물관 작품 안내 해설자 | [부드러운 도슨트](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc04-A.mp3)<br>F5 · guide · 여성 · 성인 · 중음 · 느긋 | [또렷한 위치 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc04-B.mp3)<br>M1 · guide · 남성 · 성인 · 저음 · 느긋 |
| `dc05` | 인물 다큐 초상 해설자 | [사실을 지켜보는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc05-A.mp3)<br>M2 · clean · 남성 · 중년 · 저음 · 자연 | [인물 곁으로 다가가는 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc05-B.mp3)<br>Vivian · close · 여성 · 성인 · 고음 · 자연 |
| `dc06` | 손끝의 공정 해설자 | [기술자의 담백한 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc06-A.mp3)<br>M4 · guide · 남성 · 성인 · 저음 · 자연 | [다음 공정으로 잇는 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc06-B.mp3)<br>F4 · link · 여성 · 성인 · 중음 · 경쾌 |
| `dc07` | 사라지는 기록 해설자 | [말을 아끼는 추모](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc07-A.mp3)<br>Sohee · slow · 여성 · 중년 · 고음 · 느긋 | [객관적인 낮은 어조](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc07-B.mp3)<br>M5 · soft · 남성 · 성인 · 저음 · 느긋 |
| `dc08` | 과학 실험의 반전 해설자 | [결과만 또렷하게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc08-A.mp3)<br>M1 · firm · 남성 · 성인 · 중음 · 자연 | [발견한 순간의 생기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dc08-B.mp3)<br>Serena · react · 여성 · 청년 · 고음 · 자연 |

<a id="g8"></a>
### 뉴스·리포트

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `nw01` | 헤드라인 한 문장 앵커 | [단정한 데스크 톤](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw01-A.mp3)<br>F4 · firm · 여성 · 성인 · 고음 · 자연 | [안정된 브리핑](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw01-B.mp3)<br>M1 · clean · 남성 · 중년 · 중음 · 자연 |
| `nw02` | 그래프의 전환점 앵커 | [논리적인 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw02-A.mp3)<br>M4 · numbers · 남성 · 성인 · 저음 · 자연 | [수치를 따라가는 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw02-B.mp3)<br>F4 · guide · 여성 · 성인 · 중음 · 자연 |
| `nw03` | 예보와 생활 정보 앵커 | [깔끔한 예보 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw03-A.mp3)<br>F1 · clean · 여성 · 성인 · 고음 · 자연 | [부드러운 생활 정보](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw03-B.mp3)<br>M2 · service · 남성 · 중년 · 저음 · 느긋 |
| `nw04` | 행사장 현장 연결 앵커 | [현장의 큰 발성](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw04-A.mp3)<br>Eric · bright · 남성 · 청년 · 고음 · 자연 | [호흡이 짧은 리포트](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw04-B.mp3)<br>F2 · firm · 여성 · 청년 · 고음 · 경쾌 |
| `nw05` | 팩트 확인 앵커 | [원칙을 짚는 낮은 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw05-A.mp3)<br>M5 · firm · 남성 · 중년 · 저음 · 자연 | [침착하게 바로잡기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw05-B.mp3)<br>F3 · guide · 여성 · 성인 · 중음 · 자연 |
| `nw06` | 교통 시간 변경 앵커 | [시간에 힘을 둔 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw06-A.mp3)<br>M1 · numbers · 남성 · 성인 · 중음 · 자연 | [군더더기 없는 정보](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw06-B.mp3)<br>F4 · numbers · 여성 · 성인 · 중음 · 경쾌 |
| `nw07` | 문화 소식 앵커 | [밝은 소식 전달](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw07-A.mp3)<br>Serena · smile · 여성 · 청년 · 고음 · 경쾌 | [차분한 주말 제안](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw07-B.mp3)<br>M4 · bright · 남성 · 성인 · 저음 · 자연 |
| `nw08` | 시황 정리의 끝 앵커 | [고른 종결음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw08-A.mp3)<br>F3 · soft · 여성 · 성인 · 중음 · 자연 | [낮게 닫는 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/nw08-B.mp3)<br>M2 · signature · 남성 · 중년 · 저음 · 느긋 |

<a id="g9"></a>
### 강의·튜토리얼

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `ed01` | 첫 수업의 질문 선생님 | [긴장을 푸는 도입](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed01-A.mp3)<br>F1 · ask · 여성 · 성인 · 고음 · 자연 | [먼저 겪어 본 선배](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed01-B.mp3)<br>Aiden · know · 남성 · 청년 · 중음 · 자연 |
| `ed02` | 화면 녹화 따라 하기 선생님 | [동작에 맞춘 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed02-A.mp3)<br>M4 · guide · 남성 · 청년 · 저음 · 자연 | [짧고 분명한 지시](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed02-B.mp3)<br>F4 · clean · 여성 · 성인 · 중음 · 경쾌 |
| `ed03` | 코드 오류 찾기 선생님 | [나란히 보는 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed03-A.mp3)<br>Vivian · guide · 여성 · 청년 · 고음 · 자연 | [부드러운 교정](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed03-B.mp3)<br>M2 · soft · 남성 · 중년 · 저음 · 느긋 |
| `ed04` | 그림 그리기 시범 선생님 | [따라 하기 좋은 호흡](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed04-A.mp3)<br>F5 · warm · 여성 · 성인 · 중음 · 느긋 | [부드러운 시범](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed04-B.mp3)<br>F1 · guide · 여성 · 청년 · 고음 · 자연 |
| `ed05` | 어린이 퀴즈 선생님 | [활기찬 놀이 선생님](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed05-A.mp3)<br>Serena · smile · 여성 · 청년 · 고음 · 자연 | [기다려 주는 진행자](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed05-B.mp3)<br>M4 · ask · 남성 · 성인 · 저음 · 자연 |
| `ed06` | 발표의 핵심 요약 선생님 | [핵심을 짚는 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed06-A.mp3)<br>M1 · firm · 남성 · 성인 · 중음 · 자연 | [차분하게 남기는 요점](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed06-B.mp3)<br>F3 · signature · 여성 · 중년 · 중음 · 느긋 |
| `ed07` | 실수 바로잡기 선생님 | [미소로 긴장 풀기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed07-A.mp3)<br>Sohee · relief · 여성 · 청년 · 고음 · 자연 | [가볍게 수습하는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed07-B.mp3)<br>M3 · warm · 남성 · 청년 · 저음 · 자연 |
| `ed08` | 어학 강의의 쉼 선생님 | [또렷한 연습 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed08-A.mp3)<br>F4 · clean · 여성 · 성인 · 고음 · 느긋 | [낮고 고른 호흡](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ed08-B.mp3)<br>M5 · guide · 남성 · 중년 · 저음 · 느긋 |

<a id="g10"></a>
### 앱·안내

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `ux01` | 파일 업로드 완료 안내원 | [반복해도 편한 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux01-A.mp3)<br>F5 · guide · 여성 · 성인 · 중음 · 자연 | [짧은 확인](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux01-B.mp3)<br>M3 · soft · 남성 · 청년 · 저음 · 자연 |
| `ux02` | 검색 결과 없음 안내원 | [자연스러운 재시도](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux02-A.mp3)<br>F1 · service · 여성 · 청년 · 고음 · 자연 | [함께 찾아보는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux02-B.mp3)<br>Aiden · ask · 남성 · 성인 · 저음 · 자연 |
| `ux03` | 연결 문제 안내 안내원 | [정확한 상태 전달](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux03-A.mp3)<br>M1 · clean · 남성 · 성인 · 중음 · 자연 | [침착한 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux03-B.mp3)<br>F3 · soft · 여성 · 중년 · 중음 · 자연 |
| `ux04` | 승강기 안내 안내원 | [또렷한 층수](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux04-A.mp3)<br>F4 · numbers · 여성 · 성인 · 중음 · 자연 | [낮은 공공 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux04-B.mp3)<br>M2 · firm · 남성 · 중년 · 저음 · 느긋 |
| `ux05` | 주문 번호 호명 안내원 | [먼 자리까지 보낼 공지](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux05-A.mp3)<br>M1 · numbers · 남성 · 성인 · 중음 · 자연 | [숫자를 살린 호명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux05-B.mp3)<br>F1 · firm · 여성 · 성인 · 고음 · 자연 |
| `ux06` | 예약 임박 알림 안내원 | [침착한 남은 시간](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux06-A.mp3)<br>F3 · numbers · 여성 · 성인 · 중음 · 자연 | [가볍게 건네는 알림](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux06-B.mp3)<br>M4 · guide · 남성 · 청년 · 저음 · 경쾌 |
| `ux07` | 무인 결제 영수증 안내원 | [차분하고 짧은 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux07-A.mp3)<br>F5 · ask · 여성 · 성인 · 중음 · 자연 | [공손한 매장 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux07-B.mp3)<br>M2 · service · 남성 · 중년 · 저음 · 느긋 |
| `ux08` | 음성 비서의 작별 안내원 | [조용한 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux08-A.mp3)<br>F5 · soft · 여성 · 성인 · 중음 · 느긋 | [억양을 낮춘 응답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/ux08-B.mp3)<br>M5 · warm · 남성 · 성인 · 저음 · 느긋 |

<a id="g11"></a>
### 기업·서비스

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `co01` | 고객센터 첫인사 상담사 | [밝게 받는 첫 통화](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co01-A.mp3)<br>F1 · service · 여성 · 성인 · 고음 · 자연 | [상대에게 맞추는 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co01-B.mp3)<br>Aiden · warm · 남성 · 청년 · 중음 · 자연 |
| `co02` | 불편 접수 사과 상담사 | [절제된 사과](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co02-A.mp3)<br>M5 · service · 남성 · 중년 · 저음 · 느긋 | [공감하는 한 문장](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co02-B.mp3)<br>Sohee · worry · 여성 · 성인 · 고음 · 자연 |
| `co03` | 상담 내용 확인 상담사 | [일정 복창](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co03-A.mp3)<br>Vivian · ask · 여성 · 청년 · 고음 · 자연 | [차분한 재확인](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co03-B.mp3)<br>M1 · service · 남성 · 성인 · 저음 · 느긋 |
| `co04` | 채용 영상의 동료 팀원 | [신입의 솔직한 회고](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co04-A.mp3)<br>M3 · story · 남성 · 청년 · 저음 · 자연 | [동료의 밝은 경험담](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co04-B.mp3)<br>Serena · smile · 여성 · 청년 · 고음 · 자연 |
| `co05` | 회사의 첫 제품 창업자 | [창업자가 돌아본 시작](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co05-A.mp3)<br>Uncle_Fu · slow · 남성 · 중년 · 저음 · 느긋 | [대표의 담백한 이야기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co05-B.mp3)<br>F3 · story · 여성 · 성인 · 중음 · 느긋 |
| `co06` | 회의 중 반대 의견 팀장 | [온도를 낮춘 반박](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co06-A.mp3)<br>F3 · firm · 여성 · 중년 · 중음 · 느긋 | [조심스러운 이견](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co06-B.mp3)<br>Ryan · guard · 남성 · 성인 · 저음 · 자연 |
| `co07` | 행사 개막 선언 사회자 | [안정적인 무대 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co07-A.mp3)<br>M1 · bright · 남성 · 성인 · 중음 · 자연 | [또렷하게 여는 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co07-B.mp3)<br>Vivian · firm · 여성 · 청년 · 고음 · 자연 |
| `co08` | 동료에게 보내는 감사 팀원 | [조용히 건네는 진심](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co08-A.mp3)<br>F5 · warm · 여성 · 성인 · 중음 · 자연 | [한숨 놓은 동료](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/co08-B.mp3)<br>Aiden · relief · 남성 · 청년 · 중음 · 자연 |

<a id="g12"></a>
### 스포츠·아웃도어

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `sp01` | 출발선의 정적 중계자 | [긴박한 정적](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp01-A.mp3)<br>M5 · guard · 남성 · 중년 · 저음 · 느긋 | [정보만 던지는 중계](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp01-B.mp3)<br>F4 · clean · 여성 · 성인 · 고음 · 자연 |
| `sp02` | 역전 한 걸음 중계자 | [숨 가쁜 현장 중계](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp02-A.mp3)<br>Eric · urgent · 남성 · 청년 · 고음 · 경쾌 | [빠른 반전 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp02-B.mp3)<br>F2 · hook · 여성 · 청년 · 고음 · 경쾌 |
| `sp03` | 하이라이트 복기 중계자 | [경기 뒤의 분석](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp03-A.mp3)<br>M2 · link · 남성 · 중년 · 저음 · 자연 | [숨겨진 장면 짚기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp03-B.mp3)<br>Sohee · story · 여성 · 성인 · 고음 · 자연 |
| `sp04` | 러닝 동료의 격려 페이스메이커 | [곁을 지키는 친구](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp04-A.mp3)<br>M3 · warm · 남성 · 청년 · 저음 · 자연 | [가볍게 끌어 주는 응원](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp04-B.mp3)<br>Serena · bright · 여성 · 청년 · 고음 · 자연 |
| `sp05` | 경기 뒤 라커룸 선수 | [삼키듯 꺼내는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp05-A.mp3)<br>Sohee · worry · 여성 · 청년 · 고음 · 느긋 | [힘을 뺀 뒤늦은 고백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp05-B.mp3)<br>M4 · slow · 남성 · 청년 · 저음 · 자연 |
| `sp06` | 러닝화의 접지 리뷰어 | [기록에 가까운 평가](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp06-A.mp3)<br>M1 · clean · 남성 · 성인 · 중음 · 자연 | [빠르게 요약한 후기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp06-B.mp3)<br>Vivian · firm · 여성 · 청년 · 고음 · 경쾌 |
| `sp07` | 능선에 올라서며 등산객 | [벅찬 발견](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp07-A.mp3)<br>Ono_Anna · react · 여성 · 청년 · 고음 · 자연 | [조용한 성취감](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp07-B.mp3)<br>M5 · warm · 남성 · 중년 · 저음 · 느긋 |
| `sp08` | 다시 연습하는 사람 선수 | [조용한 결의](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp08-A.mp3)<br>F3 · signature · 여성 · 성인 · 중음 · 느긋 | [인터뷰처럼 솔직하게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/sp08-B.mp3)<br>Aiden · story · 남성 · 청년 · 저음 · 자연 |

<a id="g13"></a>
### 릴스·예능

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `rl01` | 결과부터 보여 주기 크리에이터 | [시작부터 툭 던지기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl01-A.mp3)<br>M3 · hook · 남성 · 청년 · 저음 · 경쾌 | [눈을 크게 뜬 발견](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl01-B.mp3)<br>Vivian · react · 여성 · 청년 · 고음 · 자연 |
| `rl02` | 세 번 봐야 보이는 것 크리에이터 | [아는 사람만 보는 힌트](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl02-A.mp3)<br>Serena · ask · 여성 · 청년 · 고음 · 자연 | [장난스러운 확인](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl02-B.mp3)<br>M4 · know · 남성 · 청년 · 저음 · 자연 |
| `rl03` | 기대와 현실 크리에이터 | [차갑게 꺼낸 변명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl03-A.mp3)<br>F3 · dry · 여성 · 성인 · 중음 · 자연 | [민망함을 숨기지 못한 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl03-B.mp3)<br>Dylan · caught · 남성 · 청년 · 중음 · 자연 |
| `rl04` | 입 밖에 나온 속마음 크리에이터 | [예상 못 한 현실](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl04-A.mp3)<br>M3 · react · 남성 · 청년 · 저음 · 경쾌 | [혼잣말 같은 반응](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl04-B.mp3)<br>Sohee · caught · 여성 · 청년 · 고음 · 자연 |
| `rl05` | 과장 없는 꿀팁 크리에이터 | [동작에 붙는 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl05-A.mp3)<br>F2 · quick · 여성 · 청년 · 고음 · 경쾌 | [요점만 남긴 소개](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl05-B.mp3)<br>M1 · firm · 남성 · 성인 · 저음 · 자연 |
| `rl06` | 먹방 심판 크리에이터 | [진지한 심사평](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl06-A.mp3)<br>Eric · dry · 남성 · 성인 · 고음 · 자연 | [조용히 던진 반문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl06-B.mp3)<br>F5 · know · 여성 · 성인 · 중음 · 자연 |
| `rl07` | 카운트 직전 실수 크리에이터 | [급하게 확인하는 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl07-A.mp3)<br>F2 · caught · 여성 · 청년 · 중음 · 경쾌 | [뒤늦게 떠오른 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl07-B.mp3)<br>Aiden · ask · 남성 · 청년 · 중음 · 자연 |
| `rl08` | 다음 편 예고 크리에이터 | [묵직한 떡밥](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl08-A.mp3)<br>M5 · link · 남성 · 성인 · 저음 · 느긋 | [재빨리 여는 다음 얘기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/rl08-B.mp3)<br>Serena · hook · 여성 · 청년 · 고음 · 경쾌 |

<a id="g14"></a>
### 미스터리·긴장

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `my01` | 문 앞의 기척 목격자 | [숨죽여 알리는 기척](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my01-A.mp3)<br>Sohee · whisper · 여성 · 청년 · 고음 · 느긋 | [낮고 신중한 경고](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my01-B.mp3)<br>M5 · guard · 남성 · 성인 · 저음 · 자연 |
| `my02` | 알리바이의 모순 형사 | [답을 아는 사람의 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my02-A.mp3)<br>Ryan · know · 남성 · 중년 · 저음 · 느긋 | [냉정하게 좁혀 가는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my02-B.mp3)<br>F3 · firm · 여성 · 성인 · 중음 · 자연 |
| `my03` | 사라진 기록 목격자 | [사실만 전하는 증언](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my03-A.mp3)<br>M2 · cinema · 남성 · 중년 · 저음 · 느긋 | [수상함을 알아챈 순간](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my03-B.mp3)<br>Vivian · guard · 여성 · 청년 · 중음 · 자연 |
| `my04` | 손전등이 꺼질 때 목격자 | [흔들리지만 침착한 동료](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my04-A.mp3)<br>Aiden · worry · 남성 · 청년 · 중음 · 자연 | [행동을 멈추게 하는 외침](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my04-B.mp3)<br>F4 · urgent · 여성 · 성인 · 중음 · 경쾌 |
| `my05` | 녹음기에 남은 말 목격자 | [믿기지 않는 독백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my05-A.mp3)<br>Ono_Anna · guard · 여성 · 청년 · 고음 · 느긋 | [오히려 침착한 진술](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my05-B.mp3)<br>M4 · dry · 남성 · 성인 · 저음 · 자연 |
| `my06` | 같은 시간에 울린 전화 목격자 | [조심스러운 회상](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my06-A.mp3)<br>F3 · slow · 여성 · 성인 · 중음 · 느긋 | [일지 읽듯 명료하게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my06-B.mp3)<br>M1 · numbers · 남성 · 중년 · 중음 · 자연 |
| `my07` | 예고편의 최후통첩 추적자 | [눌러 말하는 최후통첩](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my07-A.mp3)<br>M5 · angry · 남성 · 중년 · 저음 · 느긋 | [감정을 감춘 결단](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my07-B.mp3)<br>Sohee · firm · 여성 · 성인 · 고음 · 자연 |
| `my08` | 안심한 뒤의 반전 목격자 | [뒤늦게 전하는 착각](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my08-A.mp3)<br>F5 · relief · 여성 · 성인 · 중음 · 느긋 | [사연을 감춘 회상](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/my08-B.mp3)<br>Uncle_Fu · slow · 남성 · 시니어 · 저음 · 느긋 |

<a id="g15"></a>
### 게임·판타지

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `gm01` | 문을 여는 주문 캐릭터 | [장엄한 소환](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm01-A.mp3)<br>M5 · cinema · 남성 · 중년 · 저음 · 느긋 | [낮은 음의 주문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm01-B.mp3)<br>F3 · air · 여성 · 중년 · 중음 · 느긋 |
| `gm02` | 파티원 긴급 호출 동료 | [순간을 포착한 외침](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm02-A.mp3)<br>Eric · urgent · 남성 · 청년 · 고음 · 경쾌 | [반 박자 빠른 신호](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm02-B.mp3)<br>F2 · urgent · 여성 · 청년 · 고음 · 경쾌 |
| `gm03` | 첫 퀘스트를 주는 상인 상인 | [상인의 여유](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm03-A.mp3)<br>M2 · elder · 남성 · 시니어 · 저음 · 느긋 | [흥정을 시작하는 말](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm03-B.mp3)<br>M3 · know · 남성 · 청년 · 저음 · 자연 |
| `gm04` | 최종 상대의 등장 라이벌 | [무게를 누른 대사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm04-A.mp3)<br>M2 · guard · 남성 · 중년 · 저음 · 느긋 | [라이벌의 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm04-B.mp3)<br>F3 · dry · 여성 · 성인 · 중음 · 자연 |
| `gm05` | 분실한 동료와의 재회 동료 | [간신히 내뱉은 안도](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm05-A.mp3)<br>Sohee · relief · 여성 · 청년 · 고음 · 느긋 | [반가움을 누른 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm05-B.mp3)<br>M5 · soft · 남성 · 중년 · 저음 · 자연 |
| `gm06` | 캐릭터 능력 소개 캐릭터 | [빠르고 단정한 공략](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm06-A.mp3)<br>M1 · guide · 남성 · 성인 · 중음 · 경쾌 | [조건을 짚어 주는 진행](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm06-B.mp3)<br>F4 · guide · 여성 · 성인 · 중음 · 자연 |
| `gm07` | 승리 결과창 캐릭터 | [가벼운 축하의 탄성](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm07-A.mp3)<br>Serena · react · 여성 · 청년 · 고음 · 경쾌 | [팀원의 밝은 환호](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm07-B.mp3)<br>M3 · bright · 남성 · 청년 · 저음 · 자연 |
| `gm08` | 엔딩 뒤의 독백 캐릭터 | [담담한 엔딩 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm08-A.mp3)<br>M5 · story · 남성 · 성인 · 저음 · 느긋 | [아직 떠나지 못한 시선](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/gm08-B.mp3)<br>Ono_Anna · slow · 여성 · 청년 · 고음 · 느긋 |

<a id="g16"></a>
### 감정 연기

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `dr01` | 늦은 사과 배우 | [자책하는 고백](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr01-A.mp3)<br>Sohee · worry · 여성 · 청년 · 고음 · 느긋 | [담담한 사과](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr01-B.mp3)<br>M4 · soft · 남성 · 성인 · 저음 · 자연 |
| `dr02` | 억눌린 화 배우 | [낮은 추궁](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr02-A.mp3)<br>F3 · angry · 여성 · 중년 · 중음 · 자연 | [무거운 반문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr02-B.mp3)<br>M2 · angry · 남성 · 성인 · 저음 · 느긋 |
| `dr03` | 무사히 도착 배우 | [벅찬 반가움](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr03-A.mp3)<br>Serena · relief · 여성 · 청년 · 중음 · 느긋 | [친구의 안심](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr03-B.mp3)<br>M3 · relief · 남성 · 청년 · 저음 · 자연 |
| `dr04` | 이별하는 역 배우 | [담담한 이별](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr04-A.mp3)<br>F5 · slow · 여성 · 성인 · 중음 · 느긋 | [무거운 작별](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr04-B.mp3)<br>Ryan · soft · 남성 · 중년 · 저음 · 느긋 |
| `dr05` | 첫 고백 배우 | [수줍은 마음](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr05-A.mp3)<br>Ono_Anna · close · 여성 · 청년 · 고음 · 느긋 | [어색한 용기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr05-B.mp3)<br>M3 · caught · 남성 · 청년 · 저음 · 자연 |
| `dr06` | 합격 소식 배우 | [터지는 기쁨](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr06-A.mp3)<br>F2 · react · 여성 · 청소년 · 고음 · 경쾌 | [들뜬 소식](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr06-B.mp3)<br>Aiden · bright · 남성 · 청년 · 중음 · 자연 |
| `dr07` | 친구의 위로 배우 | [믿음직한 위로](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr07-A.mp3)<br>M5 · warm · 남성 · 성인 · 저음 · 느긋 | [조용한 위로](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr07-B.mp3)<br>F5 · warm · 여성 · 성인 · 중음 · 느긋 |
| `dr08` | 결심한 밤 배우 | [뚜렷한 의지](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr08-A.mp3)<br>F4 · firm · 여성 · 성인 · 중음 · 자연 | [묵직한 다짐](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/dr08-B.mp3)<br>M2 · signature · 남성 · 중년 · 저음 · 느긋 |

<a id="g17"></a>
### 가족·낭독

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `bk01` | 아이의 발견 이야기꾼 | [아이 역의 발견](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk01-A.mp3)<br>F2 · little · 여성 · 아역 · 고음 · 자연 | [신난 목소리](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk01-B.mp3)<br>Serena · little · 여성 · 아역 · 고음 · 자연 |
| `bk02` | 하굣길 이야기꾼 | [가벼운 제안](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk02-A.mp3)<br>F1 · ask · 여성 · 청소년 · 중음 · 자연 | [친한 친구](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk02-B.mp3)<br>M3 · smile · 남성 · 청소년 · 저음 · 경쾌 |
| `bk03` | 동화 첫 장 이야기꾼 | [잠자리 동화](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk03-A.mp3)<br>F5 · story · 여성 · 성인 · 중음 · 느긋 | [옛날이야기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk03-B.mp3)<br>M2 · elder · 남성 · 시니어 · 저음 · 느긋 |
| `bk04` | 부모의 마중 이야기꾼 | [아빠의 환영](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk04-A.mp3)<br>M5 · warm · 남성 · 중년 · 저음 · 자연 | [엄마의 미소](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk04-B.mp3)<br>F3 · warm · 여성 · 중년 · 중음 · 자연 |
| `bk05` | 오래된 편지 이야기꾼 | [할아버지의 기억](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk05-A.mp3)<br>Uncle_Fu · elder · 남성 · 시니어 · 저음 · 느긋 | [할머니의 편지](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk05-B.mp3)<br>F5 · elder · 여성 · 시니어 · 중음 · 느긋 |
| `bk06` | 소설 한 구절 이야기꾼 | [긴 회상](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk06-A.mp3)<br>M2 · slow · 남성 · 중년 · 저음 · 느긋 | [시선만 남긴 낭독](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk06-B.mp3)<br>F3 · clean · 여성 · 성인 · 중음 · 자연 |
| `bk07` | 동화 속 장난 이야기꾼 | [장난꾸러기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk07-A.mp3)<br>Serena · little · 여성 · 아역 · 고음 · 자연 | [깜짝 놀란 동물](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk07-B.mp3)<br>F2 · react · 여성 · 아역 · 고음 · 경쾌 |
| `bk08` | 밤 인사 이야기꾼 | [조용한 작별](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk08-A.mp3)<br>Sohee · air · 여성 · 성인 · 고음 · 느긋 | [다정한 마침](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/bk08-B.mp3)<br>M4 · soft · 남성 · 성인 · 저음 · 느긋 |

<a id="g18"></a>
### 대화·인터뷰

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `du01` | 게스트의 첫 답 대화 상대 | [담백한 대담](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du01-A.mp3)<br>F1 / M5 · ask / story · 여성 / 남성 · 청년 / 중년 · 혼합 · 느긋 | [방송 인터뷰](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du01-B.mp3)<br>M1 / F3 · clean / soft · 남성 / 여성 · 성인 / 성인 · 혼합 · 자연 |
| `du02` | 친구의 지각 대화 상대 | [빠른 주고받기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du02-A.mp3)<br>M3 / F2 · ask / dry · 남성 / 여성 · 청년 / 청년 · 혼합 · 경쾌 | [무심한 대답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du02-B.mp3)<br>F5 / M4 · know / dry · 여성 / 남성 · 성인 / 청년 · 혼합 · 자연 |
| `du03` | 가족 저녁 대화 상대 | [생활 대화](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du03-A.mp3)<br>F3 / M3 · warm / smile · 여성 / 남성 · 중년 / 청년 · 혼합 · 자연 | [낮은 저녁 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du03-B.mp3)<br>M5 / F1 · ask / warm · 남성 / 여성 · 중년 / 청년 · 혼합 · 자연 |
| `du04` | 가게 안 주문 대화 상대 | [또렷한 응대](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du04-A.mp3)<br>F1 / M4 · service / soft · 여성 / 남성 · 성인 / 청년 · 혼합 · 자연 | [여유로운 응대](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du04-B.mp3)<br>M2 / F5 · guide / warm · 남성 / 여성 · 중년 / 성인 · 혼합 · 느긋 |
| `du05` | 비밀을 들킨 순간 대화 상대 | [날쌘 반전](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du05-A.mp3)<br>F2 / M3 · caught / dry · 여성 / 남성 · 청년 / 청년 · 혼합 · 경쾌 | [평평한 반전](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du05-B.mp3)<br>M4 / F3 · ask / know · 남성 / 여성 · 성인 / 성인 · 혼합 · 자연 |
| `du06` | 길 안내 대화 상대 | [가벼운 길 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du06-A.mp3)<br>M3 / F1 · ask / guide · 남성 / 여성 · 청년 / 성인 · 혼합 · 자연 | [명확한 지시](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du06-B.mp3)<br>F4 / M2 · ask / firm · 여성 / 남성 · 성인 / 중년 · 혼합 · 자연 |
| `du07` | 추리극의 단서 대화 상대 | [낮은 심문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du07-A.mp3)<br>M5 / F3 · guard / clean · 남성 / 여성 · 중년 / 성인 · 혼합 · 느긋 | [조심스러운 답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du07-B.mp3)<br>F4 / M4 · firm / worry · 여성 / 남성 · 성인 / 청년 · 혼합 · 자연 |
| `du08` | 약속과 작별 대화 상대 | [긴 작별](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du08-A.mp3)<br>F5 / M2 · ask / warm · 여성 / 남성 · 청년 / 성인 · 혼합 · 느긋 | [가까운 약속](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/du08-B.mp3)<br>M4 / F2 · worry / soft · 남성 / 여성 · 청년 / 청년 · 혼합 · 자연 |

<a id="g19"></a>
### 직업·현장

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `jb01` | 한 세트 더 드려요 홈쇼핑 쇼호스트 | [차근차근 구성 소개](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb01-A.mp3)<br>F2 · guide · 여성 · 성인 · 고음 · 자연 | [보관용 · 기존 고음 연기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb01-B.mp3)<br>F2 · bright · 여성 · 성인 · 고음 · 경쾌 |
| `jb02` | 프라이팬 시연 홈쇼핑 쇼호스트 | [믿음직한 실연](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb02-A.mp3)<br>M3 · clean · 남성 · 성인 · 저음 · 자연 | [방청객에게 던지는 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb02-B.mp3)<br>M3 · react · 남성 · 성인 · 저음 · 자연 |
| `jb03` | 막판 역전 스포츠 캐스터 | [흐름을 짚는 중계](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb03-A.mp3)<br>M1 · firm · 남성 · 성인 · 저음 · 자연 | [결승선의 함성](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb03-B.mp3)<br>M1 · urgent · 남성 · 성인 · 중음 · 경쾌 |
| `jb04` | 퇴근길 신청곡 라디오 DJ | [심야의 안부](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb04-A.mp3)<br>F5 · close · 여성 · 성인 · 중음 · 느긋 | [저녁의 활기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb04-B.mp3)<br>F5 · smile · 여성 · 성인 · 중음 · 자연 |
| `jb05` | 도착 인사 항공 승무원 | [정돈된 기내 방송](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb05-A.mp3)<br>F3 · clean · 여성 · 성인 · 중음 · 자연 | [여행의 첫 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb05-B.mp3)<br>F3 · service · 여성 · 성인 · 중음 · 자연 |
| `jb06` | 오늘의 하늘 기상 캐스터 | [정오의 예보](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb06-A.mp3)<br>F4 · numbers · 여성 · 성인 · 중음 · 자연 | [나들이 소식](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb06-B.mp3)<br>F4 · bright · 여성 · 성인 · 고음 · 자연 |
| `jb07` | 마지막 한 번 헬스 트레이너 | [옆에서 잡아 주는 코치](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb07-A.mp3)<br>M4 · guide · 남성 · 성인 · 저음 · 자연 | [단체 수업의 구령](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb07-B.mp3)<br>M4 · hook · 남성 · 성인 · 중음 · 경쾌 |
| `jb08` | 경매의 마지막 호가 경매사 | [묵직한 선언](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb08-A.mp3)<br>M5 · firm · 남성 · 중년 · 저음 · 느긋 | [속도감 있는 현장](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/011/jb08-B.mp3)<br>M5 · quick · 남성 · 중년 · 저음 · 경쾌 |

<a id="g20"></a>
### 기본 콘셉트

| ID | 장면과 역할 | A | B |
|---|---|---|---|
| `premium` | 프리미엄 브랜드  | [속을 털어놓듯 가깝게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/premium-A.mp3)<br>Sohee · close | [낮게 쌓이는 무게감](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/premium-B.mp3)<br>M5 · cinema |
| `hook` | 반전 릴스  | [호기심 많은 질문](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/hook-A.mp3)<br>Serena · ask | [친구처럼 빠른 도입](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/hook-B.mp3)<br>M3 · hook |
| `product` | 제품 소개  | [명료하고 밝은 제안](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/product-A.mp3)<br>F1 · bright | [말을 건네듯 편하게](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/product-B.mp3)<br>Aiden · guide |
| `commerce` | 가격과 혜택  | [수치가 또렷한 소개](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/commerce-A.mp3)<br>F4 · numbers | [안정적인 공지](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/commerce-B.mp3)<br>M1 · firm |
| `food` | 푸드·카페  | [부드럽고 가까운 질감](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/food-A.mp3)<br>F5 · warm | [직접 맛본 듯한 감탄](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/food-B.mp3)<br>Dylan · smile |
| `beauty` | 뷰티·패션  | [차분하게 보여 주는 말투](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/beauty-A.mp3)<br>Vivian · soft | [리뷰처럼 경쾌한 말투](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/beauty-B.mp3)<br>F2 · smile |
| `architecture` | 건축 매거진  | [절제한 매거진 낭독](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/architecture-A.mp3)<br>F3 · cinema | [느긋한 저음의 해설](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/architecture-B.mp3)<br>Ryan · story |
| `documentary` | 다큐·역사  | [차분한 관찰자](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/documentary-A.mp3)<br>M5 · cinema | [담백한 이야기꾼](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/documentary-B.mp3)<br>F5 · story |
| `travel` | 여행·브이로그  | [옆에서 이야기하듯](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/travel-A.mp3)<br>Ono_Anna · warm | [꾸밈없는 여행 기록](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/travel-B.mp3)<br>M4 · story |
| `sports` | 스포츠 중계  | [현장에 가까운 반응](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/sports-A.mp3)<br>Eric · urgent | [분석형 하이라이트](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/sports-B.mp3)<br>M3 · hook |
| `trailer` | 예고편·게임  | [긴장한 주인공](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/trailer-A.mp3)<br>Ryan · guard | [묵직한 예고편](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/trailer-B.mp3)<br>M2 · cinema |
| `mystery` | 미스터리  | [조심스러운 증언](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/mystery-A.mp3)<br>Sohee · worry | [침착한 관찰](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/mystery-B.mp3)<br>F3 · close |
| `family` | 가족 드라마  | [딸과 아빠의 생활 연기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/family-A.mp3)<br>Serena / Ryan · ask / warm | [차분한 두 배역](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/family-B.mp3)<br>F1 / M5 · ask / soft |
| `comedy` | 코미디·상황극  | [떠보는 생활 대화](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/comedy-A.mp3)<br>Aiden / Sohee · dry / know | [경쾌한 캐릭터 대화](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/comedy-B.mp3)<br>M3 / F2 · dry / ask |
| `memoir` | 감성 독백  | [연륜을 담은 회상](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/memoir-A.mp3)<br>Uncle_Fu · slow | [조용한 일기](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/memoir-B.mp3)<br>F5 · slow |
| `explainer` | 강의·튜토리얼  | [친절하고 선명한 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/explainer-A.mp3)<br>F1 · guide | [부담 없는 설명](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/explainer-B.mp3)<br>M4 · guide |
| `numbers` | 뉴스·리포트  | [또박또박 읽는 브리핑](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/numbers-A.mp3)<br>M1 · numbers | [정보가 빠르게 들어오는 공지](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/numbers-B.mp3)<br>F4 · firm |
| `service` | 고객 응대  | [말을 건네는 부드러운 인사](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/service-A.mp3)<br>Serena · service | [신뢰감 있는 대답](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/service-B.mp3)<br>M4 · service |
| `app` | 앱·기기 알림  | [오래 들어도 편한 알림](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/app-A.mp3)<br>F5 · guide | [안정된 남성 안내](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/app-B.mp3)<br>M4 · guide |
| `interview` | 인터뷰·팟캐스트  | [질문과 건조한 한마디](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/interview-A.mp3)<br>Vivian / Aiden · ask / dry | [정돈된 스튜디오 톤](https://raw.githubusercontent.com/hibi89/IL-LABS-VOICE/main/audio/010/interview-B.mp3)<br>F5 / M1 · ask / clean |
