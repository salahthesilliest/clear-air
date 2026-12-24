import AppIntents

/// The plus: adds one puff without opening Nimbo.
struct AddPuff: AppIntent {
    static let title: LocalizedStringResource = "Add a puff"
    static let description = IntentDescription("Adds one puff to Nimbo without opening it.")
    static let openAppWhenRun = false
    static var authenticationPolicy: IntentAuthenticationPolicy { .alwaysAllowed }

    func perform() async throws -> some IntentResult {
        Store.add()
        Store.refresh()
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
        Store.refresh()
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
        Store.refresh()
        return .result()
    }
}

struct UndoPuff: AppIntent {
    static let title: LocalizedStringResource = "Undo the last puff"
    static let openAppWhenRun = false
    static let isDiscoverable = false

    func perform() async throws -> some IntentResult {
        Store.undo()
        Store.refresh()
        return .result()
    }
}
