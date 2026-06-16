<script lang="ts">
    let length = $state(16);
    let includeUppercase = $state(true);
    let includeLowercase = $state(true);
    let includeNumbers = $state(true);
    let includeSymbols = $state(true);
    
    let generatedPassword = $state('');
    let copied = $state(false);

    const charSets = {
        uppercase: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
        lowercase: 'abcdefghijklmnopqrstuvwxyz',
        numbers: '0123456789',
        symbols: '!@#$%^&*()_+-=[]{}|;:,.<>?'
    };

    function generatePassword() {
        let availableChars = '';
        let guaranteedChars: string[] = [];

        if (includeUppercase) {
            availableChars += charSets.uppercase;
            guaranteedChars.push(getRandomChar(charSets.uppercase));
        }
        if (includeLowercase) {
            availableChars += charSets.lowercase;
            guaranteedChars.push(getRandomChar(charSets.lowercase));
        }
        if (includeNumbers) {
            availableChars += charSets.numbers;
            guaranteedChars.push(getRandomChar(charSets.numbers));
        }
        if (includeSymbols) {
            availableChars += charSets.symbols;
            guaranteedChars.push(getRandomChar(charSets.symbols));
        }

        if (availableChars.length === 0) {
            generatedPassword = '';
            return;
        }

        let result = [...guaranteedChars];
        const remainingLength = length - guaranteedChars.length;

        if (remainingLength > 0) {
            const randomBytes = new Uint32Array(remainingLength);
            window.crypto.getRandomValues(randomBytes);

            for (let i = 0; i < remainingLength; i++) {
                const randomIndex = randomBytes[i] % availableChars.length;
                result.push(availableChars[randomIndex]);
            }
        }

        generatedPassword = shuffleArray(result).join('').slice(0, length);
        copied = false;
    }

    function getRandomChar(str: string): string {
        const randomBytes = new Uint32Array(1);
        window.crypto.getRandomValues(randomBytes);
        return str[randomBytes[0] % str.length];
    }

    function shuffleArray(array: string[]): string[] {
        const randomBytes = new Uint32Array(array.length);
        window.crypto.getRandomValues(randomBytes);
        
        for (let i = array.length - 1; i > 0; i--) {
            const j = randomBytes[i] % (i + 1);
            [array[i], array[j]] = [array[j], array[i]];
        }
        return array;
    }

    async function copyToClipboard() {
        if (!generatedPassword) return;
        
        if (navigator.clipboard && navigator.clipboard.writeText) {
            try {
                await navigator.clipboard.writeText(generatedPassword);
                triggerCopySuccess();
                return;
            } catch (err) {
                console.warn('Moderne Clipboard-API fehlgeschlagen, versuche Fallback...', err);
            }
        }

        try {
            const textarea = document.createElement('textarea');
            textarea.value = generatedPassword;
            
            textarea.style.position = 'fixed';
            textarea.style.top = '0';
            textarea.style.left = '0';
            textarea.style.opacity = '0';
            
            document.body.appendChild(textarea);
            textarea.focus();
            textarea.select();
            
            const successful = document.execCommand('copy');
            document.body.removeChild(textarea);
            
            if (successful) {
                triggerCopySuccess();
            } else {
                throw new Error('Fallback-Kopieren schlug fehl');
            }
        } catch (err) {
            console.error('Kopieren im Browser komplett blockiert:', err);
        }
    }

    function triggerCopySuccess() {
        copied = true;
        setTimeout(() => (copied = false), 2000);
    }

    const passwordStrength = $derived(() => {
        if (length < 1) return { label: 'Zu kurz', color: '#ef4444', width: '5%' };
        
        let score = 0;
        if (includeLowercase) score++;
        if (includeUppercase) score++;
        if (includeNumbers) score++;
        if (includeSymbols) score++;

        const totalScore = length * score;

        if (totalScore < 24) return { label: 'Schwach', color: '#ef4444', width: '25%' };
        if (totalScore < 45) return { label: 'Medium', color: '#f59e0b', width: '50%' };
        if (totalScore < 65) return { label: 'Sicher', score: 3, color: '#10b981', width: '75%' };
        return { label: 'Sehr Sicher', color: '#22c55e', width: '100%' };
    });

    $effect(() => {
        generatePassword();
    });
</script>

