import AppIntents

/// The plus: logs a session without opening Nimbo.
struct LogSession: AppIntent {
    static let title: LocalizedStringResource = "Log a session"
    static let description = IntentDescription("Adds a session to Nimbo with your usual number of puffs.")
    static let openAppWhenRun = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        Store.add()
        Store.refresh()
        return .result()
    }
}

struct UndoSession: AppIntent {
    static let title: LocalizedStringResource = "Undo the last session"
    static let openAppWhenRun = false
    static let isDiscoverable = false

    func perform() async throws -> some IntentResult {
        Store.undo()
        Store.refresh()
        return .result()
    }
}
