import AppIntents
import Foundation

/// The long watch widget. The first touch only fills it with blue and asks. The second one logs.
/// A widget can't feel a held finger, so this is what keeps a stray touch from adding a puff.
struct AskLog: AppIntent {
    static let title: LocalizedStringResource = "Get ready to log"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    @Parameter(title: "Session") var whole: Bool

    init() { whole = false }
    init(whole: Bool) { self.whole = whole }

    func perform() async throws -> some IntentResult {
        Store.ask = Ask(t: Date.now.timeIntervalSince1970, whole: whole)
        Store.refresh()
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
        if let ask = Store.ask, ask.whole == whole, Date.now.timeIntervalSince1970 - ask.t < Ask.stays + 3 {
            Store.ask = nil
            if whole { Store.add(Store.snap?.usual ?? 5, full: true) } else { Store.add(1) }
        } else {
            Store.ask = Ask(t: Date.now.timeIntervalSince1970, whole: whole)
        }
        Store.refresh()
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
