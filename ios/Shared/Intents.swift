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
