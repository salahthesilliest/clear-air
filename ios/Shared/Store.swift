import Foundation
import WidgetKit

/// What Nimbo last told the phone, kept in a place that the app and its widgets share.
struct Snap: Codable {
    var last: Double      // last session, in ms (0 = none)
    var next: Double      // when the next window opens
    var gap: Double       // the wait between sessions
    var n: Int            // sessions today
    var limit: Int
    var puffs: Int        // usual puffs in one session
    var day: Double       // when this person's day ends
    var quit: Double      // vape-free since (0 = not quit)
    var sleep: [[Double]] // the coming nights
    var txt: [String: String]
    var lang: String
    // added later, so older snapshots still open
    var pn: Int?          // puffs today
    var sp: Int?          // puffs in the latest session
    var mg: Double?       // nicotine today
    var mgp: Double?      // nicotine in one puff
    var puff: [String]?   // "1 puff", "2 puffs"… in the person's language
    var us: Int?          // how many puffs this person usually takes in one session
    var wk: [Int]?        // puffs a day, the last seven days
    var cats: [[String]]? // what can be going on: Nimbo's own name, then the words to show
    var yd: [[Double]]?   // yesterday's logs, one day later: when, how many puffs
    var v6: [Int]?        // puffs on the 6 days before today
    var added: [String]?  // "1 puff added", "2 puffs added"…

    /// What the session button adds
    var usual: Int { max(1, us ?? 5) }

    func puffs(_ n: Int) -> String {
        if n < 1 { return txt["none"] ?? "No puffs today" }
        if let puff, n <= puff.count { return puff[n - 1] }
        return n == 1 ? "1 puff" : "\(n) puffs"
    }
}

struct QuickLog: Codable, Identifiable {
    var id: String
    var t: Double
    var puffs: Int
    // only for a session logged on the watch
    var mood: Int?        // 0 awful … 4 great
    var trig: [String]?   // Nimbo's own names for what was going on
    var full: Bool?       // a whole session, not a puff here and there
}

/// The long watch widget is full of blue and waits for the second touch
struct Ask: Codable {
    static let stays = 6.0
    var t: Double
    var whole: Bool
}

/// Puffs that follow each other on the widget: they are counted together
struct Stream: Codable {
    static let stays = 7.0
    var t: Double
    var n: Int
}

enum Store {
    static var stream: Stream? {
        get { read("stream") }
        set { if let newValue { write("stream", newValue) } else { box?.removeObject(forKey: "stream") } }
    }
    /// The other widgets wait until the last tap, so nothing slows down the next one
    static var others: Bool {
        get { box?.bool(forKey: "others") ?? false }
        set { box?.set(newValue, forKey: "others") }
    }
    /// Set by the watch app: sends what a widget just logged to the iPhone
    /// Set by both apps: tells the other device what a widget just logged
    nonisolated(unsafe) static var tell: (@Sendable () async -> Void)?
    static var ask: Ask? {
        get { read("ask") }
        set { if let newValue { write("ask", newValue) } else { box?.removeObject(forKey: "ask") } }
    }
    static let group = "group.com.salahbougrine.nimbo"
    /// Opened once: opening it again for every read slows down a tap
    nonisolated(unsafe) static let box = UserDefaults(suiteName: group)
    /// Quick taps can arrive together, so each one waits until the one before it is written down
    static let gate = NSRecursiveLock()
    static var folder: URL? { FileManager.default.containerURL(forSecurityApplicationGroupIdentifier: group) }

    static func read<T: Decodable>(_ key: String) -> T? {
        box?.data(forKey: key).flatMap { try? JSONDecoder().decode(T.self, from: $0) }
    }
    static func write<T: Encodable>(_ key: String, _ value: T) {
        box?.set(try? JSONEncoder().encode(value), forKey: key)
    }

    static var snap: Snap? {
        #if targetEnvironment(simulator) && os(watchOS)
        // no iPhone next to the simulator: sample numbers, so every widget has something to show
        if box?.data(forKey: "snap") == nil { write("snap", Moment.sample.snap) }
        #endif
        return read("snap")
    }
    /// Puffs tapped on a widget, waiting for Nimbo to open and pick them up
    static var logs: [QuickLog] {
        get { read("logs") ?? [] }
        set { write("logs", newValue) }
    }
    /// Taken back from a widget after Nimbo had already picked them up
    static var undone: [String] {
        get { read("undone") ?? [] }
        set { write("undone", newValue) }
    }
    /// Every log Nimbo hasn't counted yet. On the watch that includes what the iPhone is still holding
    static var all: [QuickLog] {
        #if os(watchOS)
        let phone: [QuickLog] = read("phone") ?? [], gone = Set(undone), mine = logs
        return (phone.filter { p in !mine.contains { $0.id == p.id } } + mine).filter { !gone.contains($0.id) }
        #else
        return logs
        #endif
    }
    /// Ids that Nimbo has already counted, so the watch can stop showing its own copy
    static var took: [String] {
        get { read("took") ?? [] }
        set { write("took", Array(newValue.suffix(200))) }
    }
    /// Where Nimbo should go when it opens: log, crave or icons
    static var go: String {
        get { box?.string(forKey: "go") ?? "" }
        set { box?.set(newValue, forKey: "go") }
    }
    /// The last one logged from a widget, so it can be undone
    static var latest: QuickLog? {
        get { read("latest") }
        set {
            if let newValue { write("latest", newValue) } else { box?.removeObject(forKey: "latest") }
        }
    }

