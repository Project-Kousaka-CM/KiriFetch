package sis.kousaka.kirifetch.core;

/** Character selection is intentionally independent of Android framework classes. */
public final class CharacterSelection {
    public enum Character { SAORI, AYASE, KURONEKO, SHIRO, KIRINO, NEUTRAL }
    private CharacterSelection() {}
    public static Character select(int api, boolean kousaka) {
        if (kousaka) return Character.KIRINO;
        switch (api) {
            case 14: case 15: return Character.SAORI;
            case 16: return Character.AYASE;
            case 17: return Character.KURONEKO;
            case 18: return Character.SHIRO;
            case 19: return Character.KIRINO;
            default: return Character.NEUTRAL;
        }
    }
}
