import Foundation

/// A clock time the way Nimbo writes it everywhere: 17:55, with its day when that isn't soon.
func clock(_ date: Date, _ lang: String, now: Date = .now) -> String {
    let f = DateFormatter()
    f.locale = Locale(identifier: "en_GB")
    f.dateFormat = "HH:mm"
    let time = f.string(from: date)
    if Calendar.current.isDate(date, inSameDayAs: now) || date.timeIntervalSince(now) < 14 * 3600 { return time }
    f.locale = Locale(identifier: lang == "ar" ? "ar@numbers=latn" : lang)
    f.dateFormat = "EEE"
    return f.string(from: date) + " " + time
}

#if os(iOS)
import ActivityKit
import UserNotifications

/// What the top of the iPhone and the Lock Screen show while Nimbo is closed.
struct NimboLive: ActivityAttributes {
    struct ContentState: Codable, Hashable {
        var puffs: Int
        var up: Bool?        // more than yesterday by this time. nil: nothing to compare with
        var last: Date?
        var next: Date
        var day: Date        // when today ends
        var days: [Int]      // the last 7 days, today at the end
        var added: Int       // just added here, "Undo" shows
        var right: String    // n: puffs, t: time left, g: a small graph
        var lang: String
        var txt: [String: String]
    }
}

/// Puffs added one after the other on the Live Activity. For a few seconds they can be taken back together
struct Batch: Codable {
    static let stays = 5.0
    var ids: [String]
    var puffs: Int
    var until: Double
}

enum Live {
    static var on: Bool {
        get { Store.box?.bool(forKey: "live") ?? false }
        set { Store.box?.set(newValue, forKey: "live") }
    }
    static var right: String {
        get { Store.box?.string(forKey: "liveRight") ?? "n" }
        set { Store.box?.set(newValue, forKey: "liveRight") }
    }
    static var batch: Batch? {
        get {
            let b: Batch? = Store.read("batch")
            return b.flatMap { $0.until > Date.now.timeIntervalSince1970 ? $0 : nil }
        }
        set { if let newValue { Store.write("batch", newValue) } else { Store.box?.removeObject(forKey: "batch") } }
    }

    static func state(_ now: Date = .now) -> NimboLive.ContentState? {
        guard let s = Store.snap else { return nil }
        let st = Status(s, logs: Store.logs, undone: Store.undone, latest: Store.latest, now: now)
        guard st.quit == nil else { return nil }
        let ms = now.timeIntervalSince1970 * 1000, rolled = ms >= s.day
        var day = s.day
        while day <= ms { day += 864e5 }
        let before = (s.yd ?? []).reduce(0.0) { $1.count == 2 && $1[0] <= ms ? $0 + $1[1] : $0 }
        var days = s.v6 ?? []
        if rolled { days = Array(days.dropFirst()) + [s.pn ?? 0] }
        let keys = ["until", "left", "ptd", "undo", "open", "add"]
        var txt = s.txt.filter { keys.contains($0.key) }
        let added = batch?.puffs ?? 0
        if added > 0 { txt["added"] = s.added.flatMap { added <= $0.count ? $0[added - 1] : nil } ?? "+\(added)" }
        return .init(puffs: st.puffs, up: rolled || s.yd == nil ? nil : Double(st.puffs) > before, last: st.last, next: st.next,
                     day: Date(timeIntervalSince1970: day / 1000), days: days + [st.puffs], added: added, right: right, lang: s.lang, txt: txt)
    }

    private static let line = OneByOne()

    /// Brings the Live Activity up to date, starts it, or takes it away. `fresh`: Nimbo is on screen, so it can start a new one.
    /// iOS lets one run for 8 hours, so an older one is replaced when Nimbo opens
    static func sync(fresh: Bool = false) async {
        await line.run { await draw(fresh: fresh) }
    }

