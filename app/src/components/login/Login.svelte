<script lang="ts">
    import { goto } from "$app/navigation";
    import { PUBLIC_API_URL } from "$env/static/public";
    import { userStore } from "../../lib/userStore";
    import InputField from "../InputField.svelte";

    let email = $state("");
    let password = $state("");
    let emailError = $state("");
    let passwordError = $state("");
    let isSubmitting = $state(false);

    async function login(event: SubmitEvent) {
        event.preventDefault();
        emailError = "";
        passwordError = "";
        isSubmitting = true;

        let hasError = false;
        if (!email.trim()) { emailError = "Please enter an email address"; hasError = true; }
        else if (!email.includes("@")) { emailError = "Invalid email address"; hasError = true; }
        if (!password.trim()) { passwordError = "Please enter a password"; hasError = true; }
        if (hasError) { isSubmitting = false; return; }

        try {
            const response = await fetch(`${PUBLIC_API_URL}/login`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ email, password })
            });

            if (!response.ok) {
                const err = await response.json();
                if (response.status === 401) {
                    emailError = "Invalid email or password";
                    passwordError = "Invalid email or password";
                } else {
                    emailError = err.error || "An error occurred";
                }
                return;
            }

            const data = await response.json();
            if (data.token) {
                localStorage.setItem("userToken", data.token);
                localStorage.setItem("userEmail", email);
                userStore.set({ email });
                goto("/dashboard");
            } else {
                emailError = "No token received from server.";
            }
        } catch {
            emailError = "Connection to server failed";
        } finally {
            isSubmitting = false;
        }
    }
</script>

<div class="page">
    <div class="glow glow-1"></div>
    <div class="glow glow-2"></div>

    <div class="card">
        <div class="brand">
            <div class="brand-icon">
                <svg viewBox="0 0 24 24" fill="none">
                    <path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4z" fill="currentColor"/>
                    <path d="M10 14l-2.5-2.5 1.41-1.41L10 11.17l4.59-4.58L16 8l-6 6z" fill="white"/>
                </svg>
            </div>
            <span class="brand-name">PassVault</span>
        </div>

        <h2 class="heading">Welcome back</h2>
        <p class="subheading">Sign in to your account</p>

        <form onsubmit={login} novalidate>
            <InputField label="Email" id="login-email" type="email" bind:value={email} error={emailError} />
            <InputField label="Password" id="login-password" type="password" bind:value={password} error={passwordError} />
            <button type="submit" class="btn-primary" disabled={isSubmitting}>
                {isSubmitting ? "Signing in..." : "Sign in"}
            </button>
        </form>

        <p class="footer-link">
            Don't have an account?
            <a href="/register">Create account</a>
        </p>
    </div>
</div>

<style>

    .page {
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 100vh;
        background-color: var(--color-bg);
        overflow: hidden;
    }

    .glow {
        position: absolute;
        border-radius: 50%;
        filter: blur(90px);
        pointer-events: none;
        transition: none;
    }

    .glow-1 {
        width: 560px;
        height: 560px;
        background: radial-gradient(circle, var(--color-primary) 0%, transparent 70%);
        top: -150px;
        right: -80px;
        opacity: 0.12;
    }

    .glow-2 {
        width: 440px;
        height: 440px;
        background: radial-gradient(circle, #818cf8 0%, transparent 70%);
        bottom: -100px;
        left: -80px;
        opacity: 0.10;
    }

    .card {
        position: relative;
        z-index: 1;
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-2xl);
        box-shadow: var(--shadow-xl);
        padding: 48px 40px;
        width: 100%;
        max-width: 420px;
        text-align: center;
    }

    .brand {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 10px;
        margin-bottom: 28px;
    }

    .brand-icon {
        width: 54px;
        height: 54px;
        border-radius: var(--radius-lg);
        background-color: var(--color-primary);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
    }

    .brand-icon svg { width: 32px; height: 32px; }

    .brand-name {
        font-size: 19px;
        font-weight: 600;
        color: var(--color-text);
        letter-spacing: -0.3px;
    }

    .heading {
        font-size: 26px;
        font-weight: 400;
        color: var(--color-text);
        margin-bottom: 6px;
        letter-spacing: -0.5px;
    }

    .subheading {
        font-size: 14px;
        color: var(--color-text-secondary);
        margin-bottom: 32px;
    }

    form {
        display: flex;
        flex-direction: column;
        gap: 18px;
        text-align: left;
    }

    .btn-primary {
        width: 100%;
        background-color: var(--color-primary);
        color: var(--color-on-primary);
        border: none;
        border-radius: var(--radius-full);
        padding: 13px;
        font-size: 15px;
        font-weight: 500;
        cursor: pointer;
        margin-top: 6px;
        letter-spacing: 0.2px;
        transition: background-color 0.15s, transform 0.1s;
    }

    .btn-primary:hover:not(:disabled) { background-color: var(--color-primary-hover); }
    .btn-primary:active:not(:disabled) { transform: scale(0.98); }
    .btn-primary:disabled { opacity: 0.6; cursor: not-allowed; }

    .footer-link {
        margin-top: 24px;
        font-size: 14px;
        color: var(--color-text-secondary);
    }

    .footer-link a {
        color: var(--color-primary);
        font-weight: 500;
        margin-left: 4px;
    }

    .footer-link a:hover { text-decoration: underline; }

</style>
