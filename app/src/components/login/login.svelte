<script lang="ts">
    import { PUBLIC_API_URL } from '$env/static/public';

    let email = $state('');
    let password = $state('');
    let showPassword = $state(false);

    let emailError = $state('');
    let passwordError = $state('');

    async function login(event: SubmitEvent) {
        event.preventDefault();
        
        emailError = '';
        passwordError = '';

        let hasValidationError = false;

        if (!email.trim()) {
            emailError = 'Gib eine E-Mail-Adresse ein';
            hasValidationError = true;
        } else if (!email.includes('@')) {
            emailError = 'Die E-Mail-Adresse ist ungültig';
            hasValidationError = true;
        }

        if (!password.trim()) {
            passwordError = 'Gib ein Passwort ein';
            hasValidationError = true;
        }

        if (hasValidationError) return;

        try {
            const response = await fetch(`${PUBLIC_API_URL}/login`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email, password })
            });

            if (!response.ok) {
                const errorData = await response.json();
                
                if (response.status === 401) {
                    emailError = 'Falsches Passwort oder falsche Mail-Adresse';
                    passwordError = 'Falsches Passwort oder falsche Mail-Adresse';
                } else {
                    emailError = errorData.error || 'Ein Fehler ist aufgetreten';
                }
                return;
            }

            const data = await response.json();
            console.log('Success:', data);
            
        } catch (error: any) {
            emailError = 'Verbindung zum Server fehlgeschlagen';
        }
    }
</script>

<div class="login-container">
    <div class="bg-glow"></div>

    <div class="login-card">
        <div class="logo-container">
            <svg class="logo-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 2C6.477 2 2 6.477 2 12s4.477 10 10 10 10-4.477 10-10S17.523 2 12 2Zm1 15h-2v-2h2v2Zm0-4h-2V7h2v6Z" fill="url(#logo-gradient)"/>
                <defs>
                    <linearGradient id="logo-gradient" x1="2" y1="2" x2="22" y2="22" gradientUnits="userSpaceOnUse">
                        <stop offset="0%" stop-color="#ea4335" />
                        <stop offset="30%" stop-color="#fbbc05" />
                        <stop offset="65%" stop-color="#34a853" />
                        <stop offset="100%" stop-color="#4285f4" />
                    </linearGradient>
                </defs>
            </svg>
        </div>

        <h2>Login</h2>

        <form onsubmit={login} novalidate>
            
            <div class="input-group">
                <label for="username">Email</label>
                <input 
                    type="email" 
                    id="username" 
                    bind:value={email} 
                    class={emailError ? 'has-error' : ''}
                />
                {#if emailError}
                    <span class="error-text">{emailError}</span>
                {/if}
            </div>

            <div class="input-group">
                <label for="password">Password</label>
                <div class="password-wrapper">
                    <input 
                        type={showPassword ? "text" : "password"} 
                        id="password" 
                        bind:value={password} 
                        class={passwordError ? 'has-error' : ''}
                    />
                    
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
                </div>
                {#if passwordError}
                    <span class="error-text">{passwordError}</span>
                {/if}
            </div>

            <div class="actions">
                <a href="/register" class="create-account">Konto erstellen</a>
                <button type="submit" class="btn-login">
                    Login
                </button>
            </div>
        </form>
    </div>
</div>

<style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500&display=swap');

    :global(body) {
        margin: 0;
        font-family: 'Roboto', sans-serif;
        background-color: #000000;
        overflow: hidden;
    }

    .login-container {
        position: relative;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        width: 100vw;
        z-index: 1;
    }

    .bg-glow {
        position: absolute;
        width: 600px;
        height: 600px;
        background: 
            radial-gradient(circle at 50% 20%, rgba(234, 67, 53, 0.25) 0%, transparent 50%),
            radial-gradient(circle at 80% 50%, rgba(251, 188, 5, 0.2) 0%, transparent 50%),
            radial-gradient(circle at 50% 80%, rgba(52, 168, 83, 0.25) 0%, transparent 50%),
            radial-gradient(circle at 20% 50%, rgba(66, 133, 244, 0.25) 0%, transparent 50%);
        filter: blur(60px);
        pointer-events: none;
        z-index: -1;
    }

    .login-card {
        background: #111214;
        padding: 40px;
        border-radius: 24px;
        width: 100%;
        max-width: 420px;
        box-sizing: border-box;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 24px 64px rgba(0, 0, 0, 0.8);
    }

    .logo-container {
        display: flex;
        justify-content: center;
        margin-bottom: 16px;
    }

    .logo-icon {
        width: 56px;
        height: 56px;
    }

    h2 {
        font-size: 32px;
        font-weight: 400;
        color: #e2e8f0;
        margin: 0 0 32px 0;
        letter-spacing: -0.5px;
    }

    form {
        display: flex;
        flex-direction: column;
        gap: 24px;
    }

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

    .input-group input {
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

    .input-group input:focus {
        background: #242d3a;
        border-color: #a8c7fa;
    }

    .password-wrapper {
        position: relative;
        width: 100%;
    }

    .password-wrapper input {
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

    .input-group input.has-error {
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

    .actions {
        display: flex;
        flex-direction: column;
        gap: 20px;
        align-items: center;
        margin-top: 12px;
    }

    .create-account {
        color: #a8c7fa;
        text-decoration: none;
        font-size: 14px;
        font-weight: 500;
        transition: text-decoration 0.2s;
    }

    .create-account:hover {
        text-decoration: underline;
    }

    .btn-login {
        width: 100%;
        background-color: #a8c7fa;
        color: #041e49;
        border: none;
        padding: 14px;
        border-radius: 100px;
        font-size: 16px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.2s, transform 0.1s;
    }

    .btn-login:hover {
        background-color: #c2dbff;
    }

    .btn-login:active {
        transform: scale(0.98);
    }
</style>