    @discardableResult static func add(_ puffs: Int = 1, mood: Int? = nil, trig: [String]? = nil, full: Bool? = nil, now: Date = .now) -> QuickLog {
        let t = now.timeIntervalSince1970 * 1000
        let log = QuickLog(id: "w" + UUID().uuidString.lowercased().prefix(12), t: t, puffs: max(1, min(200, puffs)), mood: mood, trig: trig, full: full)
        gate.withLock {
            logs.append(log)
            latest = log
        }
        return log
    }

    /// The same session with its details: the first note is taken back and a fuller one takes its place
    static func swap(_ old: QuickLog, puffs: Int, mood: Int?, trig: [String]?) {
        logs.removeAll { $0.id == old.id }
        undone = Array((undone.filter { $0 != old.id } + [old.id]).suffix(50))
        add(puffs, mood: mood, trig: trig, full: true, now: Date(timeIntervalSince1970: old.t / 1000))
    }

    static func undo() {
        gate.lock()
        defer { gate.unlock() }
        guard let latest else { return }
        let waiting = logs.contains { $0.id == latest.id }
        logs.removeAll { $0.id == latest.id }
        #if os(watchOS)
        // the iPhone may already have it, so it always hears about an undo
        undone = Array((undone + [latest.id]).suffix(50))
        _ = waiting
        #else
        if !waiting { undone.append(latest.id) }
        #endif
        // the tap before it can be taken back next
        self.latest = logs.last
    }

    /// Takes several back at once
    static func undo(_ ids: [String]) {
        gate.lock()
        defer { gate.unlock() }
        let waiting = Set(logs.map(\.id))
        logs.removeAll { ids.contains($0.id) }
        undone = Array((undone + ids.filter { !waiting.contains($0) }).suffix(50))
        latest = logs.last
    }

    static func refresh() {
        WidgetCenter.shared.reloadAllTimelines()
    }
}

/// How things stand at one moment: the last snapshot plus anything logged from a widget since.
struct Status {
    var last: Date?
    var next: Date
    var gap: Double
    var n: Int
    var limit: Int
    var puffs: Int        // today
    var session: Int      // in the latest session
    var nicotine: Double?
    var quit: Date?
    var undo: Date?       // "Undo" shows until then

    var over: Bool { n > limit }
    func isOpen(_ now: Date) -> Bool { now >= next }
    func progress(_ now: Date) -> Double {
        guard let last, next > last else { return 1 }
        return min(1, max(0, now.timeIntervalSince(last) / next.timeIntervalSince(last)))
    }

    init(_ s: Snap, logs: [QuickLog], undone: [String], latest: QuickLog?, now: Date) {
        let ms = now.timeIntervalSince1970 * 1000, day = 864e5
        var last = s.last, next = s.next, n = s.n, end = s.day
        var puffs = s.pn ?? 0, session = s.sp ?? 0, mg = s.mg ?? 0
        func roll(_ t: Double) { while t >= end { end += day; n = 0; puffs = 0; mg = 0 } }
        for log in logs.sorted(by: { $0.t < $1.t }) where log.t <= ms && log.t > s.last - day {
            roll(log.t)
            // within 15 minutes it is the same session
            if last == 0 || log.t - last > 15 * 6e4 { n += 1; session = log.puffs } else { session += log.puffs }
            puffs += log.puffs
            mg += Double(log.puffs) * (s.mgp ?? 0)
            if log.t > last {
                last = log.t
                next = Status.awake(from: last, s.gap, s.sleep)
                if n >= s.limit, let wake = s.sleep.map({ $0[1] }).first(where: { $0 > last }) { next = max(next, wake) }
            }
        }
        roll(ms)
        self.last = last > 0 ? Date(timeIntervalSince1970: last / 1000) : nil
        self.next = Date(timeIntervalSince1970: next / 1000)
        self.gap = s.gap
        self.n = n
        limit = s.limit
        self.puffs = puffs
        self.session = session
        nicotine = (s.mgp ?? 0) > 0 ? mg : nil
        quit = s.quit > 0 && logs.isEmpty ? Date(timeIntervalSince1970: s.quit / 1000) : nil
        undo = latest.flatMap { undone.contains($0.id) || ms - $0.t > 2 * 6e4 ? nil : Date(timeIntervalSince1970: $0.t / 1000 + 120) }
    }

    /// Adds waiting time that skips the nights
    static func awake(from: Double, _ wait: Double, _ nights: [[Double]]) -> Double {
        var t = from, left = wait
        for night in nights where night.count == 2 && night[1] > t {
            if t < night[0] {
                if t + left <= night[0] { return t + left }
                left -= night[0] - t
            }
            t = night[1]
        }
        return t + left
    }
}
