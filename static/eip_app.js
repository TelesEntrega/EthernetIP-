// EtherNet/IP Web Interface JavaScript
// Real-time data monitoring and control

// Update interval (ms)
const UPDATE_INTERVAL = 200; // 5 Hz

// Auto-update data from server
let updateTimer = null;

//========================================
// INITIALIZATION
//========================================
document.addEventListener('DOMContentLoaded', () => {
    console.log('EtherNet/IP Interface loaded');

    // Start auto-update
    startAutoUpdate();

    // Initial status check
    updateStatus();
});

//========================================
// AUTO-UPDATE LOOP
//========================================
function startAutoUpdate() {
    if (updateTimer) {
        clearInterval(updateTimer);
    }

    updateTimer = setInterval(() => {
        updateAllData();
        updateStatus();
    }, UPDATE_INTERVAL);
}

function stopAutoUpdate() {
    if (updateTimer) {
        clearInterval(updateTimer);
        updateTimer = null;
    }
}

//========================================
// DATA FETCHING
//========================================
async function updateAllData() {
    try {
        const response = await fetch('/api/data/all');
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const result = await response.json();
        if (result.success && result.data) {
            displayPLCData(result.data);
            updateLastPacketTime(result.age_ms);
        }
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}

async function updateStatus() {
    try {
        const response = await fetch('/api/status');
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const status = await response.json();
        displayStatus(status);
    } catch (error) {
        console.error('Error fetching status:', error);
        displayStatus({ connected: false, adapter_running: false, error: 'Servidor offline' });
    }
}

//========================================
// DATA DISPLAY
//========================================
function displayPLCData(data) {
    // WORDs
    if (data.words && data.words.length >= 4) {
        document.getElementById('word0').textContent = data.words[0];
        document.getElementById('word1').textContent = data.words[1];
        document.getElementById('word2').textContent = data.words[2];
        document.getElementById('word3').textContent = data.words[3];
    }

    // INTs
    if (data.ints && data.ints.length >= 4) {
        document.getElementById('int4').textContent = data.ints[0];
        document.getElementById('int5').textContent = data.ints[1];
        document.getElementById('int6').textContent = data.ints[2];
        document.getElementById('int7').textContent = data.ints[3];
    }

    // REALs
    if (data.reals && data.reals.length >= 4) {
        document.getElementById('real8').textContent = data.reals[0].toFixed(2);
        document.getElementById('real9').textContent = data.reals[1].toFixed(2);
        document.getElementById('real10').textContent = data.reals[2].toFixed(2);
        document.getElementById('real11').textContent = data.reals[3].toFixed(2);
    }
}

function displayStatus(status) {
    const statusLed = document.getElementById('statusLed');
    const statusText = document.getElementById('statusText');
    const adapterStatus = document.getElementById('adapterStatus');

    if (status.connected && status.adapter_running !== false) {
        statusLed.classList.remove('disconnected');
        statusText.textContent = 'Conectado';
        adapterStatus.textContent = 'Rodando';
    } else {
        statusLed.classList.add('disconnected');
        statusText.textContent = 'Desconectado';
        adapterStatus.textContent = 'Offline';
    }
}

function updateLastPacketTime(ageMs) {
    const elem = document.getElementById('lastPacket');
    if (ageMs !== null && ageMs !== undefined) {
        elem.textContent = ageMs;
    } else {
        elem.textContent = '--';
    }
}

//========================================
// DATA SENDING
//========================================
async function sendAllData() {
    // Collect all 16 INT values from inputs
    const values = [];
    for (let i = 0; i < 16; i++) {
        const input = document.getElementById(`pcInt${i}`);
        const value = parseInt(input.value) || 0;

        // Validate range
        if (value < -32768 || value > 32767) {
            showMessage(`Valor em INT[${i}] fora do range (-32768 a 32767)`, 'error');
            return;
        }

        values.push(value);
    }

    // Send to server
    try {
        const response = await fetch('/api/pc_to_plc/write', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ values })
        });

        const result = await response.json();

        if (result.success) {
            showMessage('✓ Dados enviados para o PLC com sucesso', 'success');
        } else {
            showMessage(`✗ Erro: ${result.error || 'Falha desconhecida'}`, 'error');
        }
    } catch (error) {
        showMessage(`✗ Erro de comunicação: ${error.message}`, 'error');
    }
}

