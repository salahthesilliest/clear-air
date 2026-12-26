import ImageIO
import SwiftUI
import UIKit
import WidgetKit

/// Shared by the iPhone widgets, the Apple Watch app and its widgets.

// MARK: Time

struct Moment: TimelineEntry {
    var date: Date
    var status: Status?
    var snap: Snap?
    var ask: Ask? = nil // only in the long watch widget
    var full: Int? = nil // puffs just logged, the long watch widget is still blue
    var txt: [String: String] { snap?.txt ?? [:] }
    var lang: String { snap?.lang ?? "en" }
    func say(_ key: String, _ other: String) -> String { txt[key] ?? other }
    func puffs(_ n: Int) -> String { snap?.puffs(n) ?? "\(n) puffs" }
    /// "3 of 8 today"
    var count: String { String(format: say("of", "%1$@ of %2$@ today"), "\(status?.n ?? 0)", "\(status?.limit ?? 0)") }

    /// How things stand right now
    static func current(_ now: Date = .now) -> Moment {
        guard let s = Store.snap else { return Moment(date: now) }
        return Moment(date: now, status: Status(s, logs: Store.all, undone: Store.undone, latest: Store.latest, now: now), snap: s)
    }

    static let sample: Moment = {
        let now = Date.now, ms = now.timeIntervalSince1970 * 1000
        let s = Snap(last: ms - 50 * 6e4, next: ms + 72 * 6e4, gap: 122 * 6e4, n: 3, limit: 8, puffs: 5, day: ms + 6 * 36e5, quit: 0, sleep: [], txt: [:], lang: "en", pn: 21, sp: 4, mg: 2.1, mgp: 0.1, wk: [38, 36, 31, 33, 27, 26, 21])
        return Moment(date: now, status: Status(s, logs: [], undone: [], latest: nil, now: now), snap: s)
    }()
}

struct Clock: TimelineProvider {
    func placeholder(in context: Context) -> Moment { .sample }
    func getSnapshot(in context: Context, completion: @escaping (Moment) -> Void) {
        completion(context.isPreview && Store.snap == nil ? .sample : moments().first!)
    }
    func getTimeline(in context: Context, completion: @escaping (Timeline<Moment>) -> Void) {
        completion(Timeline(entries: moments(), policy: .after(.now.addingTimeInterval(6 * 3600))))
    }

    /// Now, a few steps while the ring fills, the moment the window opens, and the start of a new day
    func moments() -> [Moment] {
        let now = Date.now
        guard let s = Store.snap else { return [Moment(date: now)] }
        let logs = Store.all, undone = Store.undone, latest = Store.latest
        func at(_ d: Date) -> Moment { Moment(date: d, status: Status(s, logs: logs, undone: undone, latest: latest, now: d), snap: s) }
        let first = at(now)
        var dates: Set<Date> = [Date(timeIntervalSince1970: s.day / 1000)]
        if let st = first.status {
            if let undo = st.undo { dates.insert(undo); dates.insert(undo.addingTimeInterval(-100)) } // the tick goes after 20 seconds
            if st.next > now {
                dates.insert(st.next)
                let step = max(120, st.next.timeIntervalSince(now) / 24)
                var d = now.addingTimeInterval(step)
                while d < st.next { dates.insert(d); d.addTimeInterval(step) }
            }
        }
        return [first] + dates.filter { $0 > now }.sorted().map(at)
    }
}

// MARK: Look

extension Color {
    init(_ hex: UInt32) { self.init(red: Double(hex >> 16 & 255) / 255, green: Double(hex >> 8 & 255) / 255, blue: Double(hex & 255) / 255) }
}

struct Look {
    let dark: Bool
    var sky: LinearGradient {
        LinearGradient(colors: dark ? [Color(0x123B4A), Color(0x0F2E33), Color(0x0B1F1C)] : [Color(0x8FCBF1), Color(0xCFE9F8), Color(0xF3F8FA)], startPoint: .top, endPoint: .bottom)
    }
    var text: Color { dark ? Color(0xEAF4F1) : Color(0x0F2B33) }
    var soft: Color { dark ? Color(0xB4CBC6) : Color(0x3E5A64) }
    var track: Color { dark ? .white.opacity(0.16) : Color(0x14465F).opacity(0.14) }
    var green: Color { dark ? Color(0x3DDC97) : Color(0x1FA971) }
    var blue: Color { dark ? Color(0x6FC3FF) : Color(0x2F93E0) }
    var gold: Color { dark ? Color(0xF5C451) : Color(0xF7B92B) }
    var log: Color { Color(0xD8442F) }
    var card: Color { dark ? .white.opacity(0.13) : .white.opacity(0.92) }
}

func title(_ size: CGFloat, _ lang: String) -> Font {
    lang == "ar" ? .system(size: size, weight: .heavy, design: .rounded) : .custom("Unbounded-Bold", fixedSize: size)
}

/// Pictures are read and made small once, not for every frame of an animation
enum Looks {
    private static let kept = NSCache<NSString, UIImage>()
    /// A watch widget stays empty when its pictures are large
    static let widget = Bundle.main.bundlePath.hasSuffix(".appex")
    static let plain: UIImage? = {
        guard let image = UIImage(named: "Nimbo") else { return nil }
        #if os(watchOS)
        let w = widget ? 200.0 : 460.0, size = CGSize(width: w, height: w * image.size.height / image.size.width)
        UIGraphicsBeginImageContextWithOptions(size, false, 1)
        defer { UIGraphicsEndImageContext() }
        image.draw(in: CGRect(origin: .zero, size: size))
        return UIGraphicsGetImageFromCurrentImageContext()
        #else
        return image
        #endif
    }()
    static func picture(_ url: URL?) -> UIImage? {
        guard let url, let at = try? FileManager.default.attributesOfItem(atPath: url.path)[.modificationDate] as? Date else { return nil }
        let key = "\(url.lastPathComponent) \(at.timeIntervalSince1970)" as NSString
        if let image = kept.object(forKey: key) { return image }
        #if os(watchOS)
        let small = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceShouldCacheImmediately: true, kCGImageSourceThumbnailMaxPixelSize: widget ? 200 : 460] as CFDictionary
        guard let source = CGImageSourceCreateWithURL(url as CFURL, nil), let made = CGImageSourceCreateThumbnailAtIndex(source, 0, small) else { return UIImage(contentsOfFile: url.path) }
        let image = UIImage(cgImage: made)
        #else
        guard let image = UIImage(contentsOfFile: url.path) else { return nil }
        #endif
        kept.setObject(image, forKey: key)
        return image
    }
}

/// Nimbo in what it wears today, or the plain cloud until the app has drawn it
struct NimboPicture: View {
    var mood: String
    private var looks: URL? {
        #if DEBUG
        if let test = ProcessInfo.processInfo.environment["LOOKS"] { return URL(fileURLWithPath: test) }
        #endif
        return Store.folder
    }
    var body: some View {
        Group {
            if let image = Looks.picture(looks?.appendingPathComponent(mood + ".png")) {
                Image(uiImage: image).resizable().widgetAccentedRenderingMode(.fullColor)
            } else if let image = Looks.plain {
                Image(uiImage: image).resizable().widgetAccentedRenderingMode(.fullColor)
            }
        }
        .scaledToFit()
        .accessibilityHidden(true)
    }
}
