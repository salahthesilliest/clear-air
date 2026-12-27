import SwiftUI
import UserNotifications

@main
struct NimboApp: App {
    @UIApplicationDelegateAdaptor(AppDelegate.self) private var delegate
    @StateObject private var web = WebModel()
    @Environment(\.scenePhase) private var phase

    var body: some Scene {
        WindowGroup {
            RootView(web: web)
                // the craving button on the widget opens nimbo://go/crave
                .onOpenURL { url in
                    guard url.scheme == "nimbo", url.host() == "go" else { return }
                    Store.go = url.lastPathComponent
                    web.sync()
                }
                .onReceive(NotificationCenter.default.publisher(for: .nimboMenu)) { _ in web.sync() }
                .onChange(of: phase) { _, now in
                    if now == .active {
                        web.sync()
                        PhoneLink.shared.send()
                        Task { await Live.sync(fresh: true) }
                    }
                }
        }
    }
}

final class AppDelegate: NSObject, UIApplicationDelegate, UNUserNotificationCenterDelegate {
    func application(_ application: UIApplication, didFinishLaunchingWithOptions options: [UIApplication.LaunchOptionsKey: Any]? = nil) -> Bool {
        UNUserNotificationCenter.current().delegate = self
        PhoneLink.shared.start()
        // a tap on a widget or on the Live Activity runs in here, so the watch hears about it too
        Store.tell = { await MainActor.run { PhoneLink.shared.send() } }
        #if targetEnvironment(simulator)
        if ProcessInfo.processInfo.environment["NIMBO_TAPS"] != nil { Task { await TapTest.run() } }
        #endif
        return true
    }

    // Messages from friends arrive while Nimbo is closed
    func application(_ application: UIApplication, didRegisterForRemoteNotificationsWithDeviceToken token: Data) {
        PushAddress.shared.answer(token.map { String(format: "%02x", $0) }.joined())
    }
    func application(_ application: UIApplication, didFailToRegisterForRemoteNotificationsWithError error: Error) {
        PushAddress.shared.answer(nil)
    }

    // A touch on an alert opens the right page
    func userNotificationCenter(_ center: UNUserNotificationCenter, didReceive response: UNNotificationResponse) async {
        guard let go = response.notification.request.content.userInfo["go"] as? String, !go.isEmpty else { return }
        Store.go = go
        await MainActor.run { NotificationCenter.default.post(name: .nimboMenu, object: nil) }
    }

    // A reminder that arrives while Nimbo is open still shows
    func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification) async -> UNNotificationPresentationOptions {
        [.banner, .sound]
    }

    func application(_ application: UIApplication, configurationForConnecting session: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        if let item = options.shortcutItem { Store.go = item.type }
        let config = UISceneConfiguration(name: nil, sessionRole: session.role)
        config.delegateClass = SceneDelegate.self
        return config
    }
}

/// Asks iOS for the address that messages can be sent to. It only exists after someone allowed notifications
@MainActor
final class PushAddress {
    static let shared = PushAddress()
    private var waiting: [CheckedContinuation<String?, Never>] = []

    func get() async -> [String: Any]? {
        guard await UNUserNotificationCenter.current().notificationSettings().authorizationStatus == .authorized else { return nil }
        let token: String? = await withCheckedContinuation { next in
            waiting.append(next)
            UIApplication.shared.registerForRemoteNotifications()
            Task { try? await Task.sleep(for: .seconds(12)); answer(nil) }
        }
        #if DEBUG
        let real = false
        #else
        let real = true
        #endif
        return token.map { ["token": $0, "real": real] }
    }

    func answer(_ token: String?) {
        let all = waiting
        waiting = []
        for one in all { one.resume(returning: token) }
    }
}

extension Notification.Name {
    static let nimboMenu = Notification.Name("nimboMenu")
}

/// The menu that opens when you hold the app icon, while Nimbo is already running
final class SceneDelegate: NSObject, UIWindowSceneDelegate {
    func windowScene(_ scene: UIWindowScene, performActionFor item: UIApplicationShortcutItem, completionHandler: @escaping (Bool) -> Void) {
        Store.go = item.type
        NotificationCenter.default.post(name: .nimboMenu, object: nil)
        completionHandler(true)
    }
}

