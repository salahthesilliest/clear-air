import SwiftUI
import UserNotifications
import WebKit

/// Runs Nimbo and gives it what a web page can't do on its own:
/// reminders while the app is closed, vibration, and saving files.
@MainActor
final class WebModel: NSObject, ObservableObject {
    enum State { case loading, ready, offline }

    @Published var state = State.loading
    @Published var scheme: ColorScheme?
    @Published var asking = false

    let home = URL(string: "https://getnimbo.pages.dev/")!
    private var pendingKey: String?
    private var savedFile: URL?

    lazy var view: WKWebView = {
        let config = WKWebViewConfiguration()
        config.limitsNavigationsToAppBoundDomains = true // lets Nimbo keep an offline copy
        config.allowsInlineMediaPlayback = true
        let js = Bundle.main.url(forResource: "bridge", withExtension: "js").flatMap { try? String(contentsOf: $0, encoding: .utf8) } ?? ""
        config.userContentController.addUserScript(WKUserScript(source: js, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        config.userContentController.addScriptMessageHandler(Handler(self), contentWorld: .page, name: "nimbo")

        let web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = self
        web.uiDelegate = self
        web.isOpaque = false
        web.backgroundColor = .clear
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.scrollView.bounces = false
        web.allowsLinkPreview = false
        return web
    }()

    func load() {
        state = .loading
        view.load(URLRequest(url: home))
    }

    // MARK: Private link (nimbo://k=…)

    func askToOpen(_ url: URL) {
        guard url.scheme == "nimbo",
              let match = url.absoluteString.firstMatch(of: /k=([\w-]{16,64})/) else { return }
        pendingKey = String(match.1)
        asking = true
    }

    func openLog() {
        guard let key = pendingKey else { return }
        pendingKey = nil
        view.callAsyncJavaScript("""
            const r = await fetch('/api/data', { headers: { 'x-key': key } }), d = await r.json();
            if (!d || !Array.isArray(d.logs)) return false;
            localStorage.setItem('clearair_key', key);
            localStorage.setItem('clearair', JSON.stringify(d));
            location.replace('/#k=' + key);
            setTimeout(() => location.reload(), 50);
            return true;
            """, arguments: ["key": key], in: nil, in: .page)
    }

    // MARK: Messages from Nimbo

    func handle(_ body: [String: Any]) async -> Any? {
        switch body["k"] as? String {
        case "haptic":
            haptic(strong: (body["n"] as? Int ?? 1) > 1)
        case "theme":
            scheme = ["dark": .dark, "light": .light][body["v"] as? String ?? ""]
        case "permission":
            let center = UNUserNotificationCenter.current()
            if body["ask"] as? Bool == true { _ = try? await center.requestAuthorization(options: [.alert, .sound]) }
            switch await center.notificationSettings().authorizationStatus {
            case .authorized, .provisional, .ephemeral: return "granted"
            case .denied: return "denied"
            default: return "default"
            }
        case "reminders":
            await schedule(body["list"] as? [[String: Any]] ?? [])
        default: break
        }
        return nil
    }

    private func haptic(strong: Bool) {
        if strong { UINotificationFeedbackGenerator().notificationOccurred(.success) }
        else { UIImpactFeedbackGenerator(style: .light).impactOccurred() }
    }

    private func schedule(_ list: [[String: Any]]) async {
        let center = UNUserNotificationCenter.current()
        center.removeAllPendingNotificationRequests()
        for item in list.prefix(40) {
            guard let id = item["id"] as? String, let ms = item["t"] as? Double,
                  let title = item["title"] as? String, let text = item["body"] as? String else { continue }
            let wait = ms / 1000 - Date().timeIntervalSince1970
            guard wait > 1 else { continue }
            let content = UNMutableNotificationContent()
            content.title = title
            content.body = text
            content.sound = .default
            try? await center.add(UNNotificationRequest(identifier: id, content: content, trigger: UNTimeIntervalNotificationTrigger(timeInterval: wait, repeats: false)))
        }
    }

    // MARK: Helpers

    private var top: UIViewController? {
        var vc = view.window?.rootViewController
        while let next = vc?.presentedViewController { vc = next }
        return vc
    }

    /// Keeps the message handler from holding on to the model
    private final class Handler: NSObject, WKScriptMessageHandlerWithReply {
        weak var model: WebModel?
        init(_ model: WebModel) { self.model = model }
        func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) async -> (Any?, String?) {
            guard message.frameInfo.isMainFrame, message.frameInfo.securityOrigin.host == "getnimbo.pages.dev",
                  let body = message.body as? [String: Any] else { return (nil, "Not allowed") }
            return (await model?.handle(body) ?? NSNull(), nil)
        }
    }
}

// MARK: Pages, links and downloads

extension WebModel: WKNavigationDelegate, WKUIDelegate, WKDownloadDelegate {
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction) async -> WKNavigationActionPolicy {
        if action.shouldPerformDownload { return .download }
        guard let url = action.request.url, action.targetFrame?.isMainFrame ?? true else { return .allow }
        if url.host == home.host || ["about", "blob"].contains(url.scheme ?? "") { return .allow }
        if ["https", "http", "mailto", "tel", "sms"].contains(url.scheme ?? "") { await UIApplication.shared.open(url) }
        return .cancel
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) { state = .ready }
    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) {
        if (error as NSError).code != NSURLErrorCancelled { state = .offline }
    }
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) { load() }

    func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration, for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let url = action.request.url { UIApplication.shared.open(url) }
        return nil
    }

    func webView(_ webView: WKWebView, decideMediaCapturePermissionsFor origin: WKSecurityOrigin, initiatedBy frame: WKFrameInfo, type: WKMediaCaptureType) async -> WKPermissionDecision {
        origin.host == home.host ? .grant : .deny
    }

    func webView(_ webView: WKWebView, navigationAction: WKNavigationAction, didBecome download: WKDownload) { download.delegate = self }

    func download(_ download: WKDownload, decideDestinationUsing response: URLResponse, suggestedFilename: String) async -> URL? {
        let folder = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString)
        try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        savedFile = folder.appendingPathComponent(suggestedFilename)
        return savedFile
    }

    func downloadDidFinish(_ download: WKDownload) {
        guard let file = savedFile else { return }
        top?.present(UIActivityViewController(activityItems: [file], applicationActivities: nil), animated: true)
    }
}

struct WebView: UIViewRepresentable {
    let model: WebModel
    func makeUIView(context: Context) -> WKWebView {
        model.load()
        return model.view
    }
    func updateUIView(_ view: WKWebView, context: Context) {}
}
