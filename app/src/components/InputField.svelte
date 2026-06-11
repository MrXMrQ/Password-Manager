<script lang="ts">
    // Definition der Props für Svelte 5
    interface Props {
        label: string;
        id: string;
        type?: 'text' | 'email' | 'password';
        value: string; // Wird bindbar gemacht
        error?: string;
    }

    // Nutzen von Destructuring und Runen
    let { 
        label, 
        id, 
        type = 'text', 
        value = $bindable(), 
        error = '' 
    }: Props = $props();

    // Interner State für die Passwort-Sichtbarkeit
    let showPassword = $state(false);

    // Dynamischer Input-Typ basierend auf dem Toggle-Zustand
    let inputType = $derived(type === 'password' ? (showPassword ? 'text' : 'password') : type);
</script>

<div class="input-group">
    <label for={id}>{label}</label>
    <div class="input-wrapper">
        <input 
            type={inputType} 
            {id} 
            bind:value={value} 
            class={error ? 'has-error' : ''}
        />
        
        {#if type === 'password'}
            <button 
                type="button" 
                class="toggle-password" 
                onclick={() => showPassword = !showPassword}
                aria-label={showPassword ? "Passwort verbergen" : "Passwort anzeigen"}
            >
                {#if showPassword}
                    <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M3.98 8.223A10.477 10.477 0 0 0 1.934 12C3.226 16.338 7.244 19.5 12 19.5c.993 0 1.953-.138 2.863-.395M6.228 6.228A10.451 10.451 0 0 1 12 4.5c4.756 0 8.773 3.162 10.065 7.498a10.522 10.522 0 0 1-4.293 5.774M6.228 6.228 3 3m3.228 3.228 3.65 3.65m7.894 7.894L21 21m-3.228-3.228-3.65-3.65m0 0a3 3 0 1 0-4.243-4.243m4.242 4.242L9.88 9.88" />
                    </svg>
                {:else}
                    <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M2.036 12.322a1.012 1.012 0 0 1 0-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178Z" />
                        <path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z" />
                    </svg>
                {/if}
            </button>
        {/if}
    </div>
    {#if error}
        <span class="error-text">{error}</span>
    {/if}
</div>

<style>
    .input-group {
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        gap: 8px;
        width: 100%;
    }

    .input-group label {
        color: #94a3b8;
        font-size: 14px;
        font-weight: 500;
        padding-left: 2px;
    }

    .input-wrapper {
        position: relative;
        width: 100%;
    }

    .input-wrapper input {
        width: 100%;
        padding: 14px 16px;
        background: #1e2530;
        border: 1px solid transparent;
        border-radius: 8px;
        font-size: 16px;
        color: #ffffff;
        outline: none;
        box-sizing: border-box;
        transition: background-color 0.2s, border-color 0.2s;
    }

    .input-wrapper input:focus {
        background: #242d3a;
        border-color: #a8c7fa;
    }

    .input-wrapper input[type="password"] {
        padding-right: 48px;
    }
    /* Falls der Typ zu Text toggelt, behalten wir das Padding bei */
    .input-wrapper:has(.toggle-password) input {
        padding-right: 48px;
    }

    .toggle-password {
        position: absolute;
        right: 12px;
        top: 50%;
        transform: translateY(-50%);
        background: none;
        border: none;
        padding: 6px;
        cursor: pointer;
        color: #94a3b8;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        transition: color 0.2s;
    }

    .toggle-password:hover {
        color: #ffffff;
    }

    .toggle-password svg {
        width: 20px;
        height: 20px;
    }

    .input-wrapper input.has-error {
        border-color: #f87171 !important;
        background: rgba(248, 113, 113, 0.05);
    }

    .error-text {
        color: #f87171;
        font-size: 13px;
        text-align: left;
        display: block;
        margin-top: 4px;
    }
</style>