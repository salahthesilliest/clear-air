import Foundation
import WatchConnectivity

/// Keeps the Apple Watch up to date, and takes in what was logged on it.
/// When both are awake and close, everything goes straight across. The slower, safer ways are always used as well.
final class PhoneLink: NSObject, WCSessionDelegate {
    static let shared = PhoneLink()
    private var session: WCSession { .default }
    private var ready: Bool { WCSession.isSupported() && session.activationState == .activated && session.isPaired && session.isWatchAppInstalled }
    private var face = ""

    func start() {
        guard WCSession.isSupported() else { return }
        session.delegate = self
        session.activate()
    }

    /// The latest numbers, what is still waiting to be counted, and what has been counted
    private var news: [String: Any]? {
        guard let snap = Store.box?.data(forKey: "snap"), let logs = try? JSONEncoder().encode(Store.logs) else { return nil }
        return ["snap": snap, "logs": logs, "took": Store.took, "at": Date.now.timeIntervalSince1970]
    }

    func send() {
        guard ready, let news else { return }
        try? session.updateApplicationContext(news)
        if session.isReachable { session.sendMessage(news, replyHandler: nil) }
        // wakes the watch face, a limited number of times a day, so only when its numbers changed
        guard let snap = Store.snap else { return }
        let now = "\(snap.last) \(snap.next) \(snap.n) \(snap.limit) \(snap.pn ?? 0) \(snap.quit) \(Store.logs.count)"
        if now != face, session.isComplicationEnabled, session.remainingComplicationUserInfoTransfers > 0 {
            face = now
            session.transferCurrentComplicationUserInfo(news)
        }
    }

    /// Nimbo in what it wears today
    func send(picture file: URL) {
        guard ready else { return }
        session.outstandingFileTransfers.filter { $0.file.metadata?["mood"] as? String == file.lastPathComponent }.forEach { $0.cancel() }
        session.transferFile(file, metadata: ["mood": file.lastPathComponent])
    }

    private func pictures() {
        for mood in ["happy", "wave", "cheer", "breathe"] {
            if let file = Store.folder?.appendingPathComponent(mood + ".png"), FileManager.default.fileExists(atPath: file.path) { send(picture: file) }
        }
    }

    /// Logs and undos from the watch. The same one can arrive twice, so each id only counts once
    private func take(_ info: [String: Any]) {
        let new = (info["logs"] as? Data).flatMap { try? JSONDecoder().decode([QuickLog].self, from: $0) } ?? []
        let undo = info["undone"] as? [String] ?? []
        guard !new.isEmpty || !undo.isEmpty else { return }
        var logs = Store.logs, took = Store.took, undone = Store.undone
        var heard: [String] = Store.read("heard") ?? []
        for log in new where !took.contains(log.id) && !logs.contains(where: { $0.id == log.id }) { logs.append(log) }
        for id in undo where !heard.contains(id) {
            heard.append(id)
            if logs.contains(where: { $0.id == id }) { logs.removeAll { $0.id == id }; took.append(id) } else { undone.append(id) }
        }
        Store.logs = logs
        Store.took = took
        Store.undone = undone
        Store.write("heard", Array(heard.suffix(100)))
        Store.refresh()
        NotificationCenter.default.post(name: .nimboMenu, object: nil)
    }

    // MARK: WCSessionDelegate

    func session(_ session: WCSession, activationDidCompleteWith activationState: WCSessionActivationState, error: Error?) {
        DispatchQueue.main.async { self.send() }
    }
    func sessionWatchStateDidChange(_ session: WCSession) { DispatchQueue.main.async { self.send(); self.pictures() } }
    func sessionReachabilityDidChange(_ session: WCSession) { DispatchQueue.main.async { if session.isReachable { self.send() } } }
    func sessionDidBecomeInactive(_ session: WCSession) {}
    func sessionDidDeactivate(_ session: WCSession) { session.activate() }
    func session(_ session: WCSession, didReceiveUserInfo userInfo: [String: Any] = [:]) { DispatchQueue.main.async { self.take(userInfo); self.send() } }
    func session(_ session: WCSession, didReceiveMessage message: [String: Any]) { DispatchQueue.main.async { self.take(message); self.send() } }
    /// The watch says what it has and gets the latest numbers back at once, even while Nimbo is closed on the iPhone
    func session(_ session: WCSession, didReceiveMessage message: [String: Any], replyHandler: @escaping ([String: Any]) -> Void) {
        DispatchQueue.main.async {
            self.take(message)
            replyHandler(self.news ?? [:])
            if message["looks"] != nil { self.pictures() }
        }
    }
}
