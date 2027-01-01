package it.tombola.sacchetto;
import android.app.Activity;
import android.media.AudioManager;
import android.content.Context;
import android.os.Bundle;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.view.WindowManager;
import android.webkit.*;
public class Main extends Activity implements ValueCallback<String> {
  WebView w;
  /* la pagina chiede la stampa di Android, che permette anche di salvare in PDF */
  public class Bridge {
    @JavascriptInterface public void print(final String nome){
      runOnUiThread(new Runnable(){ @Override public void run(){
        PrintManager p=(PrintManager)getSystemService(Context.PRINT_SERVICE);
        PrintAttributes a=new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.ISO_A4).setColorMode(PrintAttributes.COLOR_MODE_COLOR).setMinMargins(PrintAttributes.Margins.NO_MARGINS).build();
        if(p!=null) p.print(nome,w.createPrintDocumentAdapter(nome),a);
      }});
    }
  }
  @Override public void onCreate(Bundle b){
    super.onCreate(b);
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    setVolumeControlStream(AudioManager.STREAM_MUSIC);
    w=new WebView(this); w.setBackgroundColor(0xFF14265C);
    WebSettings s=w.getSettings();
    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setMediaPlaybackRequiresUserGesture(false); s.setTextZoom(100);
    w.setWebViewClient(new WebViewClient()); w.setWebChromeClient(new WebChromeClient());
    w.addJavascriptInterface(new Bridge(),"Android");
    setContentView(w); w.loadUrl("file:///android_asset/index.html");
  }
  @Override public void onBackPressed(){ w.evaluateJavascript("goBack()",this); }
  @Override public void onReceiveValue(String v){ if(!"true".equals(v)) moveTaskToBack(true); }
  @Override protected void onPause(){ super.onPause(); w.onPause(); }
  @Override protected void onResume(){ super.onResume(); w.onResume(); }
  @Override protected void onDestroy(){ w.destroy(); super.onDestroy(); }
}
