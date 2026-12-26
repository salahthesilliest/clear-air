import Foundation
import HealthKit

/// When someone slept, from Apple Health. Only read, only for the page on this phone, never sent anywhere.
enum Nights {
    private static let store = HKHealthStore()

    /// Pieces of sleep from the last 5 weeks as [start, end] in ms. nil: Health didn't answer, so the page keeps what it has
    static func read(ask: Bool) async -> [[Double]]? {
        guard HKHealthStore.isHealthDataAvailable() else { return nil }
        let kind = HKCategoryType(.sleepAnalysis)
        if ask { do { try await store.requestAuthorization(toShare: [], read: [kind]) } catch { return nil } }
        let from = Date.now.addingTimeInterval(-36 * 86400)
        let query = HKSampleQueryDescriptor(predicates: [.categorySample(type: kind, predicate: HKQuery.predicateForSamples(withStart: from, end: nil))],
                                            sortDescriptors: [SortDescriptor(\.startDate)], limit: 6000)
        guard let all = try? await query.result(for: store) else { return nil }
        let asleep = Set(HKCategoryValueSleepAnalysis.allAsleepValues.map(\.rawValue))
        // phones without a watch only know the time in bed
        let slept = all.filter { asleep.contains($0.value) }, bed = all.filter { $0.value == HKCategoryValueSleepAnalysis.inBed.rawValue }
        return (slept.isEmpty ? bed : slept).map { [$0.startDate.timeIntervalSince1970 * 1000, $0.endDate.timeIntervalSince1970 * 1000] }
    }
}
