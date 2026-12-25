import AppIntents
import Foundation

/// The long watch widget. The first touch only fills it with blue and asks. The second one logs.
/// A widget can't feel a held finger, so this is what keeps a stray touch from adding a puff.
/// It is a switch, because a switch shows its new state under the finger at once, before anything has been worked out.
struct AskLog: SetValueIntent {
    static let title: LocalizedStringResource = "Get ready to log"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    @Parameter(title: "Session") var whole: Bool
    @Parameter(title: "Ready") var value: Bool

    init() {}
    init(whole: Bool) { self.whole = whole }

    func perform() async throws -> some IntentResult {
        // touched twice before the widget was drawn again: that is the second touch
        if !value, Ask.log(whole) { return .result() }
        Store.ask = Ask(t: Date.now.timeIntervalSince1970, whole: whole)
        return .result()
    }
}

struct ConfirmLog: AppIntent {
    static let title: LocalizedStringResource = "Log it"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    @Parameter(title: "Session") var whole: Bool

    init() { whole = false }
    init(whole: Bool) { self.whole = whole }

    func perform() async throws -> some IntentResult {
        // an old question doesn't count: the widget asks again instead
        if !Ask.log(whole) { Store.ask = Ask(t: Date.now.timeIntervalSince1970, whole: whole) }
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
    /// Logs when the question is still fresh
    static func log(_ whole: Bool) -> Bool {
        guard let ask = Store.ask, ask.whole == whole, Date.now.timeIntervalSince1970 - ask.t < Ask.stays + 3 else { return false }
        Store.ask = nil
        if whole { Store.add(Store.snap?.usual ?? 5, full: true) } else { Store.add(1) }
        Store.refresh()
        return true
    }
}
