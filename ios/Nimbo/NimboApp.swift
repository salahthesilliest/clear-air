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
                    if now == .active { web.sync(); PhoneLink.shared.send() }
                }
        }
    }
}

final class AppDelegate: NSObject, UIApplicationDelegate, UNUserNotificationCenterDelegate {
    func application(_ application: UIApplication, didFinishLaunchingWithOptions options: [UIApplication.LaunchOptionsKey: Any]? = nil) -> Bool {
        UNUserNotificationCenter.current().delegate = self
        PhoneLink.shared.start()
        return true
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
