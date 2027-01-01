package ai.zehnyar.mobile;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import androidx.webkit.WebViewAssetLoader;

public class MainActivity extends Activity {
    private static final String APP_ASSET_HOST = "appassets.androidplatform.net";
    private static final String REPORT_EMAIL = "ssadra635@gmail.com";
    private WebView webView;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        webView = new WebView(this);
        setContentView(webView);

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setSupportZoom(true);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setLoadWithOverviewMode(true);
        settings.setUseWideViewPort(true);

        WebViewAssetLoader assetLoader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return assetLoader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return handleNavigation(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, String url) {
                return handleNavigation(Uri.parse(url));
            }
        });
        webView.loadUrl("https://" + APP_ASSET_HOST + "/assets/index.html");
    }

    private boolean handleNavigation(Uri uri) {
        String scheme = uri.getScheme();
        if ("mailto".equalsIgnoreCase(scheme)) {
            Intent emailIntent = new Intent(Intent.ACTION_SENDTO, uri);
            try {
                startActivity(Intent.createChooser(emailIntent, "ارسال گزارش به ناشر"));
            } catch (ActivityNotFoundException exception) {
                Toast.makeText(
                        this,
                        "برنامهٔ ایمیل پیدا نشد؛ برای گزارش با " + REPORT_EMAIL + " تماس بگیرید.",
                        Toast.LENGTH_LONG
                ).show();
            }
            return true;
        }

        // The Android package is a local, offline WebView. Do not let links or
        // script-driven navigations send users to an external website/store.
        return !("https".equalsIgnoreCase(scheme)
                && APP_ASSET_HOST.equalsIgnoreCase(uri.getHost()));
    }

    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