async function resetAll() {
    // Set all inputs to 0
    for (let i = 0; i < 16; i++) {
        document.getElementById(`pcInt${i}`).value = '0';
    }

    // Send zeros to PLC
    try {
        const response = await fetch('/api/control/reset', {
            method: 'POST'
        });

        const result = await response.json();

        if (result.success) {
            showMessage('✓ Reset enviado - Todos os valores zerados', 'success');
        } else {
            showMessage(`✗ Erro: ${result.error || 'Falha ao resetar'}`, 'error');
        }
    } catch (error) {
        showMessage(`✗ Erro: ${error.message}`, 'error');
    }
}

async function quickCommand(command) {
    let endpoint = '';
    let message = '';

    switch (command) {
        case 'start':
            endpoint = '/api/control/start';
            message = 'START';
            break;
        case 'stop':
            endpoint = '/api/control/stop';
            message = 'STOP';
            break;
        case 'reset':
            endpoint = '/api/control/reset';
            message = 'RESET';
            // Also reset UI
            for (let i = 0; i < 16; i++) {
                document.getElementById(`pcInt${i}`).value = '0';
            }
            break;
        default:
            return;
    }

    try {
        const response = await fetch(endpoint, { method: 'POST' });
        const result = await response.json();

        if (result.success) {
            showMessage(`✓ Comando ${message} enviado`, 'success');
        } else {
            showMessage(`✗ Erro ao enviar ${message}`, 'error');
        }
    } catch (error) {
        showMessage(`✗ Erro: ${error.message}`, 'error');
    }
}

//========================================
// UI FEEDBACK
//========================================
function showMessage(text, type) {
    // Remove existing messages
    const existing = document.querySelectorAll('.message');
    existing.forEach(msg => msg.remove());

    // Create new message
    const msg = document.createElement('div');
    msg.className = `message message-${type}`;
    msg.textContent = text;

    document.body.appendChild(msg);

    // Auto-remove after 3 seconds
    setTimeout(() => {
        msg.style.opacity = '0';
        setTimeout(() => msg.remove(), 300);
    }, 3000);
}

//========================================
// KEYBOARD SHORTCUTS
//========================================
document.addEventListener('keydown', (e) => {
    // Ctrl+Enter: Send data
    if (e.ctrlKey && e.key === 'Enter') {
        e.preventDefault();
        sendAllData();
    }

    // Ctrl+R: Reset
    if (e.ctrlKey && e.key === 'r') {
        e.preventDefault();
        resetAll();
    }
});

//========================================
// INPUT VALIDATION
//========================================
document.addEventListener('input', (e) => {
    if (e.target.type === 'number' && e.target.id.startsWith('pcInt')) {
        let value = parseInt(e.target.value);

        if (isNaN(value)) return;

        // Clamp to INT16 range
        if (value < -32768) {
            e.target.value = '-32768';
        } else if (value > 32767) {
            e.target.value = '32767';
        }
    }
});

//========================================
// PAGE VISIBILITY HANDLING
//========================================
document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        // Page hidden: slow down updates
        stopAutoUpdate();
    } else {
        // Page visible: resume updates
        startAutoUpdate();
    }
});

// Handle page unload
window.addEventListener('beforeunload', () => {
    stopAutoUpdate();
});

console.log('EtherNet/IP Interface ready');
console.log('Shortcuts: Ctrl+Enter (Send), Ctrl+R (Reset)');
