import CoreText
import SwiftUI
import UIKit
import WidgetKit

/// Only for checking: draws the widgets into pictures, and checks the time rules.
@main
struct Draw {
    @MainActor static func main() {
        let env = ProcessInfo.processInfo.environment, out = URL(fileURLWithPath: env["OUT"]!), res = URL(fileURLWithPath: env["RES"]!)
        CTFontManagerRegisterFontsForURL(res.appendingPathComponent("Unbounded-Bold.ttf") as CFURL, .process, nil)
        rules()
        let now = Date.now, ms = now.timeIntervalSince1970 * 1000
        func moment(_ last: Double, _ next: Double, _ n: Int, _ logs: [QuickLog] = [], latest: QuickLog? = nil, quit: Double = 0) -> Moment {
            let s = Snap(last: ms - last * 6e4, next: ms + next * 6e4, gap: 122 * 6e4, n: n, limit: 8, puffs: 5, day: ms + 6 * 36e5, quit: quit, sleep: [], txt: [:], lang: "en", pn: 21, sp: 4, mg: 2.1, mgp: 0.1)
            return Moment(date: now, status: Status(s, logs: logs, undone: [], latest: latest, now: now), snap: s)
        }
        let log = QuickLog(id: "w1", t: ms - 2000, puffs: 5)
        let all = [("wait", moment(50, 72, 3)), ("open", moment(200, -10, 3)), ("logged", moment(200, -10, 3, [log], latest: log)), ("max", moment(30, 600, 8)), ("free", moment(900, 0, 0, quit: ms - 12 * 864e5))]
        for (name, m) in all {
            for (size, w, h) in [(WidgetFamily.systemSmall, 170.0, 170.0), (.systemMedium, 364.0, 170.0)] {
                for scheme in [ColorScheme.light, .dark] {
                    let v = HomeView(now: m, drawn: size).environment(\.colorScheme, scheme).padding(16).frame(width: w, height: h)
                        .background(Look(dark: scheme == .dark).sky).clipShape(RoundedRectangle(cornerRadius: 24))
                    let r = ImageRenderer(content: v); r.scale = 3
                    let f = "\(name)-\(size == .systemSmall ? "s" : "m")-\(scheme == .dark ? "dark" : "light").png"
                    try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent(f))
                }
            }
        }
        for (name, m) in all {
            let v = HStack(spacing: 8) { NextView(now: m).frame(width: 164, height: 72); TodayView(now: m).frame(width: 164, height: 72); RingView(now: m).frame(width: 72, height: 72) }
                .environment(\.colorScheme, .dark).foregroundStyle(.white).padding(16).background(Color(0x35506B))
            let r = ImageRenderer(content: v); r.scale = 3
            try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent("lock-\(name).png"))
        }
        // the ones made of buttons, in two languages
        for (name, m) in [all[0], all[2]] {
            for scheme in [ColorScheme.light, .dark] {
                func card(_ f: WidgetFamily, _ w: Double) -> some View {
                    QuickView(now: m, drawn: f).padding(16).frame(width: w, height: 170).background(Look(dark: scheme == .dark).sky).clipShape(RoundedRectangle(cornerRadius: 24))
                }
                let v = HStack(spacing: 14) { card(.systemSmall, 170); card(.systemMedium, 364) }.environment(\.colorScheme, scheme).padding(14).background(Color(scheme == .dark ? 0x101820 : 0xC9DCE6))
                let r = ImageRenderer(content: v); r.scale = 3
                try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent("quick-\(name)-\(scheme == .dark ? "dark" : "light").png"))
            }
            let v = HStack(spacing: 8) { LockLogView(now: m).frame(width: 164, height: 72); LockButton(now: m, whole: false).frame(width: 72, height: 72); LockButton(now: m, whole: true).frame(width: 72, height: 72) }
                .environment(\.colorScheme, .dark).foregroundStyle(.white).padding(16).background(Color(0x35506B))
            let r = ImageRenderer(content: v); r.scale = 3
            try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent("locklog-\(name).png"))
        }
        live(out)
        print("drawn")
    }

    /// The Live Activity: the Lock Screen, the island opened, and the three small ones
    @MainActor static func live(_ out: URL) {
        let now = Date.now
        func st(_ right: String, added: Int = 0, up: Bool? = false, next: Double = 58, lang: String = "en", txt: [String: String] = [:]) -> NimboLive.ContentState {
            .init(puffs: 20 + added, up: up, last: now.addingTimeInterval(-64 * 60), next: now.addingTimeInterval(next * 60), day: now.addingTimeInterval(6 * 3600), days: [31, 28, 30, 24, 26, 22, 20 + added], added: added, right: right, lang: lang, txt: txt)
        }
        func save(_ v: some View, _ name: String) {
            let r = ImageRenderer(content: v.environment(\.colorScheme, .dark)); r.scale = 3
            try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent(name + ".png"))
        }
        func card(_ s: NimboLive.ContentState) -> some View { LiveCard(s: s).padding(.horizontal, 20).padding(.vertical, 16).frame(width: 371).background(Color(0x0E141A), in: RoundedRectangle(cornerRadius: 26)) }
        func small(_ s: NimboLive.ContentState) -> some View { HStack { LiveDot(size: 23); Spacer(); LiveRight(s: s) }.padding(.horizontal, 8).frame(width: 252, height: 37).background(.black, in: Capsule()) }
        let fr = ["until": "Attends jusqu’à", "left": "reste %1$@", "ptd": "bouffées aujourd’hui", "open": "Tu as tenu ton attente"]
        let ar = ["until": "انتظر حتى", "left": "بقي %1$@", "ptd": "سحبات اليوم", "open": "أكملت وقت الانتظار"]
        save(VStack(spacing: 12) { card(st("n")); card(st("n", up: true, next: 92)); card(st("n", next: -5)); card(st("n", lang: "fr", txt: fr)); card(st("n", lang: "ar", txt: ar)) }.padding(14).background(Color(0x35506B)), "live-cards")
        Live.batch = Batch(ids: ["a"], puffs: 2, until: now.timeIntervalSince1970 + 60)
        save(VStack(spacing: 12) { card(st("n", added: 2)); small(st("n")); small(st("n", up: true)); small(st("t")); small(st("t", next: 92)); small(st("t", next: -5)); small(st("g")) }.padding(14).background(Color(0x35506B)), "live-small")
        Live.batch = nil
    }

    static func rules() {
        let h = 36e5, m = 6e4
        func snap(_ n: Int = 3, limit: Int = 8, last: Double = 0, day: Double = 20 * 36e5) -> Snap {
            Snap(last: last, next: last + 2 * h, gap: 2 * h, n: n, limit: limit, puffs: 5, day: day, quit: 0, sleep: [[16 * h, 24 * h]], txt: [:], lang: "en")
        }
        func st(_ s: Snap, _ t: [Double], _ now: Double) -> Status {
            Status(s, logs: t.enumerated().map { QuickLog(id: "w\($0.offset)", t: $0.element, puffs: 1) }, undone: [], latest: nil, now: Date(timeIntervalSince1970: now / 1000))
        }
        func check(_ name: String, _ ok: Bool) { print(ok ? "ok  " : "FAIL", name) }
        let base = 100 * m
        check("a log after the gap counts", st(snap(last: base), [base + 3 * h], base + 3 * h).n == 4)
        check("14 minutes later is the same session", st(snap(last: base), [base + 14 * m], base + 15 * m).n == 3)
        check("16 minutes later is a new one", st(snap(last: base), [base + 16 * m], base + 17 * m).n == 4)
        check("next window skips the night", st(snap(last: base), [15 * h], 15 * h).next.timeIntervalSince1970 * 1000 == 25 * h)
        check("limit reached waits for the morning", st(snap(7, last: base), [5 * h], 5 * h).next.timeIntervalSince1970 * 1000 == 24 * h)
        check("4 taps are 4 puffs in one session", { let x = st(snap(last: base), [base + 3 * h, base + 3 * h + 5000, base + 3 * h + 9000, base + 3 * h + 20000], base + 4 * h); return x.n == 4 && x.session == 4 && x.puffs == 4 }())
        check("a session button adds all its puffs", { let x = Status(snap(last: base), logs: [QuickLog(id: "w0", t: base + 3 * h, puffs: 5)], undone: [], latest: nil, now: Date(timeIntervalSince1970: (base + 3 * h) / 1000)); return x.n == 4 && x.session == 5 && x.puffs == 5 }())
        check("a new day starts at 0", st(snap(last: base), [], 21 * h).n == 0)
        check("a log after the day ends is 1", st(snap(last: base), [21 * h], 21 * h).n == 1)
    }
}

