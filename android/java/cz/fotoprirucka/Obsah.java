package cz.fotoprirucka;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.regex.Pattern;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

/** Rozbalení staženého repozitáře. Bez závislostí na Androidu, ať jde zkoušet na počítači. */
final class Obsah {
    static final String ZDROJ = "https://codeload.github.com/xfrm74/fotokarty/zip/refs/heads/main";
    private static final Pattern POVOLENE =
            Pattern.compile("(karty|zaklady)/[A-Za-z0-9_-]+\\.md|kresby/[A-Za-z0-9_-]+\\.svg|scripts/sceny\\.txt");
    private static final long STROP = 50L * 1024 * 1024;

    /** Vybere karty, kresby, základy a seznam scén; vrátí počet karet. */
    static int rozbal(InputStream zip, File cil) throws IOException {
        int karet = 0;
        long celkem = 0;
        boolean sceny = false;
        byte[] blok = new byte[16384];
        try (ZipInputStream z = new ZipInputStream(zip)) {
            for (ZipEntry e; (e = z.getNextEntry()) != null; ) {
                String jmeno = e.getName().substring(e.getName().indexOf('/') + 1);
                if (e.isDirectory() || !POVOLENE.matcher(jmeno).matches()) continue;
                File soubor = new File(cil, jmeno);
                soubor.getParentFile().mkdirs();
                try (OutputStream ven = new FileOutputStream(soubor)) {
                    for (int n; (n = z.read(blok)) > 0; ) {
                        celkem += n;
                        if (celkem > STROP) throw new IOException("obsah je podezřele velký");
                        ven.write(blok, 0, n);
                    }
                }
                if (jmeno.startsWith("karty/")) karet++;
                if (jmeno.equals("scripts/sceny.txt")) sceny = true;
            }
        }
        if (karet == 0 || !sceny) throw new IOException("v archivu chybí karty");
        return karet;
    }

    static void smaz(File f) {
        File[] deti = f.listFiles();
        if (deti != null) for (File d : deti) smaz(d);
        f.delete();
    }
}