struct RootView: View {
    @ObservedObject var web: WebModel
    @State private var seen = false // the opening has been on screen long enough

    var body: some View {
        let ready = web.state == .ready && seen
        ZStack {
            Color("Launch").ignoresSafeArea()
            WebView(model: web).ignoresSafeArea()
                .opacity(ready ? 1 : 0)
            if !ready, web.state != .offline {
                Opening().transition(.opacity)
            }
            if web.state == .offline {
                VStack(spacing: 18) {
                    Image("Cloud")
                    Group {
                        Text("No connection").font(.title2.bold())
                        Text("Nimbo needs the internet the first time you open it.")
                            .multilineTextAlignment(.center)
                        Button("Try again") { web.load() }
                            .buttonStyle(.borderedProminent)
                            .controlSize(.large)
                    }
                }
                .padding(32)
            }
        }
        .animation(.easeOut(duration: 0.35), value: web.state)
        .animation(.easeOut(duration: 0.35), value: seen)
        .task { try? await Task.sleep(for: .seconds(Opening.time)); seen = true }
        .preferredColorScheme(web.scheme)
    }
}

#if targetEnvironment(simulator)
import ActivityKit

/// Only on the simulator: taps the plus of the Live Activity many times, fast, and prints what happened
enum TapTest {
    static func run() async {
        try? await Task.sleep(for: .seconds(6))
        let now = Date.now.timeIntervalSince1970 * 1000
        let words = ["ptd": "puffs today", "until": "Wait until", "left": "%1$@ left", "undo": "Undo"]
        let json: [String: Any] = ["last": now - 36e5, "next": now + 18e5, "gap": 54e5, "n": 4, "limit": 10, "puffs": 24, "day": now + 6e7, "quit": 0, "sleep": [[Double]](),
                                   "txt": words, "lang": "en", "pn": 24, "sp": 6, "us": 6, "v6": [31, 28, 30, 24, 26, 22]]
        Store.box?.set(try? JSONSerialization.data(withJSONObject: json), forKey: "snap")
        Store.logs = []
        Live.batch = nil
        Live.on = true
        await Live.sync(fresh: true)
        print("TAPS live", Activity<NimboLive>.activities.count, "allowed", ActivityAuthorizationInfo().areActivitiesEnabled)
        var ms: [Int] = []
        for _ in 0..<12 {
            let t = Date.now
            _ = try? await LivePuff().perform()
            ms.append(Int(Date.now.timeIntervalSince(t) * 1000))
        }
        print("TAPS one by one ms", ms, "saved", Store.logs.count, "shown", Activity<NimboLive>.activities.first?.content.state.puffs ?? -1)
        let t = Date.now
        await withTaskGroup(of: Void.self) { g in for _ in 0..<20 { g.addTask { _ = try? await LivePuff().perform() } } }
        print("TAPS 20 together ms", Int(Date.now.timeIntervalSince(t) * 1000), "saved", Store.logs.count, "of 32, shown", Activity<NimboLive>.activities.first?.content.state.puffs ?? -1, "of 56")
        try? await Task.sleep(for: .seconds(7))
        print("TAPS after undo time, added", Activity<NimboLive>.activities.first?.content.state.added ?? -1, "of 0, live", Activity<NimboLive>.activities.count)
        _ = try? await LivePuff().perform()
        _ = try? await LiveUndo().perform()
        print("TAPS undo saved", Store.logs.count, "of 32, shown", Activity<NimboLive>.activities.first?.content.state.puffs ?? -1, "of 56")
        for a in Activity<NimboLive>.activities { await a.end(nil, dismissalPolicy: .immediate) }
        try? await Task.sleep(for: .seconds(1))
        await Live.sync(fresh: true)
        print("TAPS removed, then Nimbo opens:", Live.report())
        Live.on = false
        await Live.sync(fresh: true)
        print("TAPS turned off, then Nimbo opens:", Live.report(), "DONE")
    }
}
#endif
