import Foundation
import AppIntents
import WatchConnectivity
import WatchKit

/// Sends what was logged here to the iPhone, and receives its numbers and Nimbo's looks.
final class WatchLink: NSObject, WCSessionDelegate {
    static let shared = WatchLink()
    var changed: (() -> Void)?
    private var session: WCSession { .default }

    func start() {
        session.delegate = self
        session.activate()
    }

    /// Everything the iPhone hasn't confirmed yet. Sending it twice is harmless, it counts each one once
    private var mine: [String: Any] {
        ["logs": (try? JSONEncoder().encode(Store.logs)) ?? Data(), "undone": Store.undone]
    }

    /// Straight to the iPhone when it is close, and in the queue as well when there is something to keep safe
    func send() {
        guard session.activationState == .activated else { return }
        if !Store.logs.isEmpty || !Store.undone.isEmpty {
            session.outstandingUserInfoTransfers.forEach { $0.cancel() }
            session.transferUserInfo(mine)
        }
        ask()
    }

    /// From a widget or in the background: send, and leave a moment for it to go
    @MainActor static func settle() async {
        shared.send()
        shared.changed?()
        try? await Task.sleep(for: .seconds(1.5))
    }
    /// The system lets Nimbo look again in a quarter of an hour
    @MainActor static func later() {
        WKApplication.shared().scheduleBackgroundRefresh(withPreferredDate: .now.addingTimeInterval(900), userInfo: "send" as NSString) { _ in }
    }

    private func ask() {
        guard session.isReachable else { return }
        var words = mine
        if Store.folder.map({ !FileManager.default.fileExists(atPath: $0.appendingPathComponent("wave.png").path) }) ?? false { words["looks"] = 1 }
        session.sendMessage(words, replyHandler: { news in DispatchQueue.main.async { self.take(news) } }, errorHandler: { _ in })
    }

    private func take(_ news: [String: Any]) {
        guard let snap = news["snap"] as? Data, (try? JSONDecoder().decode(Snap.self, from: snap)) != nil else { return }
        // the same numbers can come by two roads: older ones never replace newer ones
        let at = news["at"] as? Double ?? 0
        if at > 0, let box = Store.box {
            if at < box.double(forKey: "at") { return }
            box.set(at, forKey: "at")
        }
        let phone = (news["logs"] as? Data).flatMap { try? JSONDecoder().decode([QuickLog].self, from: $0) } ?? []
        let known = Set(news["took"] as? [String] ?? []).union(phone.map(\.id))
        Store.box?.set(snap, forKey: "snap")
        Store.write("phone", phone)
        Store.logs.removeAll { known.contains($0.id) }
        Store.refresh()
        changed?()
    }

    func session(_ session: WCSession, activationDidCompleteWith activationState: WCSessionActivationState, error: Error?) {
        let last = session.receivedApplicationContext
        DispatchQueue.main.async {
            if !last.isEmpty { self.take(last) }
            self.send()
        }
    }
    func sessionReachabilityDidChange(_ session: WCSession) { DispatchQueue.main.async { self.ask() } }
    func session(_ session: WCSession, didReceiveApplicationContext news: [String: Any]) { DispatchQueue.main.async { self.take(news) } }
    func session(_ session: WCSession, didReceiveUserInfo news: [String: Any] = [:]) { DispatchQueue.main.async { self.take(news) } }
    func session(_ session: WCSession, didReceiveMessage news: [String: Any]) { DispatchQueue.main.async { self.take(news) } }
    func session(_ session: WCSession, didReceive file: WCSessionFile) {
        // the file is gone as soon as this returns, so it is kept right here
        guard let name = file.metadata?["mood"] as? String, ["happy.png", "wave.png", "cheer.png", "breathe.png"].contains(name),
              let to = Store.folder?.appendingPathComponent(name), let data = try? Data(contentsOf: file.fileURL) else { return }
        try? data.write(to: to, options: .atomic)
        DispatchQueue.main.async { Store.refresh(); self.changed?() }
    }
}

/// Lets the system run these inside Nimbo instead of in the widget, so the iPhone hears about it at once
extension ConfirmLog: ForegroundContinuableIntent {}
extension TakeBack: ForegroundContinuableIntent {}
