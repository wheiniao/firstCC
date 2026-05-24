const { invoke } = window.__TAURI__.core;
const { isPermissionGranted, requestPermission, sendNotification } = window.__TAURI__.notification;

const WORK_TIME = 25 * 60;
const SHORT_BREAK_TIME = 5 * 60;
const LONG_BREAK_TIME = 15 * 60;
const POMODOROS_FOR_LONG_BREAK = 4;
const CIRCUMFERENCE = 2 * Math.PI * 90;

let state = {
  mode: 'work',
  timeLeft: WORK_TIME,
  isRunning: false,
  pomodoroCount: 0,
  totalTime: WORK_TIME
};

let intervalId = null;

const elements = {
  timerMinutes: document.getElementById('timer-minutes'),
  timerSeconds: document.getElementById('timer-seconds'),
  modeLabel: document.getElementById('mode-label'),
  progressRing: document.getElementById('progress-ring'),
  pomodoroCount: document.getElementById('pomodoro-count'),
  startPauseBtn: document.getElementById('start-pause-btn'),
  resetBtn: document.getElementById('reset-btn'),
  skipBtn: document.getElementById('skip-btn')
};

function updateDisplay() {
  const minutes = Math.floor(state.timeLeft / 60);
  const seconds = state.timeLeft % 60;
  elements.timerMinutes.textContent = minutes.toString().padStart(2, '0');
  elements.timerSeconds.textContent = seconds.toString().padStart(2, '0');

  const progress = 1 - (state.timeLeft / state.totalTime);
  const offset = CIRCUMFERENCE * (1 - progress);
  elements.progressRing.style.strokeDashoffset = offset;

  elements.pomodoroCount.textContent = state.pomodoroCount;
}

function updateModeLabel() {
  elements.modeLabel.classList.remove('work', 'short-break', 'long-break');
  elements.progressRing.classList.remove('work', 'short-break', 'long-break');

  let modeText = '';
  switch (state.mode) {
    case 'work':
      modeText = '工作时间';
      elements.modeLabel.classList.add('work');
      elements.progressRing.classList.add('work');
      break;
    case 'short-break':
      modeText = '短休息';
      elements.modeLabel.classList.add('short-break');
      elements.progressRing.classList.add('short-break');
      break;
    case 'long-break':
      modeText = '长休息';
      elements.modeLabel.classList.add('long-break');
      elements.progressRing.classList.add('long-break');
      break;
  }
  elements.modeLabel.textContent = modeText;
}

async function notify(title, body) {
  try {
    let permitted = await isPermissionGranted();
    if (!permitted) {
      const permission = await requestPermission();
      permitted = permission === 'granted';
    }
    if (permitted) {
      sendNotification({ title, body });
    }
  } catch (e) {
    console.error('Notification error:', e);
  }
}

function getNextMode() {
  if (state.mode === 'work') {
    const newCount = state.pomodoroCount + 1;
    if (newCount >= POMODOROS_FOR_LONG_BREAK) {
      return { mode: 'long-break', pomodoroCount: 0 };
    } else {
      return { mode: 'short-break', pomodoroCount: newCount };
    }
  } else {
    return { mode: 'work', pomodoroCount: state.pomodoroCount };
  }
}

function getTimeForMode(mode) {
  switch (mode) {
    case 'work': return WORK_TIME;
    case 'short-break': return SHORT_BREAK_TIME;
    case 'long-break': return LONG_BREAK_TIME;
  }
}

function tick() {
  if (state.timeLeft > 0) {
    state.timeLeft--;
    updateDisplay();
  } else {
    clearInterval(intervalId);
    intervalId = null;
    state.isRunning = false;
    elements.startPauseBtn.textContent = '开始';

    if (state.mode === 'work') {
      notify('番茄钟', '工作时间结束！休息一下吧');
    } else {
      notify('番茄钟', '休息结束！继续工作');
    }

    const next = getNextMode();
    state.mode = next.mode;
    state.pomodoroCount = next.pomodoroCount;
    state.timeLeft = getTimeForMode(state.mode);
    state.totalTime = state.timeLeft;
    updateModeLabel();
    updateDisplay();
  }
}

function start() {
  if (intervalId) return;
  state.isRunning = true;
  elements.startPauseBtn.textContent = '暂停';
  intervalId = setInterval(tick, 1000);
}

function pause() {
  if (intervalId) {
    clearInterval(intervalId);
    intervalId = null;
  }
  state.isRunning = false;
  elements.startPauseBtn.textContent = '开始';
}

function reset() {
  pause();
  state.timeLeft = getTimeForMode(state.mode);
  state.totalTime = state.timeLeft;
  updateDisplay();
}

function skip() {
  if (intervalId) {
    clearInterval(intervalId);
    intervalId = null;
  }
  state.isRunning = false;
  elements.startPauseBtn.textContent = '开始';

  const next = getNextMode();
  state.mode = next.mode;
  state.pomodoroCount = next.pomodoroCount;
  state.timeLeft = getTimeForMode(state.mode);
  state.totalTime = state.timeLeft;
  updateModeLabel();
  updateDisplay();
}

elements.startPauseBtn.addEventListener('click', () => {
  if (state.isRunning) {
    pause();
  } else {
    start();
  }
});

elements.resetBtn.addEventListener('click', reset);
elements.skipBtn.addEventListener('click', skip);

elements.progressRing.style.strokeDasharray = CIRCUMFERENCE;
updateModeLabel();
updateDisplay();
