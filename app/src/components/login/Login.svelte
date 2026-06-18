<script lang="ts">
    import { goto } from '$app/navigation';
    import { PUBLIC_API_URL } from '$env/static/public';
    import { userStore } from '../../lib/userStore';
    import InputField from '../InputField.svelte';

    let email = $state('');
    let password = $state('');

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
                headers: { 'Content-Type': 'application/json' },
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

            if (data.token) {
                localStorage.setItem('userToken', data.token);
                localStorage.setItem('userEmail', email);
                userStore.set({ email });
                goto('/dashboard')
            } else {
                emailError = 'Token wurde vom Server nicht übergeben.';
            }
            
        } catch (error) {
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
            
            <InputField 
                label="Email" 
                id="email" 
                type="email" 
                bind:value={email} 
                error={emailError} 
            />

            <InputField 
                label="Password" 
                id="password" 
                type="password" 
                bind:value={password} 
                error={passwordError} 
            />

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