<div class="generator-card">
    <h3>Passwort Generator</h3>

    <div class="output-container">
        <input 
            type="text" 
            readonly 
            value={generatedPassword} 
            placeholder="Klicke auf Generieren"
        />
        <button onclick={copyToClipboard} class="btn-copy" disabled={!generatedPassword}>
            {copied ? 'Kopiert! ✓' : 'Kopieren'}
        </button>
    </div>

    <div class="strength-meter">
        <div class="strength-bar" style="width: {passwordStrength().width}; background-color: {passwordStrength().color}"></div>
        <span class="strength-label" style="color: {passwordStrength().color}">{passwordStrength().label}</span>
    </div>

    <div class="settings">
        <div class="setting-row">
            <label for="length-input">Passwortlänge: <strong>{length}</strong></label>
            <div class="range-wrapper">
                <input 
                    id="length-input" 
                    type="range" 
                    min="6" 
                    max="50" 
                    bind:value={length} 
                    oninput={generatePassword}
                />
            </div>
        </div>

        <hr />

        <div class="checkbox-grid">
            <label class="checkbox-label">
                <input type="checkbox" bind:checked={includeUppercase} onchange={generatePassword} />
                Großbuchstaben (A-Z)
            </label>
            
            <label class="checkbox-label">
                <input type="checkbox" bind:checked={includeLowercase} onchange={generatePassword} />
                Kleinbuchstaben (a-z)
            </label>
            
            <label class="checkbox-label">
                <input type="checkbox" bind:checked={includeNumbers} onchange={generatePassword} />
                Zahlen (0-9)
            </label>
            
            <label class="checkbox-label">
                <input type="checkbox" bind:checked={includeSymbols} onchange={generatePassword} />
                Symbole (!@#$)
            </label>
        </div>
    </div>

    <button onclick={generatePassword} class="btn-generate" disabled={!includeUppercase && !includeLowercase && !includeNumbers && !includeSymbols}>
        Neues Passwort generieren
    </button>
</div>

<style>
    .generator-card {
        background-color: #1e293b;
        border: 1px solid #334155;
        padding: 28px;
        border-radius: 16px;
        max-width: 480px;
        margin: 20px auto;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
        font-family: system-ui, -apple-system, sans-serif;
        color: #f8fafc;
    }

    h3 {
        margin: 0 0 20px 0;
        font-size: 20px;
        color: #f1f5f9;
    }

    .output-container {
        display: flex;
        gap: 8px;
        background-color: #0f172a;
        padding: 6px;
        border-radius: 10px;
        border: 1px solid #475569;
        margin-bottom: 8px;
    }

    .output-container input {
        flex: 1;
        background: transparent;
        border: none;
        color: #38bdf8;
        font-family: 'Courier New', Courier, monospace;
        font-size: 18px;
        font-weight: bold;
        padding: 10px;
        outline: none;
        width: 100%;
    }

    .btn-copy {
        background-color: #334155;
        color: #cbd5e1;
        border: none;
        padding: 0 16px;
        border-radius: 6px;
        cursor: pointer;
        font-weight: 500;
        font-size: 14px;
        transition: background-color 0.2s;
        white-space: nowrap;
    }

    .btn-copy:hover:not(:disabled) { background-color: #475569; }
    .btn-copy:disabled { opacity: 0.5; cursor: not-allowed; }

    .strength-meter {
        height: 6px;
        background-color: #334155;
        border-radius: 3px;
        position: relative;
        margin-bottom: 24px;
    }

    .strength-bar {
        height: 100%;
        border-radius: 3px;
        transition: width 0.3s ease, background-color 0.3s ease;
    }

    .strength-label {
        position: absolute;
        right: 0;
        top: -22px;
        font-size: 12px;
        font-weight: 600;
    }

    .setting-row {
        display: flex;
        flex-direction: column;
        gap: 8px;
        margin-bottom: 16px;
    }

    .setting-row label {
        font-size: 14px;
        color: #cbd5e1;
    }

    .range-wrapper {
        display: flex;
        align-items: center;
    }

    .range-wrapper input[type="range"] {
        width: 100%;
        accent-color: #38bdf8;
        cursor: pointer;
    }

    hr {
        border: 0;
        height: 1px;
        background: #334155;
        margin: 16px 0;
    }

    .checkbox-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
        margin-bottom: 24px;
    }

    .checkbox-label {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 14px;
        color: #cbd5e1;
        cursor: pointer;
        user-select: none;
    }

    .checkbox-label input[type="checkbox"] {
        accent-color: #38bdf8;
        width: 16px;
        height: 16px;
        cursor: pointer;
    }

    .btn-generate {
        width: 100%;
        background-color: #38bdf8;
        color: #0f172a;
        border: none;
        padding: 14px;
        border-radius: 8px;
        font-weight: 600;
        font-size: 15px;
        cursor: pointer;
        transition: background-color 0.2s;
    }

    .btn-generate:hover:not(:disabled) { background-color: #7dd3fc; }
    .btn-generate:disabled { background-color: #334155; color: #64748b; cursor: not-allowed; }
</style>