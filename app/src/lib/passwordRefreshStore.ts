import { writable } from 'svelte/store';

// Increment this value to notify listeners that the password list should refresh.
export const passwordRefreshTrigger = writable(0);
