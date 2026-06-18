<script lang="ts">
    let length = $state(16);
    let includeUppercase = $state(true);
    let includeLowercase = $state(true);
    let includeNumbers = $state(true);
    let includeSymbols = $state(true);
    let generatedPassword = $state("");
    let copied = $state(false);

    const charSets = {
        uppercase: "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        lowercase: "abcdefghijklmnopqrstuvwxyz",
        numbers: "0123456789",
        symbols: "!@#$%^&*()_+-=[]{}|;:,.<>?"
    };

    function generatePassword() {
        let available = "";
        const guaranteed: string[] = [];

        if (includeUppercase) { available += charSets.uppercase; guaranteed.push(getRandomChar(charSets.uppercase)); }
        if (includeLowercase) { available += charSets.lowercase; guaranteed.push(getRandomChar(charSets.lowercase)); }
        if (includeNumbers)   { available += charSets.numbers;   guaranteed.push(getRandomChar(charSets.numbers)); }
        if (includeSymbols)   { available += charSets.symbols;   guaranteed.push(getRandomChar(charSets.symbols)); }

        if (!available) { generatedPassword = ""; return; }

        const remaining = length - guaranteed.length;
        const result = [...guaranteed];
        if (remaining > 0) {
            const bytes = new Uint32Array(remaining);
            window.crypto.getRandomValues(bytes);
            for (let i = 0; i < remaining; i++) result.push(available[bytes[i] % available.length]);
        }

        generatedPassword = shuffleArray(result).join("").slice(0, length);
        copied = false;
    }

    function getRandomChar(str: string): string {
        const b = new Uint32Array(1);
        window.crypto.getRandomValues(b);
        return str[b[0] % str.length];
    }

    function shuffleArray(arr: string[]): string[] {
        const b = new Uint32Array(arr.length);
        window.crypto.getRandomValues(b);
        for (let i = arr.length - 1; i > 0; i--) {
            const j = b[i] % (i + 1);
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
        return arr;
    }

    async function copyToClipboard() {
        if (!generatedPassword) return;
        try {
            await navigator.clipboard.writeText(generatedPassword);
            copied = true;
            setTimeout(() => (copied = false), 2000);
        } catch (err) {
            console.warn("Clipboard API failed, using fallback:", err);
            try {
                const ta = document.createElement("textarea");
                ta.value = generatedPassword;
                ta.style.cssText = "position:fixed;top:0;left:0;opacity:0";
                document.body.appendChild(ta);
                ta.focus(); ta.select();
                if (!document.execCommand("copy")) throw new Error("execCommand failed");
                document.body.removeChild(ta);
                copied = true;
                setTimeout(() => (copied = false), 2000);
            } catch (e) {
                console.error("All clipboard methods failed:", e);
            }
        }
    }

    const strength = $derived(() => {
        if (length < 1) return { label: "Too short", color: "var(--color-error)", pct: 5 };
        let s = 0;
        if (includeLowercase) s++;
        if (includeUppercase) s++;
        if (includeNumbers) s++;
        if (includeSymbols) s++;
        const score = length * s;
        if (score < 24) return { label: "Weak",        color: "var(--color-error)",   pct: 25 };
        if (score < 45) return { label: "Medium",      color: "#f59e0b",              pct: 50 };
        if (score < 65) return { label: "Strong",      color: "var(--color-success)", pct: 75 };
        return              { label: "Very Strong",  color: "var(--color-success)", pct: 100 };
    });

    $effect(() => { generatePassword(); });
</script>

<div class="page">
    <div class="card">
        <div class="card-header">
            <div class="header-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/>
                </svg>
            </div>
            <div>
                <h2 class="card-title">Password Generator</h2>
                <p class="card-subtitle">Create a secure random password</p>
            </div>
        </div>

        <div class="output-row">
            <input type="text" readonly value={generatedPassword} placeholder="Click Generate" class="pw-output" />
            <button onclick={copyToClipboard} class="btn-copy" disabled={!generatedPassword}>
                {#if copied}
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M20 6 9 17l-5-5"/>
                    </svg>
                    Copied!
                {:else}
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <rect width="14" height="14" x="8" y="8" rx="2" ry="2"/>
                        <path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>
                    </svg>
                    Copy
                {/if}
            </button>
        </div>

        <div class="strength-section">
            <div class="strength-track">
                <div class="strength-fill" style="width: {strength().pct}%; background-color: {strength().color}"></div>
            </div>
            <span class="strength-label" style="color: {strength().color}">{strength().label}</span>
        </div>

        <div class="settings">
            <div class="setting-row">
                <label for="length-range" class="setting-label">Password length <strong>{length}</strong></label>
                <input id="length-range" type="range" min="6" max="64" bind:value={length} oninput={generatePassword} class="range" />
            </div>

            <div class="divider"></div>

            <div class="checkboxes">
                <label class="checkbox-item">
                    <input type="checkbox" bind:checked={includeUppercase} onchange={generatePassword} />
                    <span>Uppercase (A-Z)</span>
                </label>
                <label class="checkbox-item">
                    <input type="checkbox" bind:checked={includeLowercase} onchange={generatePassword} />
                    <span>Lowercase (a-z)</span>
                </label>
                <label class="checkbox-item">
                    <input type="checkbox" bind:checked={includeNumbers} onchange={generatePassword} />
                    <span>Numbers (0-9)</span>
                </label>
                <label class="checkbox-item">
                    <input type="checkbox" bind:checked={includeSymbols} onchange={generatePassword} />
                    <span>Symbols (!@#$)</span>
                </label>
            </div>
        </div>

        <button
            onclick={generatePassword}
            class="btn-generate"
            disabled={!includeUppercase && !includeLowercase && !includeNumbers && !includeSymbols}
        >
            Generate Password
        </button>
    </div>
</div>

<style>
    .page { max-width: 520px; margin: 0 auto; }

    .card {
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-xl);
        padding: 32px;
        box-shadow: var(--shadow-sm);
    }

    .card-header {
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 28px;
        padding-bottom: 24px;
        border-bottom: 1px solid var(--color-border);
    }

    .header-icon {
        width: 44px;
        height: 44px;
        border-radius: var(--radius-md);
        background-color: var(--color-primary-muted);
        color: var(--color-primary);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .card-title { font-size: 17px; font-weight: 500; color: var(--color-text); margin: 0; }
    .card-subtitle { font-size: 13px; color: var(--color-text-secondary); margin: 2px 0 0; }

    .output-row {
        display: flex;
        gap: 8px;
        background-color: var(--color-surface-variant);
        border: 1.5px solid var(--color-border);
        border-radius: var(--radius-md);
        padding: 4px 4px 4px 14px;
        margin-bottom: 12px;
        align-items: center;
    }

    .pw-output {
        flex: 1;
        background: transparent;
        border: none;
        font-family: "Courier New", Courier, monospace;
        font-size: 17px;
        font-weight: 600;
        color: var(--color-primary);
        outline: none;
        min-width: 0;
        padding: 8px 0;
    }

    .pw-output::placeholder { color: var(--color-text-disabled); font-weight: 400; font-size: 14px; }

    .btn-copy {
        display: flex;
        align-items: center;
        gap: 6px;
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        color: var(--color-text-secondary);
        padding: 8px 14px;
        border-radius: var(--radius-sm);
        font-size: 13px;
        font-weight: 500;
        cursor: pointer;
        white-space: nowrap;
        flex-shrink: 0;
        transition: background-color 0.15s, color 0.15s;
    }
    .btn-copy:hover:not(:disabled) { background-color: var(--color-surface-variant); color: var(--color-text); }
    .btn-copy:disabled { opacity: 0.4; cursor: not-allowed; }

    .strength-section {
        position: relative;
        margin-top: 28px;
        margin-bottom: 8px;
    }

    .strength-track {
        height: 4px;
        background-color: var(--color-border);
        border-radius: 2px;
        overflow: hidden;
    }

    .strength-fill {
        height: 100%;
        border-radius: 2px;
        transition: width 0.35s ease, background-color 0.35s ease;
    }

    .strength-label {
        position: absolute;
        right: 0;
        top: -22px;
        font-size: 12px;
        font-weight: 600;
    }

    .settings { margin-bottom: 24px; }

    .setting-row {
        display: flex;
        flex-direction: column;
        gap: 10px;
        margin-bottom: 16px;
    }

    .setting-label {
        font-size: 13px;
        color: var(--color-text-secondary);
    }

    .setting-label strong { color: var(--color-text); }

    .range {
        width: 100%;
        accent-color: var(--color-primary);
        cursor: pointer;
    }

    .divider {
        height: 1px;
        background-color: var(--color-border);
        margin: 16px 0;
    }

    .checkboxes {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 10px;
    }

    .checkbox-item {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 13px;
        color: var(--color-text-secondary);
        cursor: pointer;
        user-select: none;
    }

    .checkbox-item input[type="checkbox"] {
        accent-color: var(--color-primary);
        width: 15px;
        height: 15px;
        cursor: pointer;
    }

    .btn-generate {
        width: 100%;
        background-color: var(--color-primary);
        color: var(--color-on-primary);
        border: none;
        border-radius: var(--radius-full);
        padding: 12px;
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        letter-spacing: 0.2px;
        transition: background-color 0.15s, transform 0.1s;
    }

    .btn-generate:hover:not(:disabled) { background-color: var(--color-primary-hover); }
    .btn-generate:disabled { opacity: 0.5; cursor: not-allowed; }
</style>
