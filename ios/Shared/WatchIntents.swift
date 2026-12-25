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

/// A widget can't feel a held finger, so "Session" opens Nimbo right on the screen you hold
struct HoldSession: AppIntent {
    static let title: LocalizedStringResource = "Hold to log a session"
    static let openAppWhenRun = true
    static let isDiscoverable = false

    @MainActor func perform() async throws -> some IntentResult {
        Store.go = "adds"
        Store.open?("adds")
        return .result()
    }
}

/// The second touch
struct ConfirmLog: AppIntent {
    static let title: LocalizedStringResource = "Log it"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        Ask.touch(whole: Store.ask?.whole ?? false)
        await Store.tell?()
        return .result()
    }
}

struct TakeBack: AppIntent {
    static let title: LocalizedStringResource = "Undo the last puff"
    static let openAppWhenRun = false
    static let isDiscoverable = false

    func perform() async throws -> some IntentResult {
        Store.undo()
        Store.refresh()
        await Store.tell?()
        return .result()
    }
}

extension Ask {
    /// The first touch asks. One more touch while the question is still fresh logs
    static func touch(whole: Bool) {
        guard let ask = Store.ask, ask.whole == whole, Date.now.timeIntervalSince1970 - ask.t < Ask.stays + 3 else {
            Store.ask = Ask(t: Date.now.timeIntervalSince1970, whole: whole)
            return
        }
        Store.ask = nil
        if whole { Store.add(Store.snap?.usual ?? 5, full: true) } else { Store.add(1) }
        Store.refresh()
    }
}
