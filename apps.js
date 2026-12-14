/* =========================================================
   📌 여기만 고치면 사이트 내용이 바뀝니다!
   - SITE: 사이트 이름, 소개 문구
   - CATEGORIES: 카테고리(분류) 목록
   - APPS: 웹앱 목록 (새 앱은 맨 위에 복사해서 추가하세요)
   ========================================================= */

const SITE = {
  name: "쭈니쌤의 웹앱 아카이브",          // 사이트 이름 (나중에 바꾸세요)
  logo: "웹",                             // 왼쪽 위 네모 안 글자 (한 글자 추천)
  eyebrow: "도덕 수업 · 학급 운영 웹앱",   // 제목 위 작은 글씨
  url: "https://mongdang.jjunforyou.workers.dev",  // 사이트 주소 (QR 코드 아래에 표시)
  intro: "수업과 학급 운영에 바로 쓰는 웹앱을 나눕니다. 둘러보는 데 로그인은 필요 없어요.",
};

const CATEGORIES = [
  // id: 영어 이름(바꾸지 않는 것이 좋아요), name: 화면에 보이는 이름, slots: 첫 화면 칸 수
  { id: "subject", name: "도덕교과 수업용 웹앱", slots: 6 },
  { id: "class",   name: "학급관리용 웹앱",  slots: 6 },
];

const APPS = [
  /* ---- 새 앱 추가 방법: 아래 { ... }, 한 덩어리를 복사해서 맨 위에 붙이고 내용을 바꾸세요 ----
  {
    title: "앱 이름",
    category: "subject",            // 위 CATEGORIES 의 id 중 하나
    tag: "도덕 · 단원",              // 카드 위 작은 초록 글씨
    url: "https://내-앱-주소",       // 카드를 누르면 열릴 주소
    image: "images/파일이름.png",    // 썸네일 (없으면 "" 로 두면 자동 표지가 생겨요)
    date: "2026-11-21",             // 올린 날짜 (최신순 정렬에 쓰여요)
    keywords: "검색에 걸릴 단어들",
    note: "",                       // (선택) 제목 아래 작은 안내 글씨. 필요 없으면 지워도 돼요
  },
  ------------------------------------------------------------------------------------- */

  {
    title: "무지개 웨딩홀의 축사",
    category: "subject",
    tag: "도덕 · 영화로 만나는 다문화 사회",
    url: "games/colorful-wedding/",
    image: "images/colorful-wedding.jpg",
    date: "2026-12-14",
    keywords: "방탈출 다문화 컬러풀 웨딩즈 영화 문화 다양성 편견 차별 고정관념 문화 상대주의 공존 게임 45분 비밀번호",
    note: "🔒 입장 비밀번호 필요 (선생님께 받기)",
  },

  {
    title: "JSA 세트장의 마지막 밤",
    category: "subject",
    tag: "도덕 · 영화로 만나는 통일",
    url: "games/jsa-set/",
    image: "images/jsa-set.png",
    date: "2026-11-24",
    keywords: "방탈출 통일 공동경비구역 JSA 영화 판문점 분단 평화 중3 게임 45분 비밀번호",
    note: "🔒 입장 비밀번호 필요 (선생님께 받기)",
  },

  {
    title: "끊어진 철길, 평화역의 마지막 열차",
    category: "subject",
    tag: "도덕 · 북한 이해와 통일",
    url: "games/peace-station/",
    image: "images/peace-station.png",
    date: "2026-11-21",
    keywords: "방탈출 통일 북한 이해 이산가족 북한이탈주민 평화 중3 게임",
  },

];
