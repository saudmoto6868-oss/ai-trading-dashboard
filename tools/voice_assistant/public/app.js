/**
 * Gemini Live Companion - Core Client Engine
 * Direct WebSocket connection to gemini-3.8-live with bidirectional audio & live transcription.
 */

// Configuration & State
const state = {
  apiKey: '',
  model: 'gemini-3.8-live',
  voice: 'Aoede',
  systemInstruction: 'You are Gemini Live Companion, a fast, friendly, and ultra-low-latency voice assistant. Respond concisely in natural spoken language. Seamlessly converse in Arabic (العربية) or English depending on what the user speaks. Keep your responses short, direct, and conversational.',
  mode: 'continuous', // 'continuous' | 'ptt'
  
  // Connection & Audio
  isConnected: false,
  isRecording: false,
  isSpeaking: false,
  isMuted: false,
  
  ws: null,
  inputAudioCtx: null,
  outputAudioCtx: null,
  micStream: null,
  audioWorkletNode: null,
  scriptProcessorNode: null,
  inputAnalyser: null,
  outputAnalyser: null,
  
  // Audio Playback Queue
  activeAudioSources: [],
  nextPlayTime: 0,
  
  // Transcription turns
  currentUserTurn: null,
  currentModelTurn: null,
};

// DOM Elements
const elements = {
  modelBadge: document.getElementById('modelBadge'),
  statusIndicator: document.getElementById('statusIndicator'),
  statusText: document.getElementById('statusText'),
  settingsToggleBtn: document.getElementById('settingsToggleBtn'),
  settingsDrawer: document.getElementById('settingsDrawer'),
  closeSettingsBtn: document.getElementById('closeSettingsBtn'),
  saveSettingsBtn: document.getElementById('saveSettingsBtn'),
  apiKeyInput: document.getElementById('apiKeyInput'),
  toggleApiKeyVis: document.getElementById('toggleApiKeyVis'),
  voiceSelect: document.getElementById('voiceSelect'),
  modelSelect: document.getElementById('modelSelect'),
  systemInstructionInput: document.getElementById('systemInstructionInput'),
  
  visualizerCanvas: document.getElementById('visualizerCanvas'),
  visualizerOrb: document.getElementById('visualizerOrb'),
  heroStatus: document.getElementById('heroStatus'),
  
  transcriptionContainer: document.getElementById('transcriptionContainer'),
  emptyState: document.getElementById('emptyState'),
  chatFeed: document.getElementById('chatFeed'),
  interimPreview: document.getElementById('interimPreview'),
  interimRole: document.getElementById('interimRole'),
  interimText: document.getElementById('interimText'),
  
  interruptBtn: document.getElementById('interruptBtn'),
  modeContinuousBtn: document.getElementById('modeContinuousBtn'),
  modePttBtn: document.getElementById('modePttBtn'),
  clearChatBtn: document.getElementById('clearChatBtn'),
  mainActionBtn: document.getElementById('mainActionBtn'),
  mainBtnLabel: document.getElementById('mainBtnLabel'),
};

// =========================================================================
// Initialization & Config
// =========================================================================
async function init() {
  loadStoredSettings();
  await fetchServerConfig();
  setupEventListeners();
  initVisualizer();
}

function loadStoredSettings() {
  const savedKey = localStorage.getItem('gemini_live_api_key');
  if (savedKey) {
    state.apiKey = savedKey;
    elements.apiKeyInput.value = savedKey;
  }
  const savedVoice = localStorage.getItem('gemini_live_voice');
  if (savedVoice) {
    state.voice = savedVoice;
    elements.voiceSelect.value = savedVoice;
  }
  const savedModel = localStorage.getItem('gemini_live_model');
  if (savedModel) {
    state.model = savedModel;
    elements.modelSelect.value = savedModel;
    elements.modelBadge.textContent = savedModel;
  }
  const savedPrompt = localStorage.getItem('gemini_live_system_prompt');
  if (savedPrompt) {
    state.systemInstruction = savedPrompt;
    elements.systemInstructionInput.value = savedPrompt;
  }
}

