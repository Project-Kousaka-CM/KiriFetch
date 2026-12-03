package sis.kousaka.kirifetch.core;

/** Selects a stable reaction key. Presentation maps keys to localized resources. */
public final class DialogueSelection {
    public enum Reaction { UNAVAILABLE, LOW_BATTERY, LOW_STORAGE, LOW_MEMORY, FULL, CHARGING, LONG_UPTIME, KOUSAKA, NORMAL }
    private DialogueSelection() {}
    public static Reaction choose(boolean unavailable, int batteryPercent, boolean charging,
                                  boolean lowStorage, boolean lowMemory, long uptimeSeconds,
                                  boolean kousaka) {
        if (unavailable) return Reaction.UNAVAILABLE;
        if (batteryPercent >= 0 && batteryPercent <= 15 && !charging) return Reaction.LOW_BATTERY;
        if (lowStorage) return Reaction.LOW_STORAGE;
        if (lowMemory) return Reaction.LOW_MEMORY;
        if (batteryPercent >= 100) return Reaction.FULL;
        if (charging) return Reaction.CHARGING;
        if (uptimeSeconds >= 7L * 24 * 60 * 60) return Reaction.LONG_UPTIME;
        if (kousaka) return Reaction.KOUSAKA;
        return Reaction.NORMAL;
    }
}
