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
    <div class="login-card">
        <h2>Anmelden</h2>
        <p class="subtitle">Mit deinem Password-Manager-Konto</p>

        <form onsubmit={login} novalidate>
            
            <div class="input-group">
                <input 
                    type="email" 
                    id="username" 
                    bind:value={email} 
                    placeholder=" " 
                    class={emailError ? 'has-error' : ''}
                />
                <label for="username">E-Mail</label>
                {#if emailError}
                    <span class="error-text">{emailError}</span>
                {/if}
            </div>

            <div class="input-group password-group">
                <input 
                    type={showPassword ? "text" : "password"} 
                    id="password" 
                    bind:value={password} 
                    placeholder=" " 
                    class={passwordError ? 'has-error' : ''}
                />
                <label for="password">Passwort eingeben</label>
                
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
                {#if passwordError}
                    <span class="error-text">{passwordError}</span>
                {/if}
            </div>

            <div class="actions">
                <a href="/register" class="create-account">Konto erstellen</a>
                <button type="submit" class="btn-next">
                    Weiter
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
        background-color: #f0f4f9;
    }

    .login-container {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
    }

    .login-card {
        background: #ffffff;
        padding: 40px;
        border-radius: 28px;
        width: 100%;
        max-width: 450px;
        box-sizing: border-box;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }

    h2 {
        font-size: 24px;
        font-weight: 400;
        color: #1f1f1f;
        margin: 0 0 8px 0;
    }

    .subtitle {
        font-size: 16px;
        color: #444746;
        margin: 0 0 32px 0;
    }

    form {
        display: flex;
        flex-direction: column;
        gap: 20px;
    }

    .input-group {
        position: relative;
        width: 100%;
    }

    .input-group input {
        width: 100%;
        padding: 16px;
        border: 1px solid #747775;
        border-radius: 4px;
        font-size: 16px;
        outline: none;
        background: transparent;
        box-sizing: border-box;
        transition: border-color 0.2s;
    }

    .password-group input {
        padding-right: 48px;
    }

    .input-group label {
        position: absolute;
        left: 16px;
        top: 50%;
        transform: translateY(-50%);
        background: #ffffff;
        padding: 0 4px;
        color: #444746;
        transition: 0.2s ease all;
        pointer-events: none;
        font-size: 16px;
    }

    .input-group input:focus,
    .input-group input:not(:placeholder-shown) {
        border: 2px solid #0b57d0;
    }
    
    .input-group input:focus {
        padding: 15px;
    }
    
    .password-group input:focus {
        padding-right: 47px;
    }

    .input-group input:focus + label,
    .input-group input:not(:placeholder-shown) + label {
        top: 0;
        font-size: 12px;
        color: #0b57d0;
    }

    .input-group input.has-error {
        border: 1px solid #b3261e !important;
    }
    .input-group input.has-error:focus {
        border: 2px solid #b3261e !important;
        padding: 15px;
    }
    .password-group input.has-error:focus {
        padding-right: 47px;
    }

    .input-group input.has-error:focus + label,
    .input-group input.has-error:not(:placeholder-shown) + label {
        color: #b3261e;
    }

    .error-text {
        color: #b3261e;
        font-size: 12px;
        text-align: left;
        display: block;
        margin-top: 6px;
        padding-left: 4px;
    }

    .toggle-password {
        position: absolute;
        right: 12px;
        top: 28px;
        transform: translateY(-50%);
        background: none;
        border: none;
        padding: 4px;
        cursor: pointer;
        color: #444746;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        transition: background-color 0.2s, color 0.2s;
    }

    .toggle-password:hover {
        background-color: rgba(0, 0, 0, 0.04);
        color: #1f1f1f;
    }

    .toggle-password svg {
        width: 22px;
        height: 22px;
    }

    .actions {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 20px;
    }

    .create-account {
        color: #0b57d0;
        text-decoration: none;
        font-size: 14px;
        font-weight: 500;
    }

    .create-account:hover {
        text-decoration: underline;
    }

    .btn-next {
        background-color: #0b57d0;
        color: white;
        border: none;
        padding: 10px 24px;
        border-radius: 4px; 
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.2s;
    }

    .btn-next:hover {
        background-color: #0842a0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.15);
    }
</style>