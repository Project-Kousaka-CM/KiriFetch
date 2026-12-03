package sis.kousaka.kirifetch.core;

import java.util.List;

/** Formats only explicitly supplied, non-sensitive fields in their original order. */
public final class ReportFormatter {
    public static final class Field {
        public final String section, label, value;
        public Field(String section, String label, String value) {
            this.section = section; this.label = label; this.value = value;
        }
    }
    private ReportFormatter() {}
    public static String format(List<Field> fields) {
        StringBuilder out = new StringBuilder("KiriFetch device report\n");
        String section = null;
        for (Field field : fields) {
            if (!field.section.equals(section)) {
                section = field.section;
                out.append('\n').append(section).append('\n');
            }
            out.append(field.label).append(": ").append(field.value == null || field.value.length() == 0 ? "Unavailable" : field.value).append('\n');
        }
        return out.toString();
    }
}
