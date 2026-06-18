<script lang="ts">
    import Timer from "./Timer.svelte";
    import Searchbar from "./Searchbar.svelte";
    import AccountMenu from "./AccountMenu.svelte";
    import CsvUploadButton from "./CsvUploadButton.svelte";
    import { theme } from "$lib/themeStore";
    import { PUBLIC_API_URL } from "$env/static/public";

    async function printPasswords() {
        const token = localStorage.getItem("userToken");
        if (!token) return;

        try {
            const res = await fetch(`${PUBLIC_API_URL}/get-password-list`, {
                headers: { "Authorization": `Bearer ${token}` }
            });
            if (!res.ok) return;
            const { passwords } = await res.json();

            const date = new Date().toLocaleDateString(undefined, { dateStyle: "long" });

            const rows = passwords.map((p: { website: string; username: string; password: string }, i: number) => `
            <tr>
                <td class="num">${i + 1}</td>
                <td>${p.website || "—"}</td>
                <td>${p.username}</td>
                <td class="mono">${p.password}</td>
            </tr>`).join("");

            const html = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>PassVault Export</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      font-size: 11px;
      color: #000;
      background: #fff;
      padding: 28px 32px;
      print-color-adjust: exact;
      -webkit-print-color-adjust: exact;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      border-bottom: 2px solid #000;
      padding-bottom: 8px;
      margin-bottom: 6px;
    }
    header h1 { font-size: 15px; font-weight: 700; letter-spacing: -0.3px; }
    header p  { font-size: 10px; color: #555; }
    .warning {
      font-size: 9.5px;
      color: #555;
      margin-bottom: 14px;
      border-left: 2px solid #000;
      padding-left: 6px;
    }
    table {
      width: 100%;
      border-collapse: collapse;
    }
    thead th {
      font-size: 9px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      padding: 5px 8px;
      border-bottom: 1px solid #000;
      text-align: left;
    }
    thead th.num { width: 28px; }
    tbody tr { border-bottom: 1px solid #ccc; page-break-inside: avoid; }
    tbody tr:last-child { border-bottom: none; }
    tbody td {
      padding: 6px 8px;
      vertical-align: middle;
      word-break: break-all;
    }
    td.num { color: #888; font-size: 10px; text-align: right; padding-right: 12px; }
    td.mono {
      font-family: 'JetBrains Mono', 'Courier New', monospace;
      font-size: 10px;
      letter-spacing: 0.5px;
    }
    footer {
      margin-top: 14px;
      font-size: 9px;
      color: #888;
      text-align: right;
      border-top: 1px solid #ccc;
      padding-top: 6px;
    }
    @media print {
      body { padding: 0; }
      @page { margin: 18mm 16mm; }
    }
  </style>
</head>
<body>
  <header>
    <h1>PassVault — Password Export</h1>
    <p>${date} &nbsp;·&nbsp; ${passwords.length} entries</p>
  </header>
  <p class="warning">Keep this document secure. Do not share or store it unencrypted.</p>
  <table>
    <thead>
      <tr>
        <th class="num">#</th>
        <th>Website</th>
        <th>Username</th>
        <th>Password</th>
      </tr>
    </thead>
    <tbody>${rows}</tbody>
  </table>
  <footer>PassVault · exported ${date}</footer>
</body>
</html>`;

            const win = window.open("", "_blank");
            if (!win) return;
            win.document.write(html);
            win.document.close();
            win.focus();
            win.print();
        } catch (err) {
            console.error("Failed to generate password export:", err);
        }
    }
</script>

<header class="app-bar">
    <div class="app-bar-inner">

        <div class="brand">
            <div class="brand-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4z" fill="currentColor"/>
                    <path d="M10 14l-2.5-2.5 1.41-1.41L10 11.17l4.59-4.58L16 8l-6 6z" fill="white"/>
                </svg>
            </div>
            <span class="brand-name">PassVault</span>
        </div>

        <div class="search-wrapper">
            <Searchbar />
        </div>

        <div class="actions">
            <CsvUploadButton />

            <button
                class="icon-btn"
                onclick={printPasswords}
                title="Export passwords as PDF"
                aria-label="Export passwords as PDF"
            >
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="6 9 6 2 18 2 18 9"/>
                    <path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/>
                    <rect x="6" y="14" width="12" height="8"/>
                </svg>
            </button>

            <button
                class="icon-btn"
                onclick={theme.toggle}
                aria-label={$theme === "dark" ? "Switch to light mode" : "Switch to dark mode"}
                title={$theme === "dark" ? "Switch to light mode" : "Switch to dark mode"}
            >
                {#if $theme === "dark"}
                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <circle cx="12" cy="12" r="4"/>
                        <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>
                    </svg>
                {:else}
                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>
                    </svg>
                {/if}
            </button>

            <Timer />
            <AccountMenu />
        </div>

    </div>
</header>

<style>
    .app-bar {
        position: sticky;
        top: 0;
        z-index: 200;
        height: 64px;
        background-color: var(--color-surface);
        border-bottom: 1px solid var(--color-border);
        box-shadow: var(--shadow-xs);
        display: flex;
        align-items: center;
        padding: 0 20px;
        flex-shrink: 0;
    }

    .app-bar-inner {
        width: 100%;
        max-width: 1440px;
        margin: 0 auto;
        display: flex;
        align-items: center;
        position: relative;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 10px;
        text-decoration: none;
        flex-shrink: 0;
        z-index: 1;
    }

    .brand-icon {
        width: 32px;
        height: 32px;
        border-radius: var(--radius-md);
        background-color: var(--color-primary);
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .brand-icon svg {
        width: 20px;
        height: 20px;
    }

    .brand-name {
        font-size: 17px;
        font-weight: 600;
        color: var(--color-text);
        letter-spacing: -0.3px;
    }

    .search-wrapper {
        position: absolute;
        left: 50%;
        transform: translateX(-50%);
        pointer-events: all;
    }

    .actions {
        display: flex;
        align-items: center;
        gap: 6px;
        margin-left: auto;
        flex-shrink: 0;
        z-index: 1;
    }

    .icon-btn {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 36px;
        height: 36px;
        background: transparent;
        border: none;
        border-radius: var(--radius-full);
        color: var(--color-text-secondary);
        cursor: pointer;
        transition: background-color 0.15s, color 0.15s;
    }

    .icon-btn:hover {
        background-color: var(--color-surface-variant);
        color: var(--color-text);
    }
</style>
