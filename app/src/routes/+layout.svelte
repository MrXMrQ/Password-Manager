<script lang="ts">
    import { onMount } from 'svelte';
    import { theme } from '$lib/themeStore';

    let { children } = $props();

    onMount(() => {
        theme.init();
    });
</script>

{@render children()}

<style>
    :global(:root) {
        --color-bg:               #f8fafc;
        --color-surface:          #ffffff;
        --color-surface-variant:  #f1f5f9;
        --color-border:           #e2e8f0;
        --color-border-medium:    #cbd5e1;
        --color-primary:          #2563eb;
        --color-primary-hover:    #1d4ed8;
        --color-primary-muted:    #eff6ff;
        --color-on-primary:       #ffffff;
        --color-text:             #0f172a;
        --color-text-secondary:   #64748b;
        --color-text-disabled:    #94a3b8;
        --color-error:            #dc2626;
        --color-error-bg:         rgba(220, 38, 38, 0.08);
        --color-error-border:     rgba(220, 38, 38, 0.20);
        --color-success:          #16a34a;
        --color-success-bg:       rgba(22, 163, 74, 0.08);
        --color-success-border:   rgba(22, 163, 74, 0.20);
        --shadow-xs:  0 1px 2px rgba(0,0,0,0.05);
        --shadow-sm:  0 1px 3px rgba(0,0,0,0.07), 0 1px 2px rgba(0,0,0,0.05);
        --shadow-md:  0 4px 6px rgba(0,0,0,0.06), 0 2px 4px rgba(0,0,0,0.04);
        --shadow-lg:  0 10px 15px rgba(0,0,0,0.08), 0 4px 6px rgba(0,0,0,0.04);
        --shadow-xl:  0 20px 30px rgba(0,0,0,0.10), 0 8px 12px rgba(0,0,0,0.06);
        --radius-sm:   6px;
        --radius-md:   10px;
        --radius-lg:   14px;
        --radius-xl:   20px;
        --radius-2xl:  28px;
        --radius-full: 9999px;
        /* background orb colours (light mode) */
        --orb-a: rgba(37,  99, 235, 0.07);
        --orb-b: rgba(124, 58, 237, 0.05);
        --orb-c: rgba(14, 165, 233, 0.04);
    }

    :global(.dark) {
        --color-bg:               #0f1117;
        --color-surface:          #1a1f2e;
        --color-surface-variant:  #242a3a;
        --color-border:           rgba(255,255,255,0.08);
        --color-border-medium:    rgba(255,255,255,0.15);
        --color-primary:          #60a5fa;
        --color-primary-hover:    #93c5fd;
        --color-primary-muted:    rgba(96,165,250,0.12);
        --color-on-primary:       #0c1d3a;
        --color-text:             #e2e8f0;
        --color-text-secondary:   #94a3b8;
        --color-text-disabled:    #475569;
        --color-error:            #f87171;
        --color-error-bg:         rgba(248,113,113,0.10);
        --color-error-border:     rgba(248,113,113,0.25);
        --color-success:          #4ade80;
        --color-success-bg:       rgba(74,222,128,0.10);
        --color-success-border:   rgba(74,222,128,0.25);
        --shadow-xs:  0 1px 2px rgba(0,0,0,0.50);
        --shadow-sm:  0 1px 3px rgba(0,0,0,0.40), 0 1px 2px rgba(0,0,0,0.30);
        --shadow-md:  0 4px 6px rgba(0,0,0,0.30), 0 2px 4px rgba(0,0,0,0.20);
        --shadow-lg:  0 10px 15px rgba(0,0,0,0.40), 0 4px 6px rgba(0,0,0,0.30);
        --shadow-xl:  0 20px 30px rgba(0,0,0,0.50), 0 8px 12px rgba(0,0,0,0.40);
        /* background orb colours (dark mode) */
        --orb-a: rgba(96,  165, 250, 0.09);
        --orb-b: rgba(167, 139, 250, 0.07);
        --orb-c: rgba(34,  211, 238, 0.05);
    }

    :global(*, *::before, *::after) {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
    }

    /* Smooth theme transitions on key properties only */
    :global(*) {
        transition: background-color 0.2s ease, border-color 0.2s ease, color 0.15s ease;
    }

    :global(html) {
        height: 100%;
        font-size: 14px;
    }

    :global(body) {
        font-family: 'Roboto', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
        background-color: var(--color-bg);
        color: var(--color-text);
        line-height: 1.5;
        height: 100%;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }

    :global(button) { font-family: inherit; cursor: pointer; }
    :global(input, textarea, select) { font-family: inherit; }
    :global(a) { color: var(--color-primary); text-decoration: none; }
    :global(a:hover) { text-decoration: underline; }

    :global(::-webkit-scrollbar) { width: 6px; height: 6px; }
    :global(::-webkit-scrollbar-track) { background: transparent; }
    :global(::-webkit-scrollbar-thumb) {
        background-color: var(--color-border-medium);
        border-radius: 3px;
    }
    :global(::-webkit-scrollbar-thumb:hover) { background-color: var(--color-text-disabled); }
</style>
