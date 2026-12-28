package cz.fotoprirucka;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Insets;
import android.net.Uri;
import android.os.Bundle;
import android.view.WindowInsets;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

public class MainActivity extends Activity {
    private static final String ADRESA = "https://app.local/";
    private WebView web;
    private volatile boolean stahuje;

    @Override
    protected void onCreate(Bundle stav) {
        super.onCreate(stav);
        zahodStaryObsah();
        web = new WebView(this);
        FrameLayout ram = new FrameLayout(this);
        ram.addView(web);
        ram.setOnApplyWindowInsetsListener((v, okraje) -> {
            Insets i = okraje.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.ime());
            v.setPadding(i.left, i.top, i.right, i.bottom);
            return WindowInsets.CONSUMED;
        });
        setContentView(ram);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setBuiltInZoomControls(true);
        web.getSettings().setDisplayZoomControls(false);
        web.getSettings().setAllowFileAccess(false);
        web.addJavascriptInterface(new Most(), "Aplikace");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                return odpoved(r.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                if (r.getUrl().toString().startsWith(ADRESA)) return false;
                if ("https".equals(r.getUrl().getScheme())) {
                    startActivity(new Intent(Intent.ACTION_VIEW, r.getUrl()));
                }
                return true;
            }
        });
        if (stav == null || web.restoreState(stav) == null) web.loadUrl(ADRESA + "index.html");
    }

    @Override
    protected void onSaveInstanceState(Bundle stav) {
        super.onSaveInstanceState(stav);
        web.saveState(stav);
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        if (web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }

    private File stazene() {
        return new File(getFilesDir(), "obsah");
    }

    /** Po instalaci novější APK platí její obsah, ne dříve stažený. */
    private void zahodStaryObsah() {
        try {
            long instalace = getPackageManager().getPackageInfo(getPackageName(), 0).lastUpdateTime;
            if (stazene().lastModified() < instalace) Obsah.smaz(stazene());
        } catch (android.content.pm.PackageManager.NameNotFoundException e) {
            throw new IllegalStateException(e);
        }
    }

    private WebResourceResponse odpoved(Uri adresa) {
        String cesta = adresa.getPath() == null ? "" : adresa.getPath().replaceFirst("^/", "");
        if (!"app.local".equals(adresa.getHost()) || cesta.contains("..")) return chyba();
        String typ = cesta.endsWith(".html") ? "text/html" : cesta.endsWith(".js") ? "text/javascript"
                : cesta.endsWith(".css") ? "text/css" : cesta.endsWith(".svg") ? "image/svg+xml"
                : cesta.endsWith(".json") ? "application/json" : "text/plain";
        try {
            InputStream data;
            if (cesta.equals("obsah/seznam.json")) {
                data = new ByteArrayInputStream(seznam().getBytes(StandardCharsets.UTF_8));
            } else if (cesta.startsWith("obsah/") && stazene().isDirectory()) {
                data = new FileInputStream(new File(getFilesDir(), cesta));
            } else {
                data = getAssets().open(cesta.startsWith("obsah/") ? cesta : "web/" + cesta);
            }
            return new WebResourceResponse(typ, "utf-8", data);
        } catch (Exception e) {
            return chyba();
        }
    }

    private static WebResourceResponse chyba() {
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not found", null,
                new ByteArrayInputStream(new byte[0]));
    }

    private String seznam() throws Exception {
        JSONObject o = new JSONObject();
        for (String slozka : new String[] {"karty", "zaklady"}) {
            String[] jmena = stazene().isDirectory()
                    ? new File(stazene(), slozka).list() : getAssets().list("obsah/" + slozka);
            if (jmena == null) jmena = new String[0];
            Arrays.sort(jmena);
            o.put(slozka, new JSONArray(jmena));
        }
        o.put("stazeno", stazene().isDirectory() ? stazene().lastModified() : 0);
        return o.toString();
    }

    private final class Most {
        @JavascriptInterface
        public void aktualizovat() {
            if (stahuje) return;
            stahuje = true;
            new Thread(() -> {
                String zprava;
                boolean hotovo = false;
                File novy = new File(getFilesDir(), "obsah.novy");
                File stary = new File(getFilesDir(), "obsah.stary");
                try {
                    Obsah.smaz(novy);
                    Obsah.smaz(stary);
                    HttpURLConnection c = (HttpURLConnection) new URL(Obsah.ZDROJ).openConnection();
                    c.setConnectTimeout(15000);
                    c.setReadTimeout(30000);
                    if (c.getResponseCode() != 200) throw new IOException("GitHub odpověděl " + c.getResponseCode());
                    int karet;
                    try (InputStream in = c.getInputStream()) {
                        karet = Obsah.rozbal(in, novy);
                    }
                    novy.setLastModified(System.currentTimeMillis());
                    if (stazene().exists() && !stazene().renameTo(stary)) throw new IOException("nejde nahradit obsah");
                    if (!novy.renameTo(stazene())) {
                        stary.renameTo(stazene());
                        throw new IOException("nejde uložit obsah");
                    }
                    Obsah.smaz(stary);
                    zprava = "Staženo, karet: " + karet;
                    hotovo = true;
                } catch (Exception e) {
                    zprava = "Aktualizace se nepovedla: " + e.getMessage();
                } finally {
                    Obsah.smaz(novy);
                    stahuje = false;
                }
                String js = "poAktualizaci(" + JSONObject.quote(zprava) + "," + hotovo + ")";
                runOnUiThread(() -> web.evaluateJavascript(js, null));
            }).start();
        }
    }
}
