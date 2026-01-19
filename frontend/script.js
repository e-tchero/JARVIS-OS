let currentPrediction = null;

function handleKey(e) {
    if (e.key === 'Enter') sendCommand();
}

function log(text, type='system') {
    const area = document.getElementById('logArea');
    const div = document.createElement('div');
    div.className = `log-entry ${type}`;
    div.textContent = text;
    area.appendChild(div);
    area.scrollTop = area.scrollHeight;
}

async function updateStatus() {
    try {
        const res = await fetch('/api/status');
        const data = await res.json();
        const statusEl = document.getElementById('status-indicator');
        if (data.online) {
            statusEl.textContent = "ONLINE";
            statusEl.className = "status online";
        } else {
            statusEl.textContent = "OFFLINE";
            statusEl.className = "status offline";
        }
    } catch (e) {
        console.log("Status check failed");
    }
}

// Check status every 10 seconds
setInterval(updateStatus, 10000);
updateStatus();

async function sendCommand(text = null) {
    const input = document.getElementById('cmdInput');
    const cmd = text || input.value;
    if (!cmd) return;

    if (!text) input.value = '';
    log(`> ${cmd}`, 'user');

    try {
        const res = await fetch('/api/command', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({text: cmd})
        });
        
        if (!res.ok) {
            const errorText = await res.text();
            throw new Error(`Server Error (${res.status}): ${errorText}`);
        }
        
        const data = await res.json();
        
        if (data.status === 'pending_approval') {
            log(`⚠️ Permission requested for: ${data.plan.intent}`, 'system');
            if(confirm("Jarvis needs permission to proceed. Allow?")) {
                await executePlan(data.plan);
            } else {
                log("❌ Action denied by user.", 'error');
            }
        } else if (data.status === 'success') {
            data.results.forEach(r => log(r, 'system'));
            if (data.prediction) {
                showPrediction(data.prediction);
            }
        }
    } catch (e) {
        log(`Error: ${e.message}`, 'error');
    }
}

async function executePlan(plan) {
    try {
        const res = await fetch('/api/execute_plan', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({plan: plan})
        });
        const data = await res.json();
        data.results.forEach(r => log(r, 'system'));
    } catch (e) {
        log(`Execution Error: ${e.message}`, 'error');
    }
}

function showPrediction(pred) {
    const box = document.getElementById('predictionArea');
    const text = document.getElementById('predictionText');
    text.textContent = `Suggested: "${pred.suggested_command}" (${pred.prediction})`;
    box.classList.remove('hidden');
    currentPrediction = pred;
}

function acceptPrediction() {
    if (currentPrediction) {
        sendCommand(currentPrediction.suggested_command);
        dismissPrediction();
    }
}

function dismissPrediction() {
    document.getElementById('predictionArea').classList.add('hidden');
    currentPrediction = null;
}

// Voice Logic (Web Speech API)
let recognition;
if ('webkitSpeechRecognition' in window) {
    recognition = new webkitSpeechRecognition();
    recognition.continuous = false;
    recognition.lang = 'en-US';
    
    recognition.onresult = function(event) {
        const text = event.results[0][0].transcript;
        log(`🎤 Heard: "${text}"`, 'user');
        sendCommand(text);
    };

    recognition.onerror = function(event) {
        log(`Voice Error: ${event.error}`, 'error');
        if (event.error === 'not-allowed') {
            log("Microphone access denied. Check permissions.", 'error');
        } else if (event.error === 'no-speech') {
             // Ignore
        } else if (event.error === 'audio-capture') {
             log("No microphone found or capture failed.", 'error');
        }
    };
} else {
    document.getElementById('voiceBtn').disabled = true;
    log("Voice API not supported in this browser.", 'error');
}

function toggleVoice() {
    if (recognition) {
        try {
             log("🎤 Listening...", 'system');
             recognition.start();
        } catch (e) {
             // Already started
             recognition.stop();
        }
    }
}

function toggleType() {
    document.getElementById('cmdInput').focus();
}
