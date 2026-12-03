package sis.kousaka.kirifetch.core;

import java.util.Arrays;

public final class CoreTest {
    private static void check(boolean ok) { if (!ok) throw new AssertionError(); }
    public static void main(String[] args) {
        CharacterSelection.Character[] expected = {CharacterSelection.Character.SAORI, CharacterSelection.Character.SAORI, CharacterSelection.Character.AYASE, CharacterSelection.Character.KURONEKO, CharacterSelection.Character.SHIRO, CharacterSelection.Character.KIRINO};
        for (int i = 0; i < expected.length; i++) check(CharacterSelection.select(i + 14, false) == expected[i]);
        check(CharacterSelection.select(20, false) == CharacterSelection.Character.NEUTRAL);
        check(CharacterSelection.select(14, true) == CharacterSelection.Character.KIRINO);
        KousakaProperties p = KousakaProperties.read(new KousakaProperties.Provider() { public String get(String key) { return key.endsWith("name") ? "ProjectKousaka" : "1"; }});
        check(p.detected && "1".equals(p.version));
        check(!KousakaProperties.read(new KousakaProperties.Provider() { public String get(String key) { return "ProjectKousaka "; }}).detected);
        check(!KousakaProperties.read(new KousakaProperties.Provider() { public String get(String key) { throw new IllegalStateException(); }}).detected);
        check(DialogueSelection.choose(false, 10, false, false, false, 0, false) == DialogueSelection.Reaction.LOW_BATTERY);
        check(DialogueSelection.choose(false, -1, true, false, false, 0, false) == DialogueSelection.Reaction.CHARGING);
        check(ReportFormatter.format(Arrays.asList(new ReportFormatter.Field("System", "Kernel", null))).contains("Kernel: Unavailable"));
        System.out.println("Core tests passed");
    }
}
