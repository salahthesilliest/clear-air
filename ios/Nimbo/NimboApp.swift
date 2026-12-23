import SwiftUI
import UserNotifications

@main
struct NimboApp: App {
    @UIApplicationDelegateAdaptor(AppDelegate.self) private var delegate
    @StateObject private var web = WebModel()

    var body: some Scene {
        WindowGroup {
            RootView(web: web)
                .onOpenURL { web.askToOpen($0) }
        }
    }
}

final class AppDelegate: NSObject, UIApplicationDelegate, UNUserNotificationCenterDelegate {
    func application(_ application: UIApplication, didFinishLaunchingWithOptions options: [UIApplication.LaunchOptionsKey: Any]? = nil) -> Bool {
        UNUserNotificationCenter.current().delegate = self
        return true
    }

    // A reminder that arrives while Nimbo is open still shows
    func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification) async -> UNNotificationPresentationOptions {
        [.banner, .sound]
    }
}

struct RootView: View {
    @ObservedObject var web: WebModel

    var body: some View {
        ZStack {
            Color("Launch").ignoresSafeArea()
            WebView(model: web).ignoresSafeArea()
                .opacity(web.state == .ready ? 1 : 0)
            if web.state != .ready {
                VStack(spacing: 18) {
                    Image("Cloud")
                    if web.state == .offline {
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
        .animation(.easeOut(duration: 0.25), value: web.state)
        .preferredColorScheme(web.scheme)
        .alert("Open this log?", isPresented: $web.asking) {
            Button("Open it") { web.openLog() }
            Button("Cancel", role: .cancel) {}
        } message: {
            Text("Nimbo will show the log from this private link on this iPhone, in place of the one here now.")
        }
    }
}
