<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>· ──⋆｡˚☆˚｡⋆── ·</title>

  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>

  <!-- Fallback 웹폰트 (네모반듯한 레트로/기하학적 고딕 계열) -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/galmuri@latest/dist/galmuri.css" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" />

  <style>
    /* =====================================================
       폰트 설정: 디스이즈페이웨이 네모반듯체 최우선 선언
       (로컬 설치 또는 추후 폰트 파일 URL을 src에 연결 가능)
    ===================================================== */
    @font-face {
      font-family: 'ThisIsPaywayNemo';
      src:
        local('디스이즈페이웨이 네모반듯체'),
        local('ThisIsPayway 네모반듯체'),
        local('ThisIsPayway-Nemo');
      font-display: swap;
    }

    @font-face {
      font-family: 'DungGeunMo';
      src: url('https://fastly.jsdelivr.net/gh/projectnoonnu/noonfonts_six@1.2/DungGeunMo.woff') format('woff');
      font-weight: normal;
      font-style: normal;
      font-display: swap;
    }

    :root {
      --font-cosmic: 'ThisIsPaywayNemo', 'Galmuri11', 'DungGeunMo', 'Pretendard', system-ui, sans-serif;
    }

    * {
      box-sizing: border-box;
    }

    body {
      font-family: var(--font-cosmic);
      background: radial-gradient(ellipse at 20% 0%, #1e1b4b 0%, #090d1f 48%, #03040b 100%);
      color: #f1f5f9;
      min-height: 100vh;
      overflow-x: hidden;
      letter-spacing: -0.01em;
    }

    /* 우주 배경 캔버스 */
    #spaceCanvas {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 0;
      pointer-events: none;
    }

    /* 그리기 모드 활성화 시 캔버스 및 커서 처리 */
    body.draw-mode-active {
      cursor: crosshair;
      user-select: none;
    }
    body.draw-mode-active #appContainer {
      pointer-events: none;
      opacity: 0.42;
      transition: opacity 0.25s ease;
    }
    #appContainer {
      transition: opacity 0.25s ease;
    }
    .drawing-cursor {
      cursor: crosshair;
    }

    /* 은은한 성운(Nebula) 글로우 */
    .nebula-layer {
      position: fixed;
      inset: 0;
      z-index: 1;
      pointer-events: none;
      background:
        radial-gradient(circle at 15% 25%, rgba(139, 92, 246, 0.16) 0%, transparent 42%),
        radial-gradient(circle at 85% 20%, rgba(34, 211, 238, 0.13) 0%, transparent 38%),
        radial-gradient(circle at 55% 85%, rgba(236, 72, 153, 0.11) 0%, transparent 45%);
      filter: blur(20px);
    }

    /* 다크 글래스모피즘 카드 */
    .glass-card {
      background: rgba(15, 23, 42, 0.58);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      border: 1px solid rgba(167, 139, 250, 0.24);
      box-shadow:
        0 12px 40px rgba(0, 0, 0, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.08);
    }

    .glass-item {
      background: rgba(30, 41, 59, 0.48);
      border: 1px solid rgba(148, 163, 184, 0.16);
      transition: transform 0.18s ease, border-color 0.2s ease, background 0.2s ease;
    }

    .glass-item:hover {
      background: rgba(49, 46, 129, 0.34);
      border-color: rgba(34, 211, 238, 0.4);
      transform: translateY(-1px);
    }

    /* 네온 텍스트 글로우 */
    .cosmic-title {
      text-shadow:
        0 0 18px rgba(34, 211, 238, 0.45),
        0 0 36px rgba(139, 92, 246, 0.3);
    }

    /* 하트 팝 애니메이션 */
    @keyframes heartPop {
      0% { transform: scale(1); }
      35% { transform: scale(1.42) rotate(-10deg); }
      68% { transform: scale(0.9) rotate(6deg); }
      100% { transform: scale(1) rotate(0deg); }
    }
    .animate-heart-pop {
      animation: heartPop 0.42s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    /* 스켈레톤 로딩 */
    @keyframes shimmer {
      0% { background-position: -400px 0; }
      100% { background-position: 400px 0; }
    }
    .skeleton {
      background: linear-gradient(90deg, rgba(51, 65, 85, 0.45) 25%, rgba(100, 116, 139, 0.35) 50%, rgba(51, 65, 85, 0.45) 75%);
      background-size: 800px 100%;
      animation: shimmer 1.4s infinite linear;
    }

    /* 아코디언 부드러운 전환 */
    .accordion-content {
      display: grid;
      grid-template-rows: 0fr;
      transition: grid-template-rows 0.28s ease-out;
    }
    .accordion-content.open {
      grid-template-rows: 1fr;
    }
    .accordion-inner {
      overflow: hidden;
    }

    /* 우측 하단 그리기 안내 바 접기/펼치기 슬라이드 애니메이션 */
    .hud-collapsible {
      display: grid;
      grid-template-columns: 1fr;
      opacity: 1;
      transition: grid-template-columns 0.3s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.22s ease;
    }
    .hud-collapsible.collapsed {
      grid-template-columns: 0fr;
      opacity: 0;
      pointer-events: none;
    }
    .hud-collapsible-inner {
      overflow: hidden;
      min-width: 0;
    }

    /* 탭 활성화 네온 효과 */
    .tab-active {
      background: linear-gradient(135deg, rgba(139, 92, 246, 0.85), rgba(34, 211, 238, 0.78));
      color: #ffffff;
      border: 1px solid rgba(255, 255, 255, 0.32);
      box-shadow: 0 0 18px rgba(34, 211, 238, 0.28);
    }
    .tab-inactive {
      color: #cbd5e1;
      border: 1px solid transparent;
    }
    .tab-inactive:hover {
      background: rgba(255, 255, 255, 0.06);
      color: #ffffff;
    }
  </style>
</head>
<body class="antialiased py-6 px-4 sm:py-10">
  <!-- 우주 별자리 / 유성 캔버스 배경 -->
  <canvas id="spaceCanvas" aria-hidden="true"></canvas>
  <div class="nebula-layer" aria-hidden="true"></div>

  <!-- 메인 앱 컨테이너 -->
  <div id="appContainer" class="relative z-10 max-w-lg mx-auto space-y-5">

    <!-- 헤더 -->
    <header class="text-center space-y-2">
      <div class="flex flex-wrap items-center justify-center gap-2">
        <div class="relative inline-flex items-center">
          <button
            id="openSchoolModalBtn"
            type="button"
            class="inline-flex items-center gap-1.5 px-3.5 py-1 rounded-full text-[11px] font-bold bg-violet-500/20 hover:bg-violet-500/35 border border-violet-300/40 text-violet-100 shadow-lg transition active:scale-95 cursor-pointer"
            title="다른 학교 급식 검색 및 변경"
          >
            <span>🏫</span>
            <span id="headerSchoolName">당곡고등학교</span>
            <span class="text-violet-300 text-[10px]">▾</span>
          </button>

          <!-- 처음 접속 시 학교 선택 안내 말풍선 -->
          <div
            id="schoolTipPopup"
            class="hidden absolute left-full top-1/2 -translate-y-1/2 ml-2.5 z-40 whitespace-nowrap items-center gap-1.5 px-3 py-1.5 rounded-xl bg-cyan-500/20 backdrop-blur-md border border-cyan-300/50 text-cyan-100 text-[11px] font-bold shadow-[0_0_20px_rgba(34,211,238,0.28)]"
          >
            <span>&lt; 여기에서 급식을 확인할 학교를 선택할 수 있습니다</span>
            <button
              id="closeSchoolTipBtn"
              type="button"
              class="ml-1 text-cyan-200/80 hover:text-white leading-none cursor-pointer"
              aria-label="안내 닫기"
            >
              ✕
            </button>
          </div>
        </div>
      </div>
      <h1 class="cosmic-title text-3xl sm:text-4xl font-bold tracking-wider bg-gradient-to-r from-cyan-200 via-white to-violet-300 bg-clip-text text-transparent">
        · ──⋆｡˚☆˚｡⋆── ·
      </h1>
      <p class="text-xs sm:text-sm text-slate-300/80">
        하트는 메뉴 당 1회만 누를 수 있습니다
      </p>
    </header>

    <!-- 날짜 탐색 카드 -->
    <section class="glass-card rounded-3xl p-4 sm:p-5 space-y-3">
      <div class="flex items-center justify-between gap-2">
        <button
          id="prevDayBtn"
          type="button"
          class="flex items-center justify-center w-10 h-10 rounded-2xl bg-white/5 hover:bg-white/15 border border-white/15 active:scale-95 text-cyan-200 transition"
          aria-label="이전 날"
          title="이전 날"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7" />
          </svg>
        </button>

        <div class="text-center flex-1">
          <div id="currentDateLabel" class="text-lg sm:text-xl font-bold text-white tracking-wide">
            날짜 수신 중…
          </div>
          <div id="dateSubLabel" class="text-xs text-cyan-300/80 mt-0.5">&nbsp;</div>
        </div>

        <button
          id="nextDayBtn"
          type="button"
          class="flex items-center justify-center w-10 h-10 rounded-2xl bg-white/5 hover:bg-white/15 border border-white/15 active:scale-95 text-cyan-200 transition"
          aria-label="다음 날"
          title="다음 날"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7" />
          </svg>
        </button>
      </div>

      <!-- 오늘로 이동 버튼 & 최근 급식 안내 배지 -->
      <div class="flex flex-wrap items-center justify-center gap-2 pt-0.5">
        <button
          id="todayBtn"
          type="button"
          class="px-4 py-1.5 rounded-full text-xs font-bold bg-violet-500/80 hover:bg-violet-400 text-white border border-violet-300/40 shadow-md active:scale-95 transition"
        >
          오늘로 이동
        </button>
        <div
          id="fallbackBadge"
          class="hidden items-center gap-1.5 px-3 py-1.5 rounded-full bg-amber-500/15 border border-amber-300/35 text-amber-200 text-xs font-medium"
        >
          <span>🛰️</span>
          <span id="fallbackBadgeText"></span>
        </div>
      </div>
    </section>

    <!-- 조식 / 중식 / 석식 탭 -->
    <nav class="glass-card p-1.5 rounded-2xl grid grid-cols-3 gap-1.5" aria-label="식사 구분">
      <button type="button" data-meal="1" class="meal-tab tab-inactive py-2.5 rounded-xl text-xs sm:text-sm font-bold transition active:scale-95">
        조식
      </button>
      <button type="button" data-meal="2" class="meal-tab tab-active py-2.5 rounded-xl text-xs sm:text-sm font-bold transition active:scale-95">
        중식
      </button>
      <button type="button" data-meal="3" class="meal-tab tab-inactive py-2.5 rounded-xl text-xs sm:text-sm font-bold transition active:scale-95">
        석식
      </button>
    </nav>

    <!-- 메인 급식 메뉴 카드 -->
    <main class="glass-card rounded-3xl overflow-hidden">
      <!-- 카드 상단 바 -->
      <div class="px-5 py-4 bg-white/[0.03] border-b border-white/10 flex flex-wrap items-center justify-between gap-3">
        <div class="flex items-center gap-2">
          <span id="mealTitleBadge" class="text-base sm:text-lg font-bold text-white">중식 메뉴</span>
          <span
            id="calorieBadge"
            class="hidden px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-cyan-500/15 text-cyan-200 border border-cyan-400/35"
          ></span>
        </div>

        <!-- 알레르기 식품 표시 토글 -->
        <label class="inline-flex items-center gap-2 cursor-pointer select-none">
          <span class="text-xs text-slate-300">알레르기 정보</span>
          <div class="relative inline-block w-10 h-5 align-middle">
            <input type="checkbox" id="allergyToggle" class="sr-only peer" />
            <div class="w-10 h-5 bg-slate-700/90 rounded-full border border-white/15 peer peer-checked:bg-cyan-500/80 transition-colors"></div>
            <div class="absolute left-0.5 top-0.5 w-4 h-4 bg-white rounded-full shadow-sm transition-transform peer-checked:translate-x-5"></div>
          </div>
        </label>
      </div>

      <!-- 메뉴 리스트 / 로딩 / 빈 상태 / 에러 -->
      <div id="menuContent" class="p-4 sm:p-5"></div>

      <!-- 영양 / 원산지 정보 아코디언 -->
      <div id="extraInfoSection" class="hidden border-t border-white/10">
        <button
          id="extraInfoBtn"
          type="button"
          class="w-full px-5 py-3.5 flex items-center justify-between text-xs sm:text-sm font-bold text-slate-200 hover:bg-white/5 transition"
          aria-expanded="false"
        >
          <span>영양 · 원산지 정보 보기</span>
          <svg
            id="extraInfoChevron"
            class="w-4 h-4 text-cyan-300 transition-transform duration-200"
            fill="none"
            stroke="currentColor"
            stroke-width="2.2"
            viewBox="0 0 24 24"
          >
            <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
          </svg>
        </button>

        <div id="extraInfoContent" class="accordion-content">
          <div class="accordion-inner">
            <div class="px-5 pb-5 pt-1 space-y-3 text-xs text-slate-300">
              <div class="rounded-2xl p-3.5 bg-slate-900/55 border border-white/10">
                <h3 class="text-cyan-300 font-bold mb-2">영양 정보</h3>
                <ul id="nutritionList" class="space-y-1"></ul>
              </div>
              <div class="rounded-2xl p-3.5 bg-slate-900/55 border border-white/10">
                <h3 class="text-violet-300 font-bold mb-2">원산지 정보</h3>
                <ul id="originList" class="space-y-1"></ul>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 알레르기 번호 안내 아코디언 -->
      <div class="border-t border-white/10">
        <button
          id="allergyGuideBtn"
          type="button"
          class="w-full px-5 py-3.5 flex items-center justify-between text-xs sm:text-sm font-bold text-slate-200 hover:bg-white/5 transition"
          aria-expanded="false"
        >
          <span>알레르기 유발 식품 번호 안내</span>
          <svg
            id="allergyGuideChevron"
            class="w-4 h-4 text-violet-300 transition-transform duration-200"
            fill="none"
            stroke="currentColor"
            stroke-width="2.2"
            viewBox="0 0 24 24"
          >
            <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
          </svg>
        </button>

        <div id="allergyGuideContent" class="accordion-content">
          <div class="accordion-inner">
            <div class="px-5 pb-5 pt-1">
              <div id="allergyGuideGrid" class="grid grid-cols-2 sm:grid-cols-3 gap-1.5 text-[11px] text-slate-300"></div>
            </div>
          </div>
        </div>
      </div>
    </main>

    <footer class="text-center text-[11px] text-slate-400/75 pb-16 sm:pb-6 space-y-1">
      <p>DATA SOURCE · 교육부 나이스(NEIS) 교육정보 개방 포털</p>
      <p id="footerSchoolCode">CODE: B10 / 7010073</p>
    </footer>
  </div>

  <!-- 학교 검색 & 변경 팝업 모달 -->
  <div
    id="schoolModal"
    class="fixed inset-0 z-50 hidden items-center justify-center p-4 bg-slate-950/75 backdrop-blur-sm"
    role="dialog"
    aria-modal="true"
    aria-labelledby="schoolModalTitle"
  >
    <div class="glass-card w-full max-w-md rounded-3xl overflow-hidden shadow-2xl border border-violet-400/35">
      <div class="px-5 py-4 border-b border-white/10 flex items-center justify-between">
        <div class="flex items-center gap-2">
          <span class="text-lg">🏫</span>
          <h2 id="schoolModalTitle" class="text-base font-bold text-white">학교 검색 · 변경</h2>
        </div>
        <button
          id="closeSchoolModalBtn"
          type="button"
          class="w-8 h-8 rounded-xl bg-white/5 hover:bg-white/15 border border-white/10 text-slate-300 hover:text-white flex items-center justify-center transition active:scale-95"
          aria-label="닫기"
        >
          ✕
        </button>
      </div>

      <div class="p-5 space-y-4">
        <form id="schoolSearchForm" class="flex gap-2">
          <input
            id="schoolSearchInput"
            type="text"
            placeholder="학교명 입력 (예: 서울고, 경기고)"
            class="flex-1 min-w-0 px-3.5 py-2.5 rounded-2xl bg-slate-900/80 border border-white/15 text-sm text-white placeholder-slate-400 focus:outline-none focus:border-cyan-400/70 transition"
            autocomplete="off"
          />
          <button
            type="submit"
            class="px-4 py-2.5 rounded-2xl bg-cyan-500/85 hover:bg-cyan-400 text-slate-950 text-xs sm:text-sm font-bold shrink-0 transition active:scale-95 cursor-pointer"
          >
            검색
          </button>
        </form>

        <div id="schoolSearchResults" class="max-h-64 overflow-y-auto space-y-2 pr-1">
          <p class="text-center text-xs text-slate-400 py-8">
            검색할 학교 이름을 입력하고 검색 버튼을 눌러주세요.
          </p>
        </div>
      </div>
    </div>
  </div>

  <!-- 우측 하단 인터랙티브 우주 그리기 안내 & 컨트롤 뱃지 -->
  <aside
    id="drawingHud"
    class="fixed bottom-4 right-4 z-30 flex flex-col items-end gap-2 max-w-[calc(100vw-2rem)]"
    aria-label="별똥별 그리기 도구"
  >
    <div class="glass-card rounded-2xl p-1.5 flex items-center gap-1.5 text-[11px] text-slate-200">
      <button
        id="hudToggleBtn"
        type="button"
        class="w-7 h-7 flex items-center justify-center rounded-xl bg-white/5 hover:bg-white/15 border border-white/15 text-cyan-200 font-bold transition active:scale-95 shrink-0"
        aria-expanded="true"
        aria-label="그리기 안내 접기"
        title="안내 접기 / 펼치기"
      >
        <span id="hudToggleIcon" class="leading-none text-xs">&gt;</span>
      </button>

      <div id="hudContent" class="hud-collapsible">
        <div class="hud-collapsible-inner flex flex-wrap sm:flex-nowrap items-center justify-end gap-2 pr-1.5 whitespace-nowrap">
          <span class="hidden sm:inline text-slate-300/90">
            배경 드래그: 별똥별 그리기 · <kbd class="px-1.5 py-0.5 rounded bg-white/10 border border-white/20 text-cyan-200 font-bold">Enter</kbd> 별똥별 발사 · <kbd class="px-1.5 py-0.5 rounded bg-white/10 border border-white/20 text-violet-200 font-bold">ESC</kbd>/우클릭 지우기
          </span>
          <span class="sm:hidden text-slate-300/90">드래그: 별똥별 그리기 · Enter: 발사</span>

          <div class="flex items-center gap-1.5 shrink-0">
            <button
              id="drawModeBtn"
              type="button"
              class="px-2.5 py-1 rounded-xl bg-white/5 hover:bg-cyan-500/20 border border-white/15 text-cyan-200 font-bold transition active:scale-95"
              title="켜면 카드 위에서도 자유롭게 그릴 수 있습니다"
            >
              ✏️ 그리기 모드
            </button>
            <button
              id="launchDrawingBtn"
              type="button"
              class="hidden px-2.5 py-1 rounded-xl bg-cyan-500/25 hover:bg-cyan-400/35 border border-cyan-300/45 text-cyan-100 font-bold transition active:scale-95"
              title="그린 그림을 별똥별로 발사 (Enter)"
            >
              🌠 발사
            </button>
            <button
              id="clearDrawingBtn"
              type="button"
              class="hidden px-2.5 py-1 rounded-xl bg-pink-500/15 hover:bg-pink-500/30 border border-pink-400/35 text-pink-200 font-bold transition active:scale-95"
              title="그린 그림 지우기 (ESC / 우클릭)"
            >
              지우기
            </button>
          </div>
        </div>
      </div>
    </div>
  </aside>

  <!-- =====================================================
       스크립트: 우주 배경 애니메이션 + NEIS API + 1회 하트 제한
  ===================================================== -->
  <script>
    // -----------------------------------------------------
    // 1. 설정 상수 및 전역 상태(state) 초기화
    // -----------------------------------------------------
    const NEIS_URL = "https://open.neis.go.kr/hub/mealServiceDietInfo";
    const NEIS_SCHOOL_URL = "https://open.neis.go.kr/hub/schoolInfo";
    const DEFAULT_SCHOOL = {
      atptCode: "B10",
      schoolCode: "7010073",
      schoolName: "당곡고등학교",
    };
    const DAY_MS = 24 * 60 * 60 * 1000;

    const MEAL_NAMES = {
      "1": "조식",
      "2": "중식",
      "3": "석식",
    };

    const ALLERGY_MAP = {
      "1": "난류",
      "2": "우유",
      "3": "메밀",
      "4": "땅콩",
      "5": "대두",
      "6": "밀",
      "7": "고등어",
      "8": "게",
      "9": "새우",
      "10": "돼지고기",
      "11": "복숭아",
      "12": "토마토",
      "13": "아황산류",
      "14": "호두",
      "15": "닭고기",
      "16": "쇠고기",
      "17": "오징어",
      "18": "조개류",
      "19": "잣",
    };

    const STORAGE_KEYS = {
      LIKED_MAP: "cosmic_lunch_liked_map_v1",
      LIKE_COUNTS: "cosmic_lunch_like_counts_v1",
      SHOW_ALLERGY: "cosmic_lunch_show_allergy_v1",
      SCHOOL: "cosmic_lunch_school_v1",
      SCHOOL_TIP_SEEN: "cosmic_lunch_school_tip_seen_v1",
    };

    const state = {
      currentYmd: "",
      mealCode: "2",
      currentMealData: null,
      fallbackMsg: "",
      showAllergy: false,
      likedMap: {},
      likeCounts: {},
      school: { ...DEFAULT_SCHOOL },
    };

    // -----------------------------------------------------
    // 2. 우주 배경 캔버스 (반짝이는 별 + 별자리 + 유성 + 그림 그리기→별똥별)
    // -----------------------------------------------------
    function initSpaceCanvas() {
      const canvas = document.getElementById("spaceCanvas");
      const ctx = canvas.getContext("2d");
      let width = 0;
      let height = 0;
      let stars = [];
      let meteors = [];

      // 실제 별자리 데이터 (화면 비율 0~1 정규화 좌표)
      const CONSTELLATIONS = [
        {
          name: "북두칠성 · Big Dipper",
          labelPos: { x: 0.14, y: 0.27 },
          stars: [
            { x: 0.06, y: 0.16, r: 2.3 }, // 알카이데
            { x: 0.10, y: 0.15, r: 2.4 }, // 미자르
            { x: 0.14, y: 0.17, r: 2.3 }, // 알리오트
            { x: 0.18, y: 0.19, r: 2.1 }, // 메그레즈
            { x: 0.22, y: 0.18, r: 2.5 }, // 두베
            { x: 0.23, y: 0.24, r: 2.4 }, // 메라크
            { x: 0.19, y: 0.24, r: 2.2 }, // 페크다
          ],
          edges: [[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,3]],
        },
        {
          name: "카시오페이아 · Cassiopeia",
          labelPos: { x: 0.85, y: 0.25 },
          stars: [
            { x: 0.77, y: 0.16, r: 2.3 },
            { x: 0.81, y: 0.21, r: 2.1 },
            { x: 0.85, y: 0.17, r: 2.5 },
            { x: 0.89, y: 0.22, r: 2.2 },
            { x: 0.93, y: 0.16, r: 2.1 },
          ],
          edges: [[0,1],[1,2],[2,3],[3,4]],
        },
        {
          name: "오리온자리 · Orion",
          labelPos: { x: 0.86, y: 0.76 },
          stars: [
            { x: 0.80, y: 0.46, r: 2.7 }, // 베텔게우스
            { x: 0.91, y: 0.48, r: 2.3 }, // 벨라트릭스
            { x: 0.84, y: 0.58, r: 2.1 }, // 민타카 (삼태성)
            { x: 0.86, y: 0.59, r: 2.2 }, // 알닐람
            { x: 0.88, y: 0.60, r: 2.1 }, // 알니타크
            { x: 0.79, y: 0.70, r: 2.2 }, // 사이프
            { x: 0.92, y: 0.71, r: 2.6 }, // 리겔
          ],
          edges: [[0,1],[0,2],[1,4],[2,3],[3,4],[2,5],[4,6],[5,6]],
        },
      ];

      // 사용자 그림 그리기 & 별똥별 발사 상태
      let drawMode = false;
      let isDrawing = false;
      let activeStrokes = [];       // 현재 그려둔 획 목록: Array<Array<{x, y}>>
      let currentStroke = null;
      let fallingDrawings = [];     // Enter로 발사된 별똥별 그림 목록
      let sparkles = [];            // 별가루 파티클

      const drawModeBtn = document.getElementById("drawModeBtn");
      const launchBtn = document.getElementById("launchDrawingBtn");
      const clearBtn = document.getElementById("clearDrawingBtn");
      const hudToggleBtn = document.getElementById("hudToggleBtn");
      const hudToggleIcon = document.getElementById("hudToggleIcon");
      const hudContent = document.getElementById("hudContent");
      let hudCollapsed = false;

      hudToggleBtn.addEventListener("click", () => {
        hudCollapsed = !hudCollapsed;
        hudContent.classList.toggle("collapsed", hudCollapsed);
        hudToggleIcon.textContent = hudCollapsed ? "<" : ">";
        hudToggleBtn.setAttribute("aria-expanded", String(!hudCollapsed));
        hudToggleBtn.setAttribute("aria-label", hudCollapsed ? "그리기 안내 펼치기" : "그리기 안내 접기");
      });

      function updateHudButtons() {
        const hasDrawing = activeStrokes.length > 0;
        launchBtn.classList.toggle("hidden", !hasDrawing);
        clearBtn.classList.toggle("hidden", !hasDrawing);

        drawModeBtn.classList.toggle("bg-cyan-500/30", drawMode);
        drawModeBtn.classList.toggle("border-cyan-300/60", drawMode);
        drawModeBtn.classList.toggle("text-white", drawMode);
        drawModeBtn.textContent = drawMode ? "✏️ 그리기 중" : "✏️ 그리기 모드";
        document.body.classList.toggle("draw-mode-active", drawMode);
      }

      function spawnSparkle(x, y, vxBase = 0, vyBase = 0, sizeBoost = 0) {
        if (sparkles.length > 420) return;
        const colors = ["#ffffff", "#a5f3fc", "#ddd6fe", "#fbcfe8"];
        sparkles.push({
          x,
          y,
          vx: vxBase + (Math.random() - 0.5) * 1.6,
          vy: vyBase + (Math.random() - 0.5) * 1.6,
          r: Math.random() * 1.8 + 0.7 + sizeBoost,
          alpha: 1,
          decay: Math.random() * 0.025 + 0.015,
          color: colors[Math.floor(Math.random() * colors.length)],
        });
      }

      function launchActiveDrawing() {
        if (activeStrokes.length === 0) return;
        const strokesCopy = activeStrokes.map((stroke) => stroke.map((p) => ({ x: p.x, y: p.y })));
        fallingDrawings.push({
          strokes: strokesCopy,
          ox: 0,
          oy: 0,
          vx: 3.2 + Math.random() * 2.2,
          vy: 1.8 + Math.random() * 1.8,
          ax: 0.24,
          ay: 0.32,
          trail: [], // 과거 오프셋 기록 (긴 빛의 꼬리용)
          alpha: 1,
        });
        activeStrokes = [];
        currentStroke = null;
        isDrawing = false;
        updateHudButtons();
      }

      function clearActiveDrawing() {
        activeStrokes = [];
        currentStroke = null;
        isDrawing = false;
        updateHudButtons();
      }

      function isInteractiveTarget(target) {
        if (drawMode) return Boolean(target.closest("#drawingHud"));
        return Boolean(target.closest("#appContainer, #drawingHud, #schoolModal"));
      }

      function resize() {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
        const count = Math.min(180, Math.floor((width * height) / 7500));
        stars = Array.from({ length: count }, () => ({
          x: Math.random() * width,
          y: Math.random() * height,
          r: Math.random() * 1.45 + 0.3,
          alpha: Math.random() * 0.75 + 0.25,
          speed: Math.random() * 0.02 + 0.005,
          phase: Math.random() * Math.PI * 2,
          color: Math.random() > 0.82 ? "#a5f3fc" : Math.random() > 0.75 ? "#ddd6fe" : "#ffffff",
        }));
      }

      function spawnMeteor() {
        if (meteors.length >= 2) return;
        meteors.push({
          x: Math.random() * width * 0.85,
          y: Math.random() * height * 0.35,
          len: Math.random() * 90 + 70,
          speed: Math.random() * 7 + 8,
          alpha: 1,
        });
      }

      function drawConstellations(timeSec) {
        ctx.save();
        for (const c of CONSTELLATIONS) {
          ctx.beginPath();
          ctx.strokeStyle = "rgba(165, 243, 252, 0.22)";
          ctx.lineWidth = 1;
          for (const [aIdx, bIdx] of c.edges) {
            const a = c.stars[aIdx];
            const b = c.stars[bIdx];
            ctx.moveTo(a.x * width, a.y * height);
            ctx.lineTo(b.x * width, b.y * height);
          }
          ctx.stroke();

          c.stars.forEach((st, idx) => {
            const sx = st.x * width;
            const sy = st.y * height;
            const pulse = 0.78 + 0.22 * Math.sin(timeSec * 1.8 + idx * 1.3);

            const glow = ctx.createRadialGradient(sx, sy, 0, sx, sy, st.r * 5.2);
            glow.addColorStop(0, `rgba(224, 242, 254, ${0.85 * pulse})`);
            glow.addColorStop(0.4, `rgba(125, 211, 252, ${0.32 * pulse})`);
            glow.addColorStop(1, "rgba(125, 211, 252, 0)");

            ctx.beginPath();
            ctx.fillStyle = glow;
            ctx.arc(sx, sy, st.r * 5.2, 0, Math.PI * 2);
            ctx.fill();

            ctx.beginPath();
            ctx.fillStyle = `rgba(255, 255, 255, ${0.95 * pulse})`;
            ctx.arc(sx, sy, st.r, 0, Math.PI * 2);
            ctx.fill();
          });

          ctx.font = "11px var(--font-cosmic), sans-serif";
          ctx.textAlign = "center";
          ctx.fillStyle = "rgba(186, 230, 253, 0.42)";
          ctx.fillText(c.name, c.labelPos.x * width, c.labelPos.y * height);
        }
        ctx.restore();
      }

      function strokePath(strokes, ox, oy, color, lineWidth, blur) {
        ctx.save();
        ctx.lineCap = "round";
        ctx.lineJoin = "round";
        ctx.strokeStyle = color;
        ctx.lineWidth = lineWidth;
        if (blur > 0) {
          ctx.shadowColor = "rgba(34, 211, 238, 0.9)";
          ctx.shadowBlur = blur;
        }

        for (const stroke of strokes) {
          if (stroke.length === 0) continue;
          ctx.beginPath();
          ctx.moveTo(stroke[0].x + ox, stroke[0].y + oy);
          if (stroke.length === 1) {
            ctx.lineTo(stroke[0].x + ox + 0.1, stroke[0].y + oy + 0.1);
          } else {
            for (let i = 1; i < stroke.length; i++) {
              ctx.lineTo(stroke[i].x + ox, stroke[i].y + oy);
            }
          }
          ctx.stroke();
        }
        ctx.restore();
      }

      function draw(timestamp = 0) {
        const timeSec = timestamp * 0.001;
        ctx.clearRect(0, 0, width, height);

        // 1) 일반 배경 별 반짝임
        for (const s of stars) {
          s.phase += s.speed;
          const twinkle = 0.45 + 0.55 * Math.sin(s.phase);
          ctx.beginPath();
          ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
          ctx.fillStyle = s.color;
          ctx.globalAlpha = s.alpha * twinkle;
          ctx.fill();
        }
        ctx.globalAlpha = 1;

        // 2) 실제 별자리
        drawConstellations(timeSec);

        // 3) 자연 유성(Shooting Star)
        for (let i = meteors.length - 1; i >= 0; i--) {
          const m = meteors[i];
          const grad = ctx.createLinearGradient(m.x, m.y, m.x - m.len, m.y - m.len * 0.55);
          grad.addColorStop(0, `rgba(165, 243, 252, ${m.alpha})`);
          grad.addColorStop(1, "rgba(165, 243, 252, 0)");

          ctx.strokeStyle = grad;
          ctx.lineWidth = 1.8;
          ctx.beginPath();
          ctx.moveTo(m.x, m.y);
          ctx.lineTo(m.x - m.len, m.y - m.len * 0.55);
          ctx.stroke();

          m.x += m.speed;
          m.y += m.speed * 0.55;
          m.alpha -= 0.018;

          if (m.alpha <= 0 || m.x > width + m.len || m.y > height + m.len) {
            meteors.splice(i, 1);
          }
        }

        // 4) 사용자가 현재 그려둔 별빛 그림
        if (activeStrokes.length > 0) {
          strokePath(activeStrokes, 0, 0, "rgba(139, 92, 246, 0.35)", 6, 16);
          strokePath(activeStrokes, 0, 0, "rgba(103, 232, 249, 0.72)", 3.2, 10);
          strokePath(activeStrokes, 0, 0, "rgba(255, 255, 255, 0.95)", 1.5, 4);
        }

        // 5) Enter로 발사된 별똥별 그림들
        for (let i = fallingDrawings.length - 1; i >= 0; i--) {
          const fd = fallingDrawings[i];
          fd.trail.unshift({ ox: fd.ox, oy: fd.oy });
          if (fd.trail.length > 10) fd.trail.pop();

          fd.vx += fd.ax;
          fd.vy += fd.ay;
          fd.ox += fd.vx;
          fd.oy += fd.vy;
          fd.alpha -= 0.011;

          for (let t = fd.trail.length - 1; t >= 1; t--) {
            const tr = fd.trail[t];
            const ratio = (1 - t / fd.trail.length) * fd.alpha;
            strokePath(fd.strokes, tr.ox, tr.oy, `rgba(103, 232, 249, ${ratio * 0.28})`, 2.2, 0);
          }

          strokePath(fd.strokes, fd.ox, fd.oy, `rgba(167, 139, 250, ${fd.alpha * 0.45})`, 6, 14);
          strokePath(fd.strokes, fd.ox, fd.oy, `rgba(255, 255, 255, ${fd.alpha})`, 1.8, 6);

          const randomStroke = fd.strokes[Math.floor(Math.random() * fd.strokes.length)];
          if (randomStroke && randomStroke.length > 0) {
            const pt = randomStroke[Math.floor(Math.random() * randomStroke.length)];
            spawnSparkle(pt.x + fd.ox, pt.y + fd.oy, -fd.vx * 0.12, -fd.vy * 0.12, 0.5);
          }

          if (fd.alpha <= 0 || fd.ox > width * 1.6 || fd.oy > height * 1.6) {
            fallingDrawings.splice(i, 1);
          }
        }

        // 6) 별가루 파티클
        for (let i = sparkles.length - 1; i >= 0; i--) {
          const sp = sparkles[i];
          sp.x += sp.vx;
          sp.y += sp.vy;
          sp.alpha -= sp.decay;
          if (sp.alpha <= 0) {
            sparkles.splice(i, 1);
            continue;
          }
          ctx.beginPath();
          ctx.fillStyle = sp.color;
          ctx.globalAlpha = sp.alpha;
          ctx.arc(sp.x, sp.y, sp.r, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.globalAlpha = 1;

        requestAnimationFrame(draw);
      }

      // --- 마우스 드래그 & 키보드 이벤트 연결 ---
      window.addEventListener("mousedown", (e) => {
        if (e.button !== 0) return; // 좌클릭만 그리기
        if (isInteractiveTarget(e.target)) return;

        isDrawing = true;
        currentStroke = [{ x: e.clientX, y: e.clientY }];
        activeStrokes.push(currentStroke);
        spawnSparkle(e.clientX, e.clientY);
        updateHudButtons();
      });

      window.addEventListener("mousemove", (e) => {
        if (!isDrawing && !drawMode) {
          document.body.classList.toggle("drawing-cursor", !isInteractiveTarget(e.target));
        }
        // 마우스 좌클릭을 실제로 누르고 있는 동안(e.buttons === 1)에만 그리기
        if ((e.buttons & 1) === 0) {
          isDrawing = false;
          currentStroke = null;
          return;
        }
        if (!isDrawing || !currentStroke) return;

        const last = currentStroke[currentStroke.length - 1];
        const dist = Math.hypot(e.clientX - last.x, e.clientY - last.y);
        if (dist >= 2.5) {
          currentStroke.push({ x: e.clientX, y: e.clientY });
          if (Math.random() < 0.7) {
            spawnSparkle(e.clientX, e.clientY);
          }
        }
      });

      window.addEventListener("mouseup", () => {
        isDrawing = false;
        currentStroke = null;
      });

      window.addEventListener("mouseleave", () => {
        isDrawing = false;
        currentStroke = null;
      });

      window.addEventListener("blur", () => {
        isDrawing = false;
        currentStroke = null;
      });

      window.addEventListener("contextmenu", (e) => {
        if (isInteractiveTarget(e.target) && activeStrokes.length === 0) return;
        if (activeStrokes.length > 0) {
          e.preventDefault();
          clearActiveDrawing();
        }
      });

      window.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && activeStrokes.length > 0) {
          const tag = document.activeElement?.tagName;
          if (tag === "BUTTON" || tag === "INPUT" || tag === "TEXTAREA") return;
          e.preventDefault();
          launchActiveDrawing();
        } else if (e.key === "Escape") {
          const modal = document.getElementById("schoolModal");
          if (modal && !modal.classList.contains("hidden")) {
            closeSchoolModal();
            return;
          }
          if (activeStrokes.length > 0) {
            clearActiveDrawing();
          } else if (drawMode) {
            drawMode = false;
            updateHudButtons();
          }
        }
      });

      drawModeBtn.addEventListener("click", () => {
        drawMode = !drawMode;
        updateHudButtons();
      });
      launchBtn.addEventListener("click", launchActiveDrawing);
      clearBtn.addEventListener("click", clearActiveDrawing);

      resize();
      window.addEventListener("resize", resize);
      setInterval(() => {
        if (Math.random() < 0.65) spawnMeteor();
      }, 2800);
      draw();
    }

    // -----------------------------------------------------
    // 3. 날짜 유틸리티 (한국 시간 기준)
    // -----------------------------------------------------
    const toYmd = (date) =>
      date.toLocaleDateString("sv-SE", { timeZone: "Asia/Seoul" }).replaceAll("-", "");
    const getTodayYmd = () => toYmd(new Date());

    function ymdToDate(ymd) {
      return new Date(Number(ymd.slice(0, 4)), Number(ymd.slice(4, 6)) - 1, Number(ymd.slice(6, 8)), 12, 0, 0);
    }

    function addDays(ymd, diff) {
      const d = ymdToDate(ymd);
      d.setDate(d.getDate() + diff);
      return toYmd(d);
    }

    function formatKoreanFullDate(ymd) {
      const d = ymdToDate(ymd);
      const weekdays = ["일", "월", "화", "수", "목", "금", "토"];
      return `${ymd.slice(0, 4)}. ${Number(ymd.slice(4, 6))}. ${Number(ymd.slice(6, 8))} (${weekdays[d.getDay()]})`;
    }

    function formatMonthDay(ymd) {
      return `${Number(ymd.slice(4, 6))}월 ${Number(ymd.slice(6, 8))}일`;
    }

    // -----------------------------------------------------
    // 4. 하트(좋아요) 1회 제한 로직 (백엔드 연동 지점 분리)
    // -----------------------------------------------------
    function getLikeKey(ymd, mealCode, menuName) {
      return `${state.school.schoolCode}_${ymd}_${mealCode}_${menuName}`;
    }

    function updateSchoolDisplay() {
      const headerName = document.getElementById("headerSchoolName");
      const footerCode = document.getElementById("footerSchoolCode");
      if (headerName) headerName.textContent = state.school.schoolName;
      if (footerCode) footerCode.textContent = `CODE: ${state.school.atptCode} / ${state.school.schoolCode}`;
    }

    function loadPreferences() {
      try {
        state.likedMap = JSON.parse(localStorage.getItem(STORAGE_KEYS.LIKED_MAP) || "{}");
        state.likeCounts = JSON.parse(localStorage.getItem(STORAGE_KEYS.LIKE_COUNTS) || "{}");
        const savedAllergy = localStorage.getItem(STORAGE_KEYS.SHOW_ALLERGY);
        if (savedAllergy !== null) state.showAllergy = savedAllergy === "true";

        const savedSchool = localStorage.getItem(STORAGE_KEYS.SCHOOL);
        if (savedSchool) {
          const parsed = JSON.parse(savedSchool);
          if (parsed?.atptCode && parsed?.schoolCode && parsed?.schoolName) {
            state.school = parsed;
          }
        }
      } catch (e) {
        console.warn("저장소 불러오기 실패:", e);
      }
      document.getElementById("allergyToggle").checked = state.showAllergy;
      updateSchoolDisplay();
    }

    /**
     * 해당 날짜·식사·메뉴에 이미 하트를 눌렀는지 확인
     */
    function hasLiked(ymd, mealCode, menuName) {
      const key = getLikeKey(ymd, mealCode, menuName);
      return Boolean(state.likedMap[key]);
    }

    /**
     * 현재 표시할 하트 개수 반환
     * TODO: 백엔드 연동 시 GET /api/likes?date=YYYYMMDD&meal=2 응답으로 대체하세요.
     */
    function getLikeCount(ymd, mealCode, menuName) {
      const key = getLikeKey(ymd, mealCode, menuName);
      return state.likeCounts[key] || 0;
    }

    /**
     * 하트 1회 등록 (중복 클릭 및 취소 불가)
     * TODO: 백엔드 연동 시 이 함수 안에서 fetch('/api/likes', { method: 'POST', ... })를 호출하고
     *       서버가 반환한 최신 count를 반영하도록 교체하면 됩니다.
     */
    function submitLike(ymd, mealCode, menuName) {
      const key = getLikeKey(ymd, mealCode, menuName);
      if (state.likedMap[key]) {
        return { liked: true, count: state.likeCounts[key] || 1, changed: false };
      }

      state.likedMap[key] = true;
      state.likeCounts[key] = (state.likeCounts[key] || 0) + 1;

      try {
        localStorage.setItem(STORAGE_KEYS.LIKED_MAP, JSON.stringify(state.likedMap));
        localStorage.setItem(STORAGE_KEYS.LIKE_COUNTS, JSON.stringify(state.likeCounts));
      } catch (e) {
        console.warn("하트 저장 실패:", e);
      }

      return { liked: true, count: state.likeCounts[key], changed: true };
    }

    // -----------------------------------------------------
    // 5. NEIS API 통신
    // -----------------------------------------------------
    async function fetchMealRange(fromYmd, toYmdStr, mealCode) {
      const params = new URLSearchParams({
        Type: "json",
        ATPT_OFCDC_SC_CODE: state.school.atptCode,
        SD_SCHUL_CODE: state.school.schoolCode,
        MMEAL_SC_CODE: mealCode,
        MLSV_FROM_YMD: fromYmd,
        MLSV_TO_YMD: toYmdStr,
      });

      const res = await fetch(`${NEIS_URL}?${params.toString()}`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      if (!data.mealServiceDietInfo) return null;
      const rows = data.mealServiceDietInfo[1]?.row;
      return rows && rows.length > 0 ? rows : null;
    }

    async function findInitialMeal() {
      const today = getTodayYmd();
      state.currentYmd = today;
      state.fallbackMsg = "";
      updateDateHeader();
      renderSkeleton();

      try {
        const todayRows = await fetchMealRange(today, today, state.mealCode);
        if (todayRows) {
          state.currentMealData = todayRows[0];
          renderMeal();
          return;
        }

        // 오늘 급식이 없으면 최대 15주 전까지 최근 급식 자동 탐색
        for (let week = 0; week < 15; week++) {
          const endDate = new Date(Date.now() - 7 * week * DAY_MS);
          const fromYmd = toYmd(new Date(endDate.getTime() - 6 * DAY_MS));
          const toYmdStr = toYmd(endDate);
          const rows = await fetchMealRange(fromYmd, toYmdStr, state.mealCode);

          if (rows && rows.length > 0) {
            const latestRow = rows.at(-1);
            state.currentYmd = latestRow.MLSV_YMD;
            state.currentMealData = latestRow;
            state.fallbackMsg = `오늘 급식이 없어 최근 식단(${formatMonthDay(latestRow.MLSV_YMD)})을 표시합니다`;
            updateDateHeader();
            renderMeal();
            return;
          }
        }

        state.currentMealData = null;
        renderEmptyState("최근 15주 이내에 등록된 급식 정보가 없습니다.");
      } catch (err) {
        console.error(err);
        renderErrorState("나이스(NEIS) 서버 연결에 실패했습니다. 잠시 후 다시 시도해주세요.");
      }
    }

    async function loadSpecificMeal(ymd, mealCode) {
      state.currentYmd = ymd;
      state.mealCode = mealCode;
      state.fallbackMsg = "";
      updateDateHeader();
      updateMealTabs();
      renderSkeleton();

      try {
        const rows = await fetchMealRange(ymd, ymd, mealCode);
        if (!rows || rows.length === 0) {
          state.currentMealData = null;
          renderEmptyState(`${formatMonthDay(ymd)}에는 ${MEAL_NAMES[mealCode]} 데이터가 없습니다.`);
          return;
        }
        state.currentMealData = rows[0];
        renderMeal();
      } catch (err) {
        console.error(err);
        renderErrorState("급식 데이터를 불러오는 중 오류가 발생했습니다.");
      }
    }

    // -----------------------------------------------------
    // 6. 메뉴 파싱 & 렌더링
    // -----------------------------------------------------
    function parseDishes(raw) {
      if (!raw) return [];
      return raw
        .split("<br/>")
        .map((line) => line.trim())
        .filter(Boolean)
        .map((line) => {
          const matches = [...line.matchAll(/\(([0-9.\s]+)\)/g)];
          const allergies = [];
          matches.forEach((m) => {
            m[1]
              .split(".")
              .map((n) => n.trim())
              .filter((n) => /^\d+$/.test(n))
              .forEach((n) => {
                if (!allergies.includes(n)) allergies.push(n);
              });
          });
          return {
            name: line.replace(/\([0-9.\s]*\)/g, "").trim(),
            allergies,
          };
        })
        .filter((item) => item.name.length > 0);
    }

    function updateDateHeader() {
      document.getElementById("currentDateLabel").textContent = formatKoreanFullDate(state.currentYmd);
      const subLabel = document.getElementById("dateSubLabel");
      const today = getTodayYmd();

      if (state.currentYmd === today) subLabel.textContent = "TODAY";
      else if (state.currentYmd === addDays(today, -1)) subLabel.textContent = "YESTERDAY";
      else if (state.currentYmd === addDays(today, 1)) subLabel.textContent = "TOMORROW";
      else subLabel.textContent = "\u00A0";

      const badge = document.getElementById("fallbackBadge");
      const badgeText = document.getElementById("fallbackBadgeText");
      if (state.fallbackMsg) {
        badgeText.textContent = state.fallbackMsg;
        badge.classList.remove("hidden");
        badge.classList.add("inline-flex");
      } else {
        badge.classList.add("hidden");
        badge.classList.remove("inline-flex");
      }

      document.getElementById("mealTitleBadge").textContent = `${MEAL_NAMES[state.mealCode]} 메뉴`;
    }

    function updateMealTabs() {
      document.querySelectorAll(".meal-tab").forEach((btn) => {
        const isActive = btn.dataset.meal === state.mealCode;
        btn.className = `meal-tab ${isActive ? "tab-active" : "tab-inactive"} py-2.5 rounded-xl text-xs sm:text-sm font-bold transition active:scale-95`;
      });
    }

    function renderSkeleton() {
      document.getElementById("calorieBadge").classList.add("hidden");
      document.getElementById("extraInfoSection").classList.add("hidden");
      document.getElementById("menuContent").innerHTML = `
        <div class="space-y-2.5 py-1">
          ${Array.from({ length: 6 }).map(() => `
            <div class="flex items-center justify-between gap-3 p-3.5 rounded-2xl border border-white/5">
              <div class="space-y-2 flex-1">
                <div class="h-4 w-3/5 rounded skeleton"></div>
                <div class="h-3 w-1/4 rounded skeleton"></div>
              </div>
              <div class="h-8 w-20 rounded-full skeleton"></div>
            </div>
          `).join("")}
        </div>
      `;
    }

    function renderEmptyState(message) {
      document.getElementById("calorieBadge").classList.add("hidden");
      document.getElementById("extraInfoSection").classList.add("hidden");
      document.getElementById("menuContent").innerHTML = `
        <div class="py-12 text-center space-y-2.5">
          <div class="text-4xl">🪐</div>
          <p class="text-base font-bold text-white">등록된 식단이 없습니다</p>
          <p class="text-xs text-slate-400">${message}</p>
        </div>
      `;
    }

    function renderErrorState(message) {
      document.getElementById("calorieBadge").classList.add("hidden");
      document.getElementById("extraInfoSection").classList.add("hidden");
      document.getElementById("menuContent").innerHTML = `
        <div class="py-10 text-center space-y-4">
          <div class="text-4xl">📡</div>
          <div class="space-y-1">
            <p class="text-base font-bold text-white">통신 오류</p>
            <p class="text-xs text-slate-400 leading-relaxed px-4">${message}</p>
          </div>
          <button
            id="retryBtn"
            type="button"
            class="px-5 py-2 rounded-full bg-cyan-500/80 hover:bg-cyan-400 text-slate-950 text-xs font-bold active:scale-95 transition"
          >
            다시 연결하기
          </button>
        </div>
      `;
      document.getElementById("retryBtn").addEventListener("click", () => {
        loadSpecificMeal(state.currentYmd, state.mealCode);
      });
    }

    function applyLikeButtonStyle(btn, iconEl, countEl, liked, count) {
      iconEl.textContent = liked ? "❤️" : "🤍";
      countEl.textContent = count;

      if (liked) {
        btn.disabled = true;
        btn.className = "shrink-0 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full border text-xs font-bold bg-pink-500/20 border-pink-400/50 text-pink-200 cursor-default shadow-[0_0_12px_rgba(236,72,153,0.22)]";
        btn.title = "이미 하트를 눌렀습니다";
      } else {
        btn.disabled = false;
        btn.className = "shrink-0 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full border text-xs font-bold bg-white/5 border-white/15 text-slate-200 hover:bg-pink-500/15 hover:border-pink-400/45 hover:text-pink-200 active:scale-90 transition cursor-pointer";
        btn.title = "하트 누르기 (1회 제한)";
      }
    }

    function renderMeal() {
      const row = state.currentMealData;
      if (!row) {
        renderEmptyState("급식 정보가 없습니다.");
        return;
      }

      const calBadge = document.getElementById("calorieBadge");
      if (row.CAL_INFO) {
        calBadge.textContent = row.CAL_INFO;
        calBadge.classList.remove("hidden");
      } else {
        calBadge.classList.add("hidden");
      }

      const dishes = parseDishes(row.DDISH_NM);
      const list = document.createElement("ul");
      list.className = "space-y-2.5";

      dishes.forEach((dish) => {
        const li = document.createElement("li");
        li.className = "glass-item flex items-center justify-between gap-3 px-4 py-3.5 rounded-2xl";

        const infoDiv = document.createElement("div");
        infoDiv.className = "min-w-0 flex-1";

        const nameEl = document.createElement("div");
        nameEl.className = "text-sm sm:text-base font-bold text-slate-100 break-keep";
        nameEl.textContent = dish.name;
        infoDiv.appendChild(nameEl);

        if (state.showAllergy && dish.allergies.length > 0) {
          const tagsDiv = document.createElement("div");
          tagsDiv.className = "flex flex-wrap gap-1 mt-1.5";
          dish.allergies.forEach((num) => {
            const label = ALLERGY_MAP[num];
            if (!label) return;
            const tag = document.createElement("span");
            tag.className = "px-1.5 py-0.5 rounded-md text-[10px] font-medium bg-amber-500/15 text-amber-200 border border-amber-400/25";
            tag.textContent = label;
            tagsDiv.appendChild(tag);
          });
          if (tagsDiv.children.length > 0) {
            infoDiv.appendChild(tagsDiv);
          }
        }

        const likeBtn = document.createElement("button");
        likeBtn.type = "button";
        const iconEl = document.createElement("span");
        const countEl = document.createElement("span");
        likeBtn.append(iconEl, countEl);

        const liked = hasLiked(state.currentYmd, state.mealCode, dish.name);
        const count = getLikeCount(state.currentYmd, state.mealCode, dish.name);
        applyLikeButtonStyle(likeBtn, iconEl, countEl, liked, count);

        likeBtn.addEventListener("click", () => {
          const result = submitLike(state.currentYmd, state.mealCode, dish.name);
          if (result.changed) {
            applyLikeButtonStyle(likeBtn, iconEl, countEl, result.liked, result.count);
            iconEl.classList.remove("animate-heart-pop");
            void iconEl.offsetWidth;
            iconEl.classList.add("animate-heart-pop");
          }
        });

        li.append(infoDiv, likeBtn);
        list.appendChild(li);
      });

      const contentBox = document.getElementById("menuContent");
      contentBox.innerHTML = "";
      contentBox.appendChild(list);

      renderExtraInfo(row);
    }

    function renderExtraInfo(row) {
      const section = document.getElementById("extraInfoSection");
      const nutritionList = document.getElementById("nutritionList");
      const originList = document.getElementById("originList");

      const ntrLines = (row.NTR_INFO || "").split("<br/>").map((s) => s.trim()).filter(Boolean);
      const originLines = (row.ORPLC_INFO || "").split("<br/>").map((s) => s.trim()).filter(Boolean);

      if (ntrLines.length === 0 && originLines.length === 0) {
        section.classList.add("hidden");
        return;
      }

      nutritionList.innerHTML = ntrLines.length
        ? ntrLines.map((line) => `<li>· ${line}</li>`).join("")
        : `<li class="text-slate-500">제공된 영양 정보가 없습니다.</li>`;

      originList.innerHTML = originLines.length
        ? originLines.map((line) => `<li>· ${line}</li>`).join("")
        : `<li class="text-slate-500">제공된 원산지 정보가 없습니다.</li>`;

      section.classList.remove("hidden");
    }

    function renderAllergyGuide() {
      const grid = document.getElementById("allergyGuideGrid");
      if (!grid) return;
      grid.innerHTML = Object.entries(ALLERGY_MAP)
        .map(([num, name]) => `
          <div class="px-2.5 py-1.5 rounded-xl bg-slate-900/55 border border-white/10 flex items-center gap-1.5">
            <span class="text-violet-300 font-bold w-4 text-right">${num}</span>
            <span class="text-slate-200 truncate">${name}</span>
          </div>
        `).join("");
    }

    function bindAccordion(btnId, contentId, chevronId) {
      const btn = document.getElementById(btnId);
      const content = document.getElementById(contentId);
      const chevron = document.getElementById(chevronId);
      if (!btn || !content) return;

      btn.addEventListener("click", () => {
        const isOpen = content.classList.toggle("open");
        btn.setAttribute("aria-expanded", String(isOpen));
        if (chevron) chevron.classList.toggle("rotate-180", isOpen);
      });
    }

    // -----------------------------------------------------
    // 7. 학교 검색 및 변경 모달
    // -----------------------------------------------------
    async function fetchSchoolsByName(keyword) {
      const params = new URLSearchParams({
        Type: "json",
        SCHUL_NM: keyword,
        pSize: "20",
      });

      const res = await fetch(`${NEIS_SCHOOL_URL}?${params.toString()}`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      if (!data.schoolInfo) return [];
      return data.schoolInfo[1]?.row || [];
    }

    function openSchoolModal() {
      const modal = document.getElementById("schoolModal");
      modal.classList.remove("hidden");
      modal.classList.add("flex");
      setTimeout(() => document.getElementById("schoolSearchInput").focus(), 50);
    }

    function closeSchoolModal() {
      const modal = document.getElementById("schoolModal");
      modal.classList.add("hidden");
      modal.classList.remove("flex");
    }

    async function handleSchoolSearch(e) {
      e.preventDefault();
      const input = document.getElementById("schoolSearchInput");
      const resultsBox = document.getElementById("schoolSearchResults");
      const keyword = input.value.trim();

      if (keyword.length < 2) {
        resultsBox.innerHTML = `<p class="text-center text-xs text-amber-300 py-6">2글자 이상 입력해주세요.</p>`;
        return;
      }

      resultsBox.innerHTML = `<p class="text-center text-xs text-cyan-300 py-6">학교 정보를 검색하는 중…</p>`;

      try {
        const schools = await fetchSchoolsByName(keyword);
        if (schools.length === 0) {
          resultsBox.innerHTML = `<p class="text-center text-xs text-slate-400 py-6">검색 결과가 없습니다. 다른 키워드로 검색해보세요.</p>`;
          return;
        }

        // 고등학교 우선 정렬
        schools.sort((a, b) => {
          const aHigh = a.SCHUL_KND_SC_NM === "고등학교" ? 0 : 1;
          const bHigh = b.SCHUL_KND_SC_NM === "고등학교" ? 0 : 1;
          return aHigh - bHigh;
        });

        resultsBox.innerHTML = "";
        schools.forEach((sch) => {
          const item = document.createElement("button");
          item.type = "button";
          item.className = "w-full text-left glass-item rounded-2xl px-4 py-3 flex items-center justify-between gap-2 cursor-pointer";
          const isCurrent = sch.SD_SCHUL_CODE === state.school.schoolCode;

          item.innerHTML = `
            <div class="min-w-0">
              <div class="text-sm font-bold text-white truncate">${sch.SCHUL_NM}</div>
              <div class="text-[11px] text-slate-400 truncate">${sch.SCHUL_KND_SC_NM || ""} · ${sch.LCTN_SC_NM || ""}</div>
            </div>
            <span class="shrink-0 text-[11px] font-bold px-2.5 py-1 rounded-full ${isCurrent ? "bg-cyan-500/25 text-cyan-200 border border-cyan-400/40" : "bg-white/5 text-slate-300 border border-white/10"}">
              ${isCurrent ? "선택됨" : "선택"}
            </span>
          `;

          item.addEventListener("click", () => {
            state.school = {
              atptCode: sch.ATPT_OFCDC_SC_CODE,
              schoolCode: sch.SD_SCHUL_CODE,
              schoolName: sch.SCHUL_NM,
            };
            try {
              localStorage.setItem(STORAGE_KEYS.SCHOOL, JSON.stringify(state.school));
            } catch (err) {
              console.warn("학교 저장 실패:", err);
            }
            updateSchoolDisplay();
            closeSchoolModal();
            findInitialMeal();
          });

          resultsBox.appendChild(item);
        });
      } catch (err) {
        console.error(err);
        resultsBox.innerHTML = `<p class="text-center text-xs text-pink-300 py-6">학교 검색 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요.</p>`;
      }
    }

    // -----------------------------------------------------
    // 8. 초기화
    // -----------------------------------------------------
    function init() {
      initSpaceCanvas();
      loadPreferences();
      renderAllergyGuide();

      // 처음 접속 시 학교 선택 안내 팝업 표시
      const schoolTipPopup = document.getElementById("schoolTipPopup");
      const closeSchoolTipBtn = document.getElementById("closeSchoolTipBtn");
      const dismissSchoolTip = () => {
        if (!schoolTipPopup) return;
        schoolTipPopup.classList.add("hidden");
        schoolTipPopup.classList.remove("inline-flex");
        try {
          localStorage.setItem(STORAGE_KEYS.SCHOOL_TIP_SEEN, "true");
        } catch (err) {
          console.warn(err);
        }
      };

      try {
        if (schoolTipPopup && localStorage.getItem(STORAGE_KEYS.SCHOOL_TIP_SEEN) !== "true") {
          schoolTipPopup.classList.remove("hidden");
          schoolTipPopup.classList.add("inline-flex");
        }
      } catch (err) {
        console.warn(err);
      }

      if (closeSchoolTipBtn) {
        closeSchoolTipBtn.addEventListener("click", dismissSchoolTip);
      }

      document.getElementById("openSchoolModalBtn").addEventListener("click", () => {
        dismissSchoolTip();
        openSchoolModal();
      });
      document.getElementById("closeSchoolModalBtn").addEventListener("click", closeSchoolModal);
      document.getElementById("schoolSearchForm").addEventListener("submit", handleSchoolSearch);
      document.getElementById("schoolModal").addEventListener("click", (e) => {
        if (e.target.id === "schoolModal") closeSchoolModal();
      });

      bindAccordion("extraInfoBtn", "extraInfoContent", "extraInfoChevron");
      bindAccordion("allergyGuideBtn", "allergyGuideContent", "allergyGuideChevron");

      document.getElementById("prevDayBtn").addEventListener("click", () => {
        loadSpecificMeal(addDays(state.currentYmd, -1), state.mealCode);
      });
      document.getElementById("nextDayBtn").addEventListener("click", () => {
        loadSpecificMeal(addDays(state.currentYmd, 1), state.mealCode);
      });
      document.getElementById("todayBtn").addEventListener("click", () => {
        loadSpecificMeal(getTodayYmd(), state.mealCode);
      });

      document.querySelectorAll(".meal-tab").forEach((btn) => {
        btn.addEventListener("click", () => {
          const nextMeal = btn.dataset.meal;
          if (nextMeal === state.mealCode) return;
          loadSpecificMeal(state.currentYmd, nextMeal);
        });
      });

      document.getElementById("allergyToggle").addEventListener("change", (e) => {
        state.showAllergy = e.target.checked;
        try {
          localStorage.setItem(STORAGE_KEYS.SHOW_ALLERGY, String(state.showAllergy));
        } catch (err) {
          console.warn(err);
        }
        if (state.currentMealData) renderMeal();
      });

      findInitialMeal();
    }

    document.addEventListener("DOMContentLoaded", init);
  </script>
</body>
</html>
