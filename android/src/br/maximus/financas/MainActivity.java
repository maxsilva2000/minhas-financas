package br.maximus.financas;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;
import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/** Mostra o aplicativo que vem dentro do APK. Não usa internet. */
public class MainActivity extends Activity {
  static final String HOST = "appassets.androidplatform.net";
  static final int ABRIR = 1, SALVAR = 2;
  WebView w;
  ValueCallback<Uri[]> escolha;
  String conteudo;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    w = new WebView(this);
    w.setBackgroundColor(getColor(R.color.fundo));
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setAllowFileAccess(false);
    s.setAllowContentAccess(false);
    s.setTextZoom(100);
    w.addJavascriptInterface(new Nativo(), "Nativo");
    w.setWebViewClient(new WebViewClient() {
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        if (!HOST.equals(r.getUrl().getHost())) return vazio();
        String p = r.getUrl().getPath();
        p = p == null || p.equals("/") ? "index.html" : p.substring(1);
        try {
          InputStream i = getAssets().open(p);
          return new WebResourceResponse(tipo(p), p.endsWith(".html") ? "utf-8" : null, i);
        } catch (Exception e) { return vazio(); }
      }
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl();
        if (HOST.equals(u.getHost())) return false;
        if ("https".equals(u.getScheme())) {
          try { startActivity(new Intent(Intent.ACTION_VIEW, u)); }
          catch (Exception e) { aviso("Não foi possível abrir"); }
        }
        return true;
      }
    });
    w.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> c, FileChooserParams p) {
        if (escolha != null) escolha.onReceiveValue(null);
        escolha = c;
        try {
          Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*");
          startActivityForResult(i, ABRIR);
        } catch (Exception e) { escolha = null; aviso("Não foi possível abrir os arquivos"); return false; }
        return true;
      }
    });
    setContentView(w);
    if (b == null || w.restoreState(b) == null) w.loadUrl("https://" + HOST + "/");
  }

  static WebResourceResponse vazio() {
    return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", null, new ByteArrayInputStream(new byte[0]));
  }

  static String tipo(String p) {
    if (p.endsWith(".html")) return "text/html";
    if (p.endsWith(".png")) return "image/png";
    if (p.endsWith(".woff2")) return "font/woff2";
    if (p.endsWith(".js")) return "text/javascript";
    if (p.endsWith(".webmanifest")) return "application/manifest+json";
    return "application/octet-stream";
  }

  void aviso(String t) { Toast.makeText(this, t, Toast.LENGTH_LONG).show(); }

  class Nativo {
    @JavascriptInterface public void salvar(final String nome, final String texto) {
      runOnUiThread(() -> {
        conteudo = texto;
        try {
          startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE)
              .setType("application/json").putExtra(Intent.EXTRA_TITLE, nome), SALVAR);
        } catch (Exception e) { conteudo = null; aviso("Não foi possível salvar"); }
      });
    }
  }

  @Override protected void onActivityResult(int q, int r, Intent d) {
    super.onActivityResult(q, r, d);
    Uri u = r == RESULT_OK && d != null ? d.getData() : null;
    if (q == ABRIR && escolha != null) {
      escolha.onReceiveValue(u == null ? null : new Uri[] {u});
      escolha = null;
    } else if (q == SALVAR) {
      if (u != null && conteudo != null) {
        try (OutputStream o = getContentResolver().openOutputStream(u, "wt")) {
          o.write(conteudo.getBytes(StandardCharsets.UTF_8));
          aviso("Cópia salva");
        } catch (Exception e) { aviso("Não foi possível salvar a cópia"); }
      } else aviso("A cópia não foi salva");
      conteudo = null;
    }
  }

  @Override protected void onSaveInstanceState(Bundle b) { super.onSaveInstanceState(b); w.saveState(b); }
  @Override protected void onPause() { super.onPause(); w.onPause(); }
  @Override protected void onResume() { super.onResume(); w.onResume(); }

  @Override public void onBackPressed() {
    if (w.canGoBack()) w.goBack(); else super.onBackPressed();
  }
}
