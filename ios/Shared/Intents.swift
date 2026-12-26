import AppIntents

/// The plus: adds one puff without opening Nimbo.
struct AddPuff: AppIntent {
    static let title: LocalizedStringResource = "Add a puff"
    static let description = IntentDescription("Adds one puff to Nimbo without opening it.")
    static let openAppWhenRun = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        Store.add()
        await logged()
        return .result()
    }
}

/// The bigger buttons: two or three puffs at once.
struct AddPuffs: AppIntent {
    static let title: LocalizedStringResource = "Add puffs"
    static let openAppWhenRun = false
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    @Parameter(title: "Puffs") var count: Int

    init() { count = 1 }
    init(_ n: Int) { count = n }

    func perform() async throws -> some IntentResult {
        Store.add(count)
        await logged()
        return .result()
    }
}

/// A whole session, with the number of puffs this person usually takes.
struct LogSession: AppIntent {
    static let title: LocalizedStringResource = "Log a session"
    static let description = IntentDescription("Logs your usual session without opening Nimbo.")
    static let openAppWhenRun = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        Store.add(Store.snap?.usual ?? 5)
        await logged()
        return .result()
    }
}

struct UndoPuff: AppIntent {
    static let title: LocalizedStringResource = "Undo the last puff"
    static let openAppWhenRun = false
    static let isDiscoverable = false

    func perform() async throws -> some IntentResult {
        Store.undo()
        await logged()
        return .result()
    }
}

#if os(iOS)
/// The plus on the Live Activity
struct LivePuff: LiveActivityIntent {
    static let title: LocalizedStringResource = "Add a puff"
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        await Live.add()
        return .result()
    }
}

struct LiveUndo: LiveActivityIntent {
    static let title: LocalizedStringResource = "Undo the last puff"
    static let isDiscoverable = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        await Live.undo()
        return .result()
    }
}

// These run inside the app and not inside the widget, so a tap anywhere also reaches the Live Activity
extension AddPuff: LiveActivityIntent {}
extension AddPuffs: LiveActivityIntent {}
extension LogSession: LiveActivityIntent {}
extension UndoPuff: LiveActivityIntent {}
#endif
