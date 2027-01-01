package it.tombola.sacchetto;
import android.app.Activity;
import android.media.AudioManager;
import android.os.Bundle;
import android.view.WindowManager;
import android.webkit.*;
public class Main extends Activity implements ValueCallback<String> {
  WebView w;
  @Override public void onCreate(Bundle b){
    super.onCreate(b);
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    setVolumeControlStream(AudioManager.STREAM_MUSIC);
    w=new WebView(this); w.setBackgroundColor(0xFF14265C);
    WebSettings s=w.getSettings();
    s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setMediaPlaybackRequiresUserGesture(false); s.setTextZoom(100);
    w.setWebViewClient(new WebViewClient()); w.setWebChromeClient(new WebChromeClient());
    setContentView(w); w.loadUrl("file:///android_asset/index.html");
  }
  @Override public void onBackPressed(){ w.evaluateJavascript("goBack()",this); }
  @Override public void onReceiveValue(String v){ if(!"true".equals(v)) moveTaskToBack(true); }
  @Override protected void onPause(){ super.onPause(); w.onPause(); }
  @Override protected void onResume(){ super.onResume(); w.onResume(); }
  @Override protected void onDestroy(){ w.destroy(); super.onDestroy(); }
}
