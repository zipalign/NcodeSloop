(function () {
  const popup = document.getElementById('audio-popup');
  const canvas = document.getElementById('audio-equalizer');
  const creditsElement = document.getElementById('audio-credits');

  if (!popup || !canvas) return;

  const context = canvas.getContext('2d');
  const margin = 16;
  let audio = null;
  let audioContext = null;
  let analyser = null;
  let dataArray = null;
  let animationFrame = null;
  let creditsTimeout = null;

  const bars = 10;
  const gap = 6;
  const credits = {
    it: '',
    en: ''
  };

  function getAccent() {
    return getComputedStyle(document.documentElement)
      .getPropertyValue('--green')
      .trim();
  }

  function drawIdle() {
    const width = canvas.width;
    const height = canvas.height;
    const barWidth = (width - (bars - 1) * gap) / bars;

    context.clearRect(0, 0, width, height);
    context.fillStyle = getAccent();

    for (let i = 0; i < bars; i++) {
      const wave = Math.sin(Date.now() / 180 + i * 0.8);
      const barHeight = 4 + ((wave + 1) / 2) * 6;
      context.fillRect(i * (barWidth + gap), height - barHeight, barWidth, barHeight);
    }

    animationFrame = requestAnimationFrame(drawIdle);
  }

  function drawAudio() {
    const width = canvas.width;
    const height = canvas.height;
    const barWidth = (width - (bars - 1) * gap) / bars;

    analyser.getByteFrequencyData(dataArray);
    context.clearRect(0, 0, width, height);

    const accent = getAccent();

    for (let i = 0; i < bars; i++) {
      const start = Math.floor((i / bars) * dataArray.length * 0.65);
      const end = Math.floor(((i + 1) / bars) * dataArray.length * 0.65);
      let sum = 0;

      for (let j = start; j < end; j++) {
        sum += dataArray[j];
      }

      const average = sum / Math.max(1, end - start);
      const normalized = average / 255;
      const boosted = Math.pow(normalized, 0.65);
      const barHeight = 3 + boosted * (height - 3);
      const x = i * (barWidth + gap);
      const y = height - barHeight;

      context.save();
      context.beginPath();
      context.rect(x, y, barWidth, barHeight);
      context.clip();

      context.fillStyle = accent;
      context.fillRect(x, y, barWidth, barHeight);

      context.fillStyle = 'rgba(0, 0, 0, 0.45)';

      for (let scanY = y; scanY < height; scanY += 3) {
        context.fillRect(x, scanY, barWidth, 1);
      }

      context.restore();
    }

    animationFrame = requestAnimationFrame(drawAudio);
  }

  function placePopup(link) {
    const rect = link.getBoundingClientRect();
    const popupWidth = popup.offsetWidth;
    const popupHeight = popup.offsetHeight;

    let left = rect.left + rect.width / 2 - popupWidth / 2;
    let top = rect.bottom + 10;

    left = Math.max(margin, Math.min(left, window.innerWidth - popupWidth - margin));
    top = Math.min(top, window.innerHeight - popupHeight - margin);

    popup.style.left = left + 'px';
    popup.style.top = top + 'px';
  }

  function startAudio(link) {
    const audioUrl = link.dataset.audio;

    if (!audioUrl) {
      console.error('Audio popup: attributo data-audio mancante.');
      return;
    }

    audio = new Audio(audioUrl);
    audio.loop = false;

    audio.addEventListener('error', () => {
      console.error('Audio popup: impossibile caricare il file audio:', audioUrl);
    });

    audio.addEventListener('ended', () => {
      showCredits();
    });

    audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const source = audioContext.createMediaElementSource(audio);
    analyser = audioContext.createAnalyser();
    analyser.fftSize = 256;
    dataArray = new Uint8Array(analyser.frequencyBinCount);

    source.connect(analyser);
    analyser.connect(audioContext.destination);

    audio.play().catch(error => {
      console.error('Audio popup: riproduzione non avviata.', error);
    });

    drawAudio();
  }

  function showCredits() {
    cancelAnimationFrame(animationFrame);

    const fade = setInterval(() => {
      let hasSignal = false;

      for (let i = 0; i < dataArray.length; i++) {
        if (dataArray[i] > 0) {
          hasSignal = true;
          break;
        }
      }

      if (!hasSignal) {
        clearInterval(fade);
        drawIdle();
        typeCredits();
        return;
      }

      analyser.getByteFrequencyData(dataArray);
    }, 50);
  }

  function typeCredits() {
    const language = document.documentElement.lang || 'en';
    const text = credits[language] || credits.en;
    const speed = 18;

    if (!text) return;

    let index = 0;

    function type() {
      if (index <= text.length) {
        canvas.style.opacity = '0';
        popup.classList.add('credits');
        popup.setAttribute('aria-label', text);
        creditsElement.textContent = text.slice(0, index);
        index++;
        creditsTimeout = setTimeout(type, speed);
      }
    }

    type();
  }

  function openPopup(event) {
    const link = event.target.closest('.audio-link');

    if (!link) return;

    event.preventDefault();

    placePopup(link);
    popup.classList.add('open');
    popup.setAttribute('aria-hidden', 'false');

    if (!audio) {
      startAudio(link);
    } else if (audio.paused) {
      audio.play().catch(error => {
        console.error('Audio popup: riproduzione non avviata.', error);
      });
      cancelAnimationFrame(animationFrame);
      drawAudio();
    }
  }

  function closePopup() {
    popup.classList.remove('open');
    popup.setAttribute('aria-hidden', 'true');

    if (audio) {
      audio.pause();
    }

    cancelAnimationFrame(animationFrame);
    clearTimeout(creditsTimeout);
    creditsElement.textContent = '';
    popup.classList.remove('credits');
    canvas.style.opacity = '1';
    drawIdle();
  }

  document.addEventListener('click', event => {
    if (event.target.closest('.audio-link')) {
      openPopup(event);
      return;
    }

    if (popup.classList.contains('open') && !popup.contains(event.target)) {
      closePopup();
    }
  });

  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && popup.classList.contains('open')) {
      closePopup();
    }
  });

  drawIdle();
})();