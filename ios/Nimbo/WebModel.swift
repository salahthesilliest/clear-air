import AuthenticationServices
import StoreKit
import SwiftUI
import UserNotifications
import WebKit
import WidgetKit

/// Runs Nimbo and gives it what a web page can't do on its own:
/// signing in with Google or Apple, reminders while the app is closed, vibration, and saving files.
@MainActor
final class WebModel: NSObject, ObservableObject {
    enum State { case loading, ready, offline }

    @Published var state = State.loading
    @Published var scheme: ColorScheme?

    /// The newest Nimbo. This address can stay ahead of the front page, and later simply leads to it
    let home = URL(string: "https://getnimbo.pages.dev/next")!
    private var signInWindow: ASWebAuthenticationSession?
    private var savedFile: URL?
    private var appleAnswer: CheckedContinuation<String?, Never>?
    private let buzz = Buzz()
    private let shop = PlusShop()

    lazy var view: NimboWeb = {
        let config = WKWebViewConfiguration()
        config.limitsNavigationsToAppBoundDomains = true // lets Nimbo keep an offline copy
        config.allowsInlineMediaPlayback = true
        let js = Bundle.main.url(forResource: "bridge.js", withExtension: "txt").flatMap { try? String(contentsOf: $0, encoding: .utf8) } ?? ""
        config.userContentController.addUserScript(WKUserScript(source: js, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        config.userContentController.addScriptMessageHandler(Handler(self), contentWorld: .page, name: "nimbo")

        let web = NimboWeb(frame: .zero, configuration: config)
        web.navigationDelegate = self
        web.uiDelegate = self
        web.isOpaque = false
        web.backgroundColor = .clear
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.scrollView.bounces = false
        web.watchKeyboard()
        web.allowsLinkPreview = false
        return web
    }()

    /// Tells the page when Plus starts or ends, for example after a code or a renewal
    func startShop() {
        shop.changed = { [weak self] has in
            let json = has.flatMap { try? JSONSerialization.data(withJSONObject: $0) }.flatMap { String(data: $0, encoding: .utf8) } ?? "null"
            self?.view.evaluateJavaScript("window.nimboPlus && nimboPlus(\(json))")
        }
        shop.start()
    }

    func load() {
        if state != .loading { state = .loading }
        view.load(URLRequest(url: home))
    }

    // MARK: Sign in with Google

    /// Google doesn't allow its sign-in page inside an app, so iOS shows it in its own window.
    /// The page at /signin then answers with nimbo://signin?…
    private func signIn(_ address: String?) async -> String? {
        guard let address, let url = URL(string: address), url.host == "accounts.google.com" else { return nil }
        signInWindow?.cancel()
        let answer: URL? = await withCheckedContinuation { done in
            let window = ASWebAuthenticationSession(url: url, callbackURLScheme: "nimbo") { back, _ in
                done.resume(returning: back)
            }
            window.presentationContextProvider = self
            signInWindow = window
            window.start()
        }
        signInWindow = nil
        return answer?.absoluteString
    }

    // MARK: Sign in with Apple

    /// Shows Apple's own sign-in sheet and gives the page Apple's signed answer, which the server then checks
    private func signInWithApple(_ nonce: String?) async -> String? {
        guard let nonce, nonce.count == 64 else { return nil }
        appleAnswer?.resume(returning: nil)
        return await withCheckedContinuation { done in
            appleAnswer = done
            let request = ASAuthorizationAppleIDProvider().createRequest()
            request.requestedScopes = [.email]
            request.nonce = nonce
            let sheet = ASAuthorizationController(authorizationRequests: [request])
            sheet.delegate = self
            sheet.presentationContextProvider = self
            sheet.performRequests()
        }
    }

    // MARK: Messages from Nimbo

    func handle(_ body: [String: Any]) async -> Any? {
        #if targetEnvironment(simulator)
        // the tap test uses its own numbers, the page must not change them meanwhile
        if ProcessInfo.processInfo.environment["NIMBO_TAPS"] != nil, ["live", "widget"].contains(body["k"] as? String) { return nil }
        #endif
        switch body["k"] as? String {
        case "haptic":
            buzz.play(body["e"] as? [[Double]] ?? [[0, 0.5, 0.5]])
        case "keys":
            view.keyBar = body["bar"] as? Bool ?? true
        case "pending":
            // what the widgets, the Lock Screen and the icon's menu asked for while Nimbo was closed
            let go = Store.go
            Store.go = ""
            return ["logs": Store.logs.map { log -> [String: Any] in
                var one: [String: Any] = ["id": log.id, "t": log.t, "puffs": log.puffs]
                if let mood = log.mood { one["mood"] = mood }
                if let trig = log.trig { one["trig"] = trig }
                if log.full == true { one["full"] = true }
                return one
            }, "undo": Store.undone, "go": go] as [String: Any]
        case "widget":
            updateWidgets(body)
        case "awake": // the screen stays on while someone breathes
            UIApplication.shared.isIdleTimerDisabled = body["on"] as? Bool == true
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
            Store.box?.set(body["win"] as? [String] ?? [], forKey: "winText")
            await schedule(body["list"] as? [[String: Any]] ?? [])
        case "live": // the Live Activity: on or off, and what it shows on the right
            Live.on = body["on"] as? Bool == true
            Live.right = body["right"] as? String ?? "n"
            await Live.sync(fresh: true)
            return Live.report()
        case "settings":
            if let url = URL(string: UIApplication.openSettingsURLString) { await UIApplication.shared.open(url) }
        case "sleep":
            return await Nights.read(ask: body["ask"] as? Bool == true)
        case "push": // the address of this phone for messages from friends
            return await PushAddress.shared.get()
        case "icon":
            return await changeIcon(body["v"] as? String ?? "sky")
        case "plus":
            let scene = view.window?.windowScene
            switch body["do"] as? String {
            case "offers": return await shop.offers()
            case "buy": return await shop.buy(body["id"] as? String ?? "y", in: scene)
            case "restore": return await shop.restore()
            case "manage": if let scene { try? await AppStore.showManageSubscriptions(in: scene) }
            case "code": if let scene { try? await AppStore.presentOfferCodeRedeemSheet(in: scene) }
            default: break
            }
        case "signin":
            return await signIn(body["url"] as? String)
        case "apple":
            return await signInWithApple(body["nonce"] as? String)
        default: break
        }
        return nil
    }

    private func changeIcon(_ id: String) async -> Bool {
        let app = UIApplication.shared, name = id == "sky" ? nil : "Icon-" + id
        guard app.supportsAlternateIcons else { return false }
        if app.alternateIconName == name { return true }
        do { try await app.setAlternateIconName(name); return true } catch { return false }
    }

    /// Nimbo's latest numbers and looks for the widgets
    private func updateWidgets(_ body: [String: Any]) {
        guard let text = body["snap"] as? String, let data = text.data(using: .utf8),
              let snap = try? JSONDecoder().decode(Snap.self, from: data) else { return }
        let took = Set(body["took"] as? [String] ?? []), undone = Set(body["undone"] as? [String] ?? [])
        Store.box?.set(data, forKey: "snap")
        if !took.isEmpty {
            Store.gate.withLock { Store.logs.removeAll { took.contains($0.id) } }
            Store.took += took
        }
        if !undone.isEmpty { Store.undone.removeAll { undone.contains($0) } }
        for (mood, picture) in body["img"] as? [String: String] ?? [:] {
            guard ["happy", "wave", "cheer", "breathe"].contains(mood), let png = Data(base64Encoded: picture),
                  let file = Store.folder?.appendingPathComponent(mood + ".png") else { continue }
            try? png.write(to: file, options: .atomic)
            PhoneLink.shared.send(picture: file)
        }
        Store.refresh()
        PhoneLink.shared.send()
        Task { await Live.sync(fresh: UIApplication.shared.applicationState == .active) }
        // the menu when you hold the app icon
        UIApplication.shared.shortcutItems = [("log", "qlog", "plus"), ("crave", "crave", "wind"), ("icons", "qicon", "paintpalette")].compactMap { id, key, symbol in
            snap.txt[key].map { UIApplicationShortcutItem(type: id, localizedTitle: $0, localizedSubtitle: nil, icon: UIApplicationShortcutIcon(systemImageName: symbol)) }
        }
    }

    /// Asks the page to look for what is waiting
    func sync() {
        guard state == .ready else { return }
        view.evaluateJavaScript("window.nimboSync && nimboSync()")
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
            if let go = item["go"] as? String { content.userInfo = ["go": go] }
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

extension WebModel: ASAuthorizationControllerDelegate, ASAuthorizationControllerPresentationContextProviding {
    func presentationAnchor(for controller: ASAuthorizationController) -> ASPresentationAnchor {
        view.window ?? ASPresentationAnchor()
    }
    func authorizationController(controller: ASAuthorizationController, didCompleteWithAuthorization authorization: ASAuthorization) {
        let token = (authorization.credential as? ASAuthorizationAppleIDCredential)?.identityToken
        appleAnswer?.resume(returning: token.flatMap { String(data: $0, encoding: .utf8) } ?? "error")
        appleAnswer = nil
    }
    func authorizationController(controller: ASAuthorizationController, didCompleteWithError error: Error) {
        appleAnswer?.resume(returning: (error as? ASAuthorizationError)?.code == .canceled ? nil : "error")
        appleAnswer = nil
    }
}

extension WebModel: ASWebAuthenticationPresentationContextProviding {
    func presentationAnchor(for session: ASWebAuthenticationSession) -> ASPresentationAnchor {
        view.window ?? ASPresentationAnchor()
    }
}

// MARK: Pages, links and downloads

extension WebModel: WKNavigationDelegate, WKUIDelegate, WKDownloadDelegate {
    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction) async -> WKNavigationActionPolicy {
        if action.shouldPerformDownload { return .download }
        guard let url = action.request.url, action.targetFrame?.isMainFrame ?? true else { return .allow }
        // signing in, or starting again, comes back to the newest Nimbo and not to the front page
        let from = action.sourceFrame.request.url
        if url.host == home.host, url.path.isEmpty || url.path == "/", from?.host == home.host, let path = from?.path, path.hasPrefix("/signin") || path.hasPrefix(home.path) {
            webView.load(URLRequest(url: url.query.flatMap { URL(string: home.absoluteString + "?" + $0) } ?? home))
            return .cancel
        }
        if url.host == home.host || ["about", "blob"].contains(url.scheme ?? "") { return .allow }
        if ["https", "http", "mailto", "tel", "sms"].contains(url.scheme ?? "") { await UIApplication.shared.open(url) }
        return .cancel
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        state = .ready
        sync()
    }
    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) {
        if (error as NSError).code != NSURLErrorCancelled { state = .offline }
    }
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        UIApplication.shared.isIdleTimerDisabled = false
        load()
    }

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

/// Leaves out the strip with arrows above the keyboard where Nimbo doesn't need it
/// and tells the page where the keyboard starts, so the chat can end exactly there
final class NimboWeb: WKWebView, UIScrollViewDelegate {
    var keyBar = true
    override var inputAccessoryView: UIView? { keyBar ? super.inputAccessoryView : nil }

    func watchKeyboard() {
        scrollView.delegate = self
        for name in [UIResponder.keyboardWillChangeFrameNotification, UIResponder.keyboardDidChangeFrameNotification, UIResponder.keyboardWillHideNotification] {
            NotificationCenter.default.addObserver(self, selector: #selector(keyboard(_:)), name: name, object: nil)
        }
    }

    @objc private func keyboard(_ note: Notification) {
        guard let window, let frame = note.userInfo?[UIResponder.keyboardFrameEndUserInfoKey] as? CGRect else { return }
        let top = window.convert(frame, from: window.screen.coordinateSpace).minY - convert(bounds.origin, to: window).y
        let hidden = note.name == UIResponder.keyboardWillHideNotification || top > window.bounds.height - 40
        evaluateJavaScript("window.nimboKey && nimboKey(\(hidden ? 0 : Double(top)))")
    }

    // The chat makes its own room for the keyboard, so iOS must not slide it up as well
    func scrollViewDidScroll(_ scrollView: UIScrollView) {
        if !keyBar, scrollView.contentOffset.y != 0 { scrollView.contentOffset.y = 0 }
    }
}

struct WebView: UIViewRepresentable {
    let model: WebModel
    func makeUIView(context: Context) -> WKWebView {
        model.load()
        model.startShop()
        return model.view
    }
    func updateUIView(_ view: WKWebView, context: Context) {}
}
