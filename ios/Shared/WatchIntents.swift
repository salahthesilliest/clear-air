import AppIntents
import Foundation

/// The long watch widget. The first touch only fills it with blue and asks. The second one logs.
/// A widget can't feel a held finger, so this is what keeps a stray touch from adding a puff.
/// The two questions are switches, because a switch shows its new state under the finger at once.
/// Nothing here has a setting of its own: the watch waits forever for one that it can't fill in.
struct AskPuff: SetValueIntent {
    static let title: LocalizedStringResource = "Get ready to add a puff"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    @Parameter(title: "Ready", default: true) var value: Bool

    init() {}

    func perform() async throws -> some IntentResult {
        Ask.touch(whole: false)
        return .result()
    }
}

struct AskSession: AppIntent {
    static let title: LocalizedStringResource = "Get ready to log a session"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        Ask.touch(whole: true)
        return .result()
    }
}

/// The second touch, and every touch after it: one more puff each time, with no waiting in between
struct ConfirmLog: AppIntent {
    static let title: LocalizedStringResource = "Log it"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        if let ask = Store.ask { Ask.touch(whole: ask.whole) } else { Ask.log(1) }
        return .result()
    }
}

struct TakeBack: AppIntent {
    static let title: LocalizedStringResource = "Undo the last puff"
    static let openAppWhenRun = false
    static let isDiscoverable = false

    func perform() async throws -> some IntentResult {
        // of several puffs only the last one goes
        let left = (Store.stream?.n ?? 0) - (Store.latest?.puffs ?? 0)
        Store.undo()
        Store.stream = left > 0 ? Stream(t: Date.now.timeIntervalSince1970, n: left) : nil
        Store.others = true
        await Store.tell?()
        return .result()
    }
}

extension Ask {
    /// The first touch asks. One more touch while the question is still fresh logs
    static func touch(whole: Bool) {
        guard let ask = Store.ask, ask.whole == whole, Date.now.timeIntervalSince1970 - ask.t < Ask.stays + 3 else {
            Store.ask = Ask(t: Date.now.timeIntervalSince1970, whole: whole)
            Store.stream = nil
            return
        }
        Store.ask = nil
        log(whole ? Store.snap?.usual ?? 5 : 1, full: whole ? true : nil)
    }

    static func log(_ puffs: Int, full: Bool? = nil) {
        let now = Date.now.timeIntervalSince1970
        let before = Store.stream.flatMap { now - $0.t < Stream.stays + 3 ? $0.n : nil } ?? 0
        Store.add(puffs, full: full)
        Store.stream = Stream(t: now, n: before + puffs)
        Store.others = true
    }
}
