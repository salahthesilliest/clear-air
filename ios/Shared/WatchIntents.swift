import AppIntents
import Foundation

extension Notification.Name {
    static let nimboHold = Notification.Name("nimboHold")
}

/// The buttons of the long watch widget: they open Nimbo on the screen you hold.
struct HoldPuff: AppIntent {
    static let title: LocalizedStringResource = "Hold to add a puff"
    static let openAppWhenRun = true
    static let isDiscoverable = false
    func perform() async throws -> some IntentResult {
        Store.go = "add1"
        await MainActor.run { NotificationCenter.default.post(name: .nimboHold, object: nil) }
        return .result()
    }
}

struct HoldSession: AppIntent {
    static let title: LocalizedStringResource = "Hold to log a session"
    static let openAppWhenRun = true
    static let isDiscoverable = false
    func perform() async throws -> some IntentResult {
        Store.go = "adds"
        await MainActor.run { NotificationCenter.default.post(name: .nimboHold, object: nil) }
        return .result()
    }
}