async function fetchServerConfig() {
  try {
    const res = await fetch('/api/config');
    if (res.ok) {
      const data = await res.json();
      if (data.apiKey && !state.apiKey) {
        state.apiKey = data.apiKey;
        elements.apiKeyInput.value = data.apiKey;
        console.log('API Key automatically loaded from server environment.');
      }
    }
  } catch (err) {
    console.warn('Local config server not available or running standalone.');
  }
}

function setupEventListeners() {
  // Settings drawer
  elements.settingsToggleBtn.addEventListener('click', () => {
    elements.settingsDrawer.classList.toggle('hidden');
  });
  elements.closeSettingsBtn.addEventListener('click', () => {
    elements.settingsDrawer.classList.add('hidden');
  });
  elements.toggleApiKeyVis.addEventListener('click', () => {
    const isPw = elements.apiKeyInput.type === 'password';
    elements.apiKeyInput.type = isPw ? 'text' : 'password';
    elements.toggleApiKeyVis.textContent = isPw ? 'إخفاء' : 'عرض';
  });
  elements.saveSettingsBtn.addEventListener('click', saveSettings);

  // Main Action (Connect / Disconnect)
  elements.mainActionBtn.addEventListener('click', handleMainActionClick);
  elements.visualizerOrb.addEventListener('click', handleMainActionClick);

  // Interrupt button & Spacebar shortcut
  elements.interruptBtn.addEventListener('click', () => interruptCurrentSpeech('manual'));
  window.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && e.target.tagName !== 'INPUT' && e.target.tagName !== 'TEXTAREA') {
      e.preventDefault();
      if (state.mode === 'ptt') {
        if (!state.isRecording && state.isConnected) startPttRecording();
      } else {
        interruptCurrentSpeech('manual');
      }
    }
  });

  window.addEventListener('keyup', (e) => {
    if (e.code === 'Space' && state.mode === 'ptt') {
      e.preventDefault();
      if (state.isRecording && state.isConnected) stopPttRecording();
    }
  });

  // PTT Mode Buttons
  elements.modeContinuousBtn.addEventListener('click', () => setMode('continuous'));
  elements.modePttBtn.addEventListener('click', () => setMode('ptt'));

  // Push to talk mouse/touch events on main button
  elements.mainActionBtn.addEventListener('mousedown', (e) => {
    if (state.isConnected && state.mode === 'ptt') {
      e.preventDefault();
      startPttRecording();
    }
  });
  elements.mainActionBtn.addEventListener('mouseup', () => {
    if (state.isConnected && state.mode === 'ptt') {
      stopPttRecording();
    }
  });
  elements.mainActionBtn.addEventListener('mouseleave', () => {
    if (state.isConnected && state.mode === 'ptt' && state.isRecording) {
      stopPttRecording();
    }
  });

  // Clear chat
  elements.clearChatBtn.addEventListener('click', clearChat);
}

function saveSettings() {
  const key = elements.apiKeyInput.value.trim();
  if (key) {
    state.apiKey = key;
    localStorage.setItem('gemini_live_api_key', key);
  }
  state.voice = elements.voiceSelect.value;
  localStorage.setItem('gemini_live_voice', state.voice);

  state.model = elements.modelSelect.value;
  localStorage.setItem('gemini_live_model', state.model);
  elements.modelBadge.textContent = state.model;

  state.systemInstruction = elements.systemInstructionInput.value.trim();
  localStorage.setItem('gemini_live_system_prompt', state.systemInstruction);

  elements.settingsDrawer.classList.add('hidden');
  updateHeroStatus('تم حفظ الإعدادات');
  setTimeout(() => updateHeroStatus(state.isConnected ? 'متصل وجاهز' : 'جاهز للاتصال'), 2000);
}

function setMode(mode) {
  state.mode = mode;
  if (mode === 'continuous') {
    elements.modeContinuousBtn.classList.add('active');
    elements.modePttBtn.classList.remove('active');
    if (state.isConnected) {
      startAudioRecording();
      elements.mainBtnLabel.textContent = 'كتم الصوت (Mute)';
    }
  } else {
    elements.modePttBtn.classList.add('active');
    elements.modeContinuousBtn.classList.remove('active');
    if (state.isConnected) {
      stopAudioRecording();
      elements.mainBtnLabel.textContent = 'اضغط مع الاستمرار للتحدث';
    }
  }
}