    private static func draw(fresh: Bool) async {
        let all = Activity<NimboLive>.activities
        guard on, ActivityAuthorizationInfo().areActivitiesEnabled, let state = state() else {
            for a in all { await a.end(nil, dismissalPolicy: .immediate) }
            if !on { Store.box?.set(false, forKey: "liveUp") }
            return
        }
        let now = Date.now
        // iOS draws it again at this moment, even while Nimbo is closed
        let turns = [batch.map { Date(timeIntervalSince1970: $0.until) }, state.next, state.day].compactMap { $0 }.filter { $0 > now }
        let content = ActivityContent(state: state, staleDate: turns.min(), relevanceScore: 50)
        let running = all.filter { $0.activityState == .active || $0.activityState == .stale }
        let born = Store.box?.double(forKey: "liveBorn") ?? 0, age = now.timeIntervalSince1970 - born
        if let first = running.first, !(fresh && age > 2 * 3600) {
            // nothing new: leave it alone, so it doesn't blink
            if first.activityState == .stale || first.content.state != state || first.content.staleDate != content.staleDate { await first.update(content) }
            for a in all where a.id != first.id { await a.end(nil, dismissalPolicy: .immediate) }
            return
        }
        if (try? Activity.request(attributes: NimboLive(), content: content)) != nil {
            Store.box?.set(now.timeIntervalSince1970, forKey: "liveBorn")
            // it was there before and had gone: swiped away, or ended by iOS
            if running.isEmpty, Store.box?.bool(forKey: "liveUp") == true { Store.box?.set(true, forKey: "liveBack") }
            Store.box?.set(true, forKey: "liveUp")
            for a in all { await a.end(nil, dismissalPolicy: .immediate) }
        } else {
            await running.first?.update(content)
        }
    }

    /// For Nimbo's page: does iOS allow it, is it there, and did it just come back
    static func report() -> [String: Any] {
        let back = Store.box?.bool(forKey: "liveBack") ?? false
        Store.box?.set(false, forKey: "liveBack")
        return ["allowed": ActivityAuthorizationInfo().areActivitiesEnabled, "back": back,
                "up": Activity<NimboLive>.activities.contains { $0.activityState == .active || $0.activityState == .stale }]
    }

    /// The plus on the Live Activity
    static func add() async {
        Store.gate.withLock {
            let log = Store.add()
            var b = batch ?? Batch(ids: [], puffs: 0, until: 0)
            b.ids.append(log.id)
            b.puffs += log.puffs
            b.until = Date.now.timeIntervalSince1970 + Batch.stays
            batch = b
        }
        await logged()
    }

    static func undo() async {
        Store.gate.withLock {
            if let b = batch { Store.undo(b.ids) }
            batch = nil
        }
        await logged()
    }
}

/// Updates never overtake each other, so the number can't jump back
private actor OneByOne {
    private var tail: Task<Void, Never>?
    func run(_ job: @escaping @Sendable () async -> Void) async {
        let before = tail
        let mine = Task { await before?.value; await job() }
        tail = mine
        await mine.value
    }
}

/// Everything that can wait until the last tap: the widgets, the alert, the watch, and the end of "Undo"
enum Rest {
    private static let lock = NSLock()
    nonisolated(unsafe) private static var turn = 0
    private static func isLast(_ mine: Int) -> Bool { lock.withLock { turn == mine } }

    static func soon() {
        let mine = lock.withLock { () -> Int in turn += 1; return turn }
        ProcessInfo.processInfo.performExpiringActivity(withReason: "after a tap") { over in
            guard !over else { return }
            let done = DispatchSemaphore(value: 0)
            Task {
                try? await Task.sleep(for: .seconds(0.8))
                if isLast(mine) {
                    Store.refresh()
                    await WaitAlert.move()
                    await Store.tell?()
                    // once "Undo" has gone, the wait shows again
                    if let b = Live.batch {
                        try? await Task.sleep(for: .seconds(max(0, b.until - Date.now.timeIntervalSince1970) + 0.2))
                        if isLast(mine) { await Live.sync() }
                    }
                }
                done.signal()
            }
            _ = done.wait(timeout: .now() + 9)
        }
    }
}

/// "You reached your wait" was planned before the latest log, so it moves with it
enum WaitAlert {
    static func move() async {
        let center = UNUserNotificationCenter.current(), words = Store.box?.stringArray(forKey: "winText") ?? []
        center.removePendingNotificationRequests(withIdentifiers: ["win", "rec"])
        guard words.count == 2, let s = Store.snap else { return }
        let st = Status(s, logs: Store.logs, undone: Store.undone, latest: Store.latest, now: .now), wait = st.next.timeIntervalSinceNow
        guard st.quit == nil, st.last != nil, wait > 5 else { return }
        let content = UNMutableNotificationContent()
        content.title = words[0]
        content.body = words[1]
        content.sound = .default
        try? await center.add(UNNotificationRequest(identifier: "win", content: content, trigger: UNTimeIntervalNotificationTrigger(timeInterval: wait, repeats: false)))
    }
}
#endif

/// Everything that has to hear about a new log or an undo. First what the finger is on, the rest right after the last tap
func logged() async {
    #if os(iOS)
    await Live.sync()
    Rest.soon()
    #else
    Store.refresh()
    #endif
}
