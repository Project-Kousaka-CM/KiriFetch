package sis.kousaka.kirifetch.core;

/** Interprets already-read properties; obtaining them is the provider's responsibility. */
public final class KousakaProperties {
    public interface Provider { String get(String exactKey); }
    public final boolean detected;
    public final String version;
    public final String codename;
    private KousakaProperties(boolean detected, String version, String codename) {
        this.detected = detected; this.version = version; this.codename = codename;
    }
    public static KousakaProperties read(Provider provider) {
        try {
            if (!"ProjectKousaka".equals(provider.get("ro.kousaka.name")))
                return new KousakaProperties(false, null, null);
            return new KousakaProperties(true, clean(provider.get("ro.kousaka.version")),
                    clean(provider.get("ro.kousaka.codename")));
        } catch (RuntimeException e) { return new KousakaProperties(false, null, null); }
    }
    private static String clean(String value) {
        if (value == null || value.length() == 0 || value.length() > 128) return null;
        for (int i = 0; i < value.length(); i++) if (Character.isISOControl(value.charAt(i))) return null;
        return value.trim().length() == 0 ? null : value.trim();
    }
}
