import StoreKit
import UIKit

/// Buying Nimbo Plus. The App Store keeps the truth; the page only asks what it says.
@MainActor
final class PlusShop {
    static let year = "com.salahbougrine.nimbo.plus.year"
    static let month = "com.salahbougrine.nimbo.plus.month"
    static let life = "com.salahbougrine.nimbo.plus.life"

    private var products: [String: Product] = [:]
    private var updates: Task<Void, Never>?
    private var wishes: Task<Void, Never>?
    /// Told whenever Plus starts, renews or ends, also when it happens outside the app
    var changed: ([String: Any]?) -> Void = { _ in }

    func start() {
        updates = Task { [weak self] in
            for await result in Transaction.updates {
                if case .verified(let transaction) = result { await transaction.finish() }
                guard let self else { return }
                self.changed(await self.has())
            }
        }
        // someone tapped Nimbo Plus on the App Store page: the purchase carries on here
        wishes = Task { [weak self] in
            for await wish in PurchaseIntent.intents {
                guard let self else { return }
                self.products[wish.product.id] = wish.product
                let scene = UIApplication.shared.connectedScenes.compactMap { $0 as? UIWindowScene }.first
                _ = await self.buy(wish.product.id == Self.month ? "m" : "y", in: scene)
                self.changed(await self.has())
            }
        }
    }

    private func load() async {
        guard products.count < 2 else { return }
        for product in (try? await Product.products(for: [Self.year, Self.month, Self.life])) ?? [] { products[product.id] = product }
        print("Nimbo Plus:", products.keys.sorted())
    }

    func offers() async -> [String: Any] {
        await load()
        var answer: [String: Any] = ["has": await has() as Any? ?? NSNull()]
        guard let year = products[Self.year], let month = products[Self.month] else { return answer }
        answer["y"] = ["p": year.displayPrice, "m": (year.price / 12).formatted(year.priceFormatStyle)]
        answer["m"] = ["p": month.displayPrice]
        let full = month.price * 12
        answer["save"] = full > 0 ? NSDecimalNumber(decimal: (full - year.price) / full * 100).intValue : 0
        if let info = year.subscription { answer["trial"] = info.introductoryOffer?.paymentMode == .freeTrial ? await info.isEligibleForIntroOffer : false }
        return answer
    }

    func buy(_ id: String, in scene: UIWindowScene?) async -> [String: Any] {
        await load()
        guard let product = products[id == "m" ? Self.month : Self.year], let scene else { return ["err": "shop"] }
        do {
            switch try await product.purchase(confirmIn: scene) {
            case .success(let result):
                guard case .verified(let transaction) = result else { return ["err": "shop"] }
                await transaction.finish()
                return ["has": await has() as Any? ?? NSNull()]
            case .pending: return ["err": "wait"]
            default: return ["cancel": true]
            }
        } catch { return ["err": "shop"] }
    }

    func restore() async -> [String: Any] {
        if await has() == nil { try? await AppStore.sync() }
        return ["has": await has() as Any? ?? NSNull()]
    }

    /// k: life, y or m; until: when it ends or renews, in ms; trial: 1 during the free week
    func has() async -> [String: Any]? {
        var best: [String: Any]?
        for await result in Transaction.currentEntitlements {
            guard case .verified(let t) = result, t.revocationDate == nil else { continue }
            if t.productID == Self.life { return ["k": "life"] }
            guard t.productID == Self.year || t.productID == Self.month else { continue }
            best = ["k": t.productID == Self.year ? "y" : "m", "until": (t.expirationDate ?? .distantFuture).timeIntervalSince1970 * 1000,
                    "trial": t.offer?.paymentMode == .freeTrial ? 1 : 0]
        }
        return best
    }
}
