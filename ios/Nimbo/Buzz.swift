import CoreHaptics
import UIKit

/// Plays the vibrations that Nimbo sends. Each one is a list of [when, how strong, how sharp, how long].
@MainActor
final class Buzz {
    private var engine: CHHapticEngine?

    func play(_ notes: [[Double]]) {
        let notes = notes.filter { $0.count >= 3 }.prefix(24)
        // a single knock doesn't need the engine, so it is felt at once
        if notes.count == 1, let note = notes.first, note.count == 3 {
            UIImpactFeedbackGenerator(style: note[2] > 0.6 ? .rigid : .medium).impactOccurred(intensity: note[1])
            return
        }
        guard CHHapticEngine.capabilitiesForHardware().supportsHaptics else { return }
        do {
            if engine == nil {
                let new = try CHHapticEngine()
                new.playsHapticsOnly = true
                new.isAutoShutdownEnabled = true
                engine = new
            }
            let events = notes.map { note in
                let feel = [CHHapticEventParameter(parameterID: .hapticIntensity, value: Float(note[1])),
                            CHHapticEventParameter(parameterID: .hapticSharpness, value: Float(note[2]))]
                return note.count > 3
                    ? CHHapticEvent(eventType: .hapticContinuous, parameters: feel, relativeTime: note[0], duration: note[3])
                    : CHHapticEvent(eventType: .hapticTransient, parameters: feel, relativeTime: note[0])
            }
            try engine?.start()
            try engine?.makePlayer(with: CHHapticPattern(events: events, parameters: [])).start(atTime: CHHapticTimeImmediate)
        } catch {
            engine = nil
            UINotificationFeedbackGenerator().notificationOccurred(.success)
        }
    }
}