function clearChat() {
  elements.chatFeed.innerHTML = '';
  elements.emptyState.classList.remove('hidden');
  state.currentUserTurn = null;
  state.currentModelTurn = null;
}

// =========================================================================
// Connection & Gemini 3.8 Live WebSocket
// =========================================================================
async function handleMainActionClick() {
  if (!state.isConnected) {
    await startLiveSession();
  } else {
    if (state.mode === 'continuous') {
      // Toggle mute/unmute
      toggleMute();
    } else {
      // In PTT mode, normal click disconnects
      disconnectLiveSession();
    }
  }
}

async function startLiveSession() {
  if (!state.apiKey) {
    elements.settingsDrawer.classList.remove('hidden');
    elements.apiKeyInput.focus();
    updateHeroStatus('يرجى إدخال Gemini API Key أولاً', 'interrupted');
    return;
  }

  updateConnectionStatus('connecting', 'جاري الاتصال...');
  updateHeroStatus('جاري إنشاء اتصال آمن بـ gemini-3.8-live...');

  try {
    // 1. Initialize Audio Contexts
    await setupAudioContexts();

    // 2. Open WebSocket directly to Google Gemini Live API
    const wsUrl = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${state.apiKey}`;
    state.ws = new WebSocket(wsUrl);

    state.ws.onopen = () => {
      console.log('WebSocket connection established with Gemini Live API');
      sendInitialSetup();
      state.isConnected = true;
      updateConnectionStatus('connected', 'متصل مباشر');
      updateHeroStatus('المساعد يستمع إليك الآن...', 'active');

      elements.mainActionBtn.classList.remove('connect-mode');
      elements.mainActionBtn.classList.add('live-mode');
      elements.mainBtnLabel.textContent = state.mode === 'continuous' ? 'كتم الصوت (Mute)' : 'اضغط مع الاستمرار للتحدث';

      if (state.mode === 'continuous') {
        startAudioRecording();
      }
    };

    state.ws.onmessage = async (event) => {
      try {
        let data = event.data;
        if (data instanceof Blob) {
          data = await data.text();
        }
        const response = JSON.parse(data);
        handleServerMessage(response);
      } catch (err) {
        console.error('Failed to parse server message:', err);
      }
    };

    state.ws.onerror = (err) => {
      console.error('WebSocket Error:', err);
      updateHeroStatus('خطأ في الاتصال بالخدمة', 'interrupted');
    };

    state.ws.onclose = (event) => {
      console.log('WebSocket closed:', event.code, event.reason);
      cleanupLiveSession();
      updateConnectionStatus('disconnected', 'غير متصل');
      updateHeroStatus('انقطع الاتصال', 'interrupted');
      setTimeout(() => updateHeroStatus('جاهز للاتصال'), 3000);
    };

  } catch (err) {
    console.error('Session start error:', err);
    cleanupLiveSession();
    updateConnectionStatus('disconnected', 'فشل الاتصال');
    updateHeroStatus('تعذر فتح المايكروفون أو الاتصال', 'interrupted');
  }
}

function sendInitialSetup() {
  const setupMessage = {
    setup: {
      model: `models/${state.model}`,
      generationConfig: {
        responseModalities: ['AUDIO'],
        speechConfig: {
          voiceConfig: {
            prebuiltVoiceConfig: {
              voiceName: state.voice
            }
          }
        }
      },
      systemInstruction: {
        parts: [
          { text: state.systemInstruction }
        ]
      },
      inputAudioTranscription: {},
      outputAudioTranscription: {}
    }
  };

  console.log('Sending Setup Message:', setupMessage);
  state.ws.send(JSON.stringify(setupMessage));
}

function disconnectLiveSession() {
  if (state.ws) {
    try {
      state.ws.close();
    } catch (e) {}
  }
  cleanupLiveSession();
}

function cleanupLiveSession() {
  state.isConnected = false;
  state.isRecording = false;
  state.isSpeaking = false;
  state.isMuted = false;

  stopAudioRecording();
  stopAudioPlayback();

  elements.mainActionBtn.classList.remove('live-mode', 'muted', 'ptt-active');
  elements.mainActionBtn.classList.add('connect-mode');
  elements.mainBtnLabel.textContent = 'بدء المحادثة الصوتية';
  elements.visualizerOrb.className = 'visualizer-orb';
}

function toggleMute() {
  state.isMuted = !state.isMuted;
  if (state.isMuted) {
    elements.mainActionBtn.classList.add('muted');
    elements.mainBtnLabel.textContent = 'إلغاء كتم الصوت (Unmute)';
    updateHeroStatus('المايكروفون مكتوم');
    updateConnectionStatus('connected', 'مكتوم');
  } else {
    elements.mainActionBtn.classList.remove('muted');
    elements.mainBtnLabel.textContent = 'كتم الصوت (Mute)';
    updateHeroStatus('المساعد يستمع إليك الآن...', 'active');
    updateConnectionStatus('listening', 'يستمع...');
  }
}

// =========================================================================
// Server Message Processing & Live Transcription
// =========================================================================
function handleServerMessage(message) {
  // Check for serverContent
  const content = message.serverContent;
  if (!content) return;

  // 1. Interruption check (Gemini detects user barge-in)
  if (content.interrupted === true) {
    console.log('⚡ Interruption signal received from Gemini');
    interruptCurrentSpeech('barge-in');
  }

  // 2. User Input Transcription (Speech-to-Text)
  if (content.inputTranscription && content.inputTranscription.text) {
    handleInputTranscription(content.inputTranscription.text);
  }

  // 3. Model Output Audio Streaming
  if (content.modelTurn && content.modelTurn.parts) {
    for (const part of content.modelTurn.parts) {
      if (part.inlineData && part.inlineData.data) {
        playAudioChunk(part.inlineData.data);
      }
    }
  }

  // 4. Model Output Transcription (Text of what Gemini says)
  if (content.outputTranscription && content.outputTranscription.text) {
    handleOutputTranscription(content.outputTranscription.text);
  }

  // 5. Turn Complete
  if (content.turnComplete === true) {
    finalizeTurn();
  }
}

function handleInputTranscription(text) {
  elements.emptyState.classList.add('hidden');

  if (!state.currentUserTurn) {
    state.currentUserTurn = createTurnCard('user');
    elements.chatFeed.appendChild(state.currentUserTurn.card);
  }

  state.currentUserTurn.bubble.textContent += text;
  state.currentUserTurn.bubble.classList.add('streaming');
  scrollChatToBottom();

  // Show floating interim preview
  elements.interimRole.textContent = 'أنت:';
  elements.interimText.textContent = state.currentUserTurn.bubble.textContent;
  elements.interimPreview.classList.remove('hidden');

  updateConnectionStatus('listening', 'أنت تتحدث...');
  elements.visualizerOrb.className = 'visualizer-orb listening';
}

function handleOutputTranscription(text) {
  elements.emptyState.classList.add('hidden');

  if (!state.currentModelTurn) {
    state.currentModelTurn = createTurnCard('model');
    elements.chatFeed.appendChild(state.currentModelTurn.card);
  }

  state.currentModelTurn.bubble.textContent += text;
  state.currentModelTurn.bubble.classList.add('streaming');
  scrollChatToBottom();

  // Show floating interim preview
  elements.interimRole.textContent = 'Gemini:';
  elements.interimText.textContent = state.currentModelTurn.bubble.textContent;
  elements.interimPreview.classList.remove('hidden');

  updateConnectionStatus('speaking', 'Gemini يتحدث...');
  updateHeroStatus('Gemini يتحدث...', 'speaking');
  elements.visualizerOrb.className = 'visualizer-orb speaking';
}

function finalizeTurn() {
  if (state.currentUserTurn) {
    state.currentUserTurn.bubble.classList.remove('streaming');
    state.currentUserTurn = null;
  }
  if (state.currentModelTurn) {
    state.currentModelTurn.bubble.classList.remove('streaming');
    state.currentModelTurn = null;
  }
  elements.interimPreview.classList.add('hidden');

  if (state.isConnected && !state.isSpeaking) {
    updateConnectionStatus('connected', 'يستمع...');
    updateHeroStatus('المساعد يستمع إليك الآن...', 'active');
    elements.visualizerOrb.className = 'visualizer-orb';
  }
}

function createTurnCard(role) {
  const card = document.createElement('div');
  card.className = `turn-card ${role}`;

  const meta = document.createElement('div');
  meta.className = 'turn-meta';
  const roleName = role === 'user' ? 'أنت' : 'Gemini 3.8';
  const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  meta.innerHTML = `<span>${roleName}</span> · <span>${time}</span>`;

  const bubble = document.createElement('div');
  bubble.className = 'turn-bubble';

  // Automatically detect Arabic text direction
  bubble.setAttribute('dir', 'auto');

  card.appendChild(meta);
  card.appendChild(bubble);

  return { card, bubble, role };
}

function scrollChatToBottom() {
  elements.transcriptionContainer.scrollTop = elements.transcriptionContainer.scrollHeight;
}

// =========================================================================
// Audio Pipeline: Web Audio API (Microphone Input & Gemini Output)
// =========================================================================
async function setupAudioContexts() {
  // Input context for recording (16kHz target)
  const AudioContextClass = window.AudioContext || window.webkitAudioContext;
  
  if (!state.inputAudioCtx || state.inputAudioCtx.state === 'closed') {
    state.inputAudioCtx = new AudioContextClass({ sampleRate: 16000 });
  }
  if (state.inputAudioCtx.state === 'suspended') {
    await state.inputAudioCtx.resume();
  }

  // Output context for playback (24kHz Gemini Live rate)
  if (!state.outputAudioCtx || state.outputAudioCtx.state === 'closed') {
    state.outputAudioCtx = new AudioContextClass({ sampleRate: 24000 });
  }
  if (state.outputAudioCtx.state === 'suspended') {
    await state.outputAudioCtx.resume();
  }

  // Analysers for Visualizer
  state.inputAnalyser = state.inputAudioCtx.createAnalyser();
  state.inputAnalyser.fftSize = 64;

  state.outputAnalyser = state.outputAudioCtx.createAnalyser();
  state.outputAnalyser.fftSize = 64;
}

async function startAudioRecording() {
  if (state.isRecording) return;

  try {
    const stream = await navigator.mediaDevices.getUserMedia({
      audio: {
        channelCount: 1,
        echoCancellation: true,
        noiseSuppression: true,
        autoGainControl: true,
      }
    });

    state.micStream = stream;
    const source = state.inputAudioCtx.createMediaStreamSource(stream);
    source.connect(state.inputAnalyser);

    // Try AudioWorklet first, fall back to ScriptProcessor
    try {
      await state.inputAudioCtx.audioWorklet.addModule('audio-processor.js');
      state.audioWorkletNode = new AudioWorkletNode(state.inputAudioCtx, 'pcm-processor');
      state.audioWorkletNode.port.onmessage = (event) => {
        if (!state.isMuted && state.isConnected && (state.mode === 'continuous' || state.isRecording)) {
          sendAudioChunk(event.data);
        }
      };
      source.connect(state.audioWorkletNode);
      // Keep worklet alive by connecting to muted destination
      const silentGain = state.inputAudioCtx.createGain();
      silentGain.gain.value = 0;
      state.audioWorkletNode.connect(silentGain);
      silentGain.connect(state.inputAudioCtx.destination);
    } catch (workletErr) {
      console.warn('AudioWorklet failed, falling back to ScriptProcessor:', workletErr);
      setupScriptProcessorFallback(source);
    }

    state.isRecording = true;
    console.log('Microphone recording started');
  } catch (err) {
    console.error('Error accessing microphone:', err);
    updateHeroStatus('تعذر الوصول إلى المايكروفون. يرجى تفعيل الصلاحية', 'interrupted');
  }
}

function setupScriptProcessorFallback(source) {
  const bufferSize = 2048;
  state.scriptProcessorNode = state.inputAudioCtx.createScriptProcessor(bufferSize, 1, 1);
  const pcmBuffer = new Int16Array(bufferSize);

  state.scriptProcessorNode.onaudioprocess = (e) => {
    if (!state.isConnected || state.isMuted) return;
    if (state.mode === 'ptt' && !state.isRecording) return;

    const inputData = e.inputBuffer.getChannelData(0);
    for (let i = 0; i < inputData.length; i++) {
      let s = Math.max(-1, Math.min(1, inputData[i]));
      pcmBuffer[i] = s < 0 ? s * 0x8000 : s * 0x7FFF;
    }
    sendAudioChunk(pcmBuffer.slice());
  };

  source.connect(state.scriptProcessorNode);
  state.scriptProcessorNode.connect(state.inputAudioCtx.destination);
}

function stopAudioRecording() {
  state.isRecording = false;
  if (state.micStream) {
    state.micStream.getTracks().forEach(track => track.stop());
    state.micStream = null;
  }
  if (state.audioWorkletNode) {
    try { state.audioWorkletNode.disconnect(); } catch (e) {}
    state.audioWorkletNode = null;
  }
  if (state.scriptProcessorNode) {
    try { state.scriptProcessorNode.disconnect(); } catch (e) {}
    state.scriptProcessorNode = null;
  }
}

function sendAudioChunk(int16Buffer) {
  if (!state.ws || state.ws.readyState !== WebSocket.OPEN) return;

  // Convert Int16Array to base64
  const bytes = new Uint8Array(int16Buffer.buffer, int16Buffer.byteOffset, int16Buffer.byteLength);
  let binary = '';
  const len = bytes.byteLength;
  for (let i = 0; i < len; i++) {
    binary += String.fromCharCode(bytes[i]);
  }
  const base64Data = btoa(binary);

  const realtimeMessage = {
    realtimeInput: {
      mediaChunks: [
        {
          mimeType: 'audio/pcm;rate=16000',
          data: base64Data
        }
      ]
    }
  };

  state.ws.send(JSON.stringify(realtimeMessage));
}

// =========================================================================
// Audio Playback (Gemini Output)
// =========================================================================
function playAudioChunk(base64Data) {
  if (!state.outputAudioCtx) return;

  try {
    // Decode base64 to binary bytes
    const binary = atob(base64Data);
    const len = binary.length;
    const bytes = new Uint8Array(len);
    for (let i = 0; i < len; i++) {
      bytes[i] = binary.charCodeAt(i);
    }

    // Convert raw 16-bit PCM (little-endian) to Float32
    const int16Array = new Int16Array(bytes.buffer, bytes.byteOffset, bytes.byteLength / 2);
    const float32Array = new Float32Array(int16Array.length);
    for (let i = 0; i < int16Array.length; i++) {
      float32Array[i] = int16Array[i] / 32768.0;
    }

    // Create 24kHz audio buffer
    const audioBuffer = state.outputAudioCtx.createBuffer(1, float32Array.length, 24000);
    audioBuffer.getChannelData(0).set(float32Array);

    // Schedule seamlessly
    const source = state.outputAudioCtx.createBufferSource();
    source.buffer = audioBuffer;
    source.connect(state.outputAnalyser);
    state.outputAnalyser.connect(state.outputAudioCtx.destination);

    const now = state.outputAudioCtx.currentTime;
    const startTime = Math.max(now, state.nextPlayTime);
    source.start(startTime);
    state.nextPlayTime = startTime + audioBuffer.duration;

    state.activeAudioSources.push(source);
    state.isSpeaking = true;

    source.onended = () => {
      const index = state.activeAudioSources.indexOf(source);
      if (index > -1) state.activeAudioSources.splice(index, 1);

      if (state.activeAudioSources.length === 0 && state.outputAudioCtx.currentTime >= state.nextPlayTime - 0.05) {
        state.isSpeaking = false;
        if (state.isConnected) {
          updateConnectionStatus('connected', 'يستمع...');
          updateHeroStatus('المساعد يستمع إليك الآن...', 'active');
          elements.visualizerOrb.className = 'visualizer-orb';
        }
      }
    };

  } catch (err) {
    console.error('Error playing audio chunk:', err);
  }
}

function stopAudioPlayback() {
  state.activeAudioSources.forEach(source => {
    try {
      source.stop();
      source.disconnect();
    } catch (e) {}
  });
  state.activeAudioSources.length = 0;

  if (state.outputAudioCtx) {
    state.nextPlayTime = state.outputAudioCtx.currentTime;
  }
  state.isSpeaking = false;
}

// =========================================================================
// Interruption (Barge-in & Manual Stop)
// =========================================================================
function interruptCurrentSpeech(source = 'manual') {
  console.log(`Interrupt triggered (${source})`);
  stopAudioPlayback();

  // If there's an active model turn card, add an interrupted badge
  if (state.currentModelTurn) {
    const badge = document.createElement('div');
    badge.className = 'interrupted-badge';
    badge.innerHTML = `<span>⚡</span> <span>قوطِع الرد (${source === 'manual' ? 'يدوياً' : 'تلقائياً'})</span>`;
    state.currentModelTurn.card.appendChild(badge);
    state.currentModelTurn.bubble.classList.remove('streaming');
    state.currentModelTurn = null;
  }

  elements.interimPreview.classList.add('hidden');
  updateHeroStatus('تمت المقاطعة', 'interrupted');
  elements.visualizerOrb.className = 'visualizer-orb interrupted';

  setTimeout(() => {
    if (state.isConnected) {
      updateHeroStatus('المساعد يستمع إليك الآن...', 'active');
      elements.visualizerOrb.className = 'visualizer-orb';
    }
  }, 1200);
}

// Push To Talk Handlers
function startPttRecording() {
  state.isRecording = true;
  elements.mainActionBtn.classList.add('ptt-active');
  elements.mainBtnLabel.textContent = 'تحدث الآن... (اترك الزر للإرسال)';
  updateHeroStatus('جاري تسجيل صوتك...', 'active');
  updateConnectionStatus('listening', 'تحدث الآن...');
  elements.visualizerOrb.className = 'visualizer-orb listening';
}

function stopPttRecording() {
  state.isRecording = false;
  elements.mainActionBtn.classList.remove('ptt-active');
  elements.mainBtnLabel.textContent = 'اضغط مع الاستمرار للتحدث';
  updateHeroStatus('انتظار رد المساعد...');
  updateConnectionStatus('connected', 'متصل');
  elements.visualizerOrb.className = 'visualizer-orb';
}

// =========================================================================
// Visualizer Canvas & Status Helpers
// =========================================================================
function initVisualizer() {
  const canvas = elements.visualizerCanvas;
  const ctx = canvas.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  canvas.width = canvas.parentElement.clientWidth * dpr;
  canvas.height = canvas.parentElement.clientHeight * dpr;
  ctx.scale(dpr, dpr);

  const inputData = new Uint8Array(32);
  const outputData = new Uint8Array(32);

  function draw() {
    requestAnimationFrame(draw);
    const width = canvas.width / dpr;
    const height = canvas.height / dpr;
    ctx.clearRect(0, 0, width, height);

    if (state.inputAnalyser && (state.isRecording || state.mode === 'continuous') && !state.isMuted) {
      state.inputAnalyser.getByteFrequencyData(inputData);
    }
    if (state.outputAnalyser && state.isSpeaking) {
      state.outputAnalyser.getByteFrequencyData(outputData);
    }

    // Calculate energy levels
    let inputEnergy = 0;
    for (let i = 0; i < inputData.length; i++) inputEnergy += inputData[i];
    inputEnergy = inputEnergy / inputData.length / 255;

    let outputEnergy = 0;
    for (let i = 0; i < outputData.length; i++) outputEnergy += outputData[i];
    outputEnergy = outputEnergy / outputData.length / 255;

    // Draw dynamic smooth waves across canvas
    if (inputEnergy > 0.05 || outputEnergy > 0.05 || state.isConnected) {
      const activeEnergy = Math.max(inputEnergy, outputEnergy);
      const isUserWave = inputEnergy > outputEnergy;

      ctx.beginPath();
      ctx.lineWidth = 2;
      ctx.strokeStyle = isUserWave ? 'rgba(6, 182, 212, 0.4)' : 'rgba(168, 85, 247, 0.4)';

      const numPoints = 20;
      const step = width / numPoints;
      const centerY = height / 2;
      const time = Date.now() * 0.003;

      ctx.moveTo(0, centerY);
      for (let i = 0; i <= numPoints; i++) {
        const x = i * step;
        const wave = Math.sin(i * 0.5 + time) * (activeEnergy * 35);
        ctx.lineTo(x, centerY + wave);
      }
      ctx.stroke();
    }
  }

  draw();
}

function updateConnectionStatus(statusClass, text) {
  elements.statusIndicator.className = `status-indicator ${statusClass}`;
  elements.statusText.textContent = text;
}

function updateHeroStatus(text, type = '') {
  elements.heroStatus.textContent = text;
  elements.heroStatus.className = `hero-status ${type}`;
}

// Launch on DOM ready
document.addEventListener('DOMContentLoaded', init);
