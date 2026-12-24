import CoreText
import SwiftUI
import UIKit

/// Only for checking: draws the moving pictures of the watch app, frame by frame.
@main
struct DrawWatch {
    struct Words: Decodable { var txt: [String: String]; var puff: [String]; var lang: String; var cats: [[String]]? }
    @MainActor static func main() {
        let env = ProcessInfo.processInfo.environment, out = URL(fileURLWithPath: env["OUT"]!), res = URL(fileURLWithPath: env["RES"]!)
        CTFontManagerRegisterFontsForURL(res.appendingPathComponent("Unbounded-Bold.ttf") as CFURL, .process, nil)
        let all = try! JSONDecoder().decode([String: Words].self, from: Data(contentsOf: res.appendingPathComponent("watch-words.json")))
        func moment(_ lang: String) -> Moment {
            let w = all[lang]!; var s = Moment.sample.snap!
            s.txt = w.txt; s.puff = w.puff; s.lang = w.lang; s.cats = w.cats
            return Moment(date: .now, status: Status(s, logs: [], undone: [], latest: nil, now: .now), snap: s)
        }
        func save(_ v: some View, _ name: String, _ w: Double = 208, _ h: CGFloat? = 248, _ scale: Double = 2) {
            let r = ImageRenderer(content: v.frame(width: w, height: h).environment(\.colorScheme, .dark)); r.scale = scale
            try? r.uiImage?.jpegData(compressionQuality: 0.93)?.write(to: out.appendingPathComponent(name + ".jpg"))
        }
        func hold(_ m: Moment, _ level: Double, _ t: Double, _ done: Double?) -> some View {
            HoldArt(level: level, t: t, hint: m.say("hold", "Hold to add a puff"), done: done, title: m.puffs(1), line: m.count)
        }
        func breath(_ m: Moment, _ t: Double) -> some View {
            BreathArt(t: t, inWord: m.say("bin", "Breathe in"), outWord: m.say("bout", "Breathe out")).padding(.top, 26).padding(.bottom, 8).background(BreathSky(t: t))
        }
        let en = moment("en")
        // 0.7 s waiting, 1.1 s holding, 1.7 s done, 20 pictures a second
        for i in 0..<70 {
            let t = Double(i) / 20
            save(hold(en, min(1, max(0, (t - 0.7) / 1.1)), t, t > 1.8 ? t - 1.8 : nil), String(format: "hold-%03d", i))
        }
        for i in 0..<200 { save(breath(en, Double(i) / 20), String(format: "breath-%03d", i)) }
        for lang in ["en", "fr", "es", "ar"] {
            let m = moment(lang), dir: LayoutDirection = lang == "ar" ? .rightToLeft : .leftToRight
            save(hold(m, 0.45, 1.2, nil).environment(\.layoutDirection, dir), "still-hold-" + lang)
            save(hold(m, 1, 2.5, 0.8).environment(\.layoutDirection, dir), "still-done-" + lang)
            save(breath(m, 3), "still-in-" + lang)
            save(breath(m, 8), "still-out-" + lang)
            save(SessionForm(now: m, puffs: 5, mood: 3, trig: [m.snap?.cats?.first?.first ?? ""]).padding(.vertical, 12).environment(\.layoutDirection, dir).background(Color(0x0F2B33)), "session-" + lang, 208, nil)
        }
        // what sits on the watch face
        let waiting = en, open: Moment = { var s = en.snap!; let ms = Date.now.timeIntervalSince1970 * 1000; s.last = ms - 200 * 6e4; s.next = ms - 6e5; return Moment(date: .now, status: Status(s, logs: [], undone: [], latest: nil, now: .now), snap: s) }()
        for (name, m) in [("wait", waiting), ("open", open), ("ar", moment("ar")), ("fr", moment("fr"))] {
            func dot(_ v: some View) -> some View { v.frame(width: 50, height: 50).clipShape(Circle()) }
            let v = VStack(spacing: 10) {
                HStack(spacing: 10) { dot(FaceWindowView(now: m, drawn: .accessoryCircular)); dot(FaceButton(now: m, look: .puff)); dot(FaceButton(now: m, look: .session)); dot(FaceButton(now: m, look: .help)) }
                FaceWindowView(now: m, drawn: .accessoryRectangular).frame(width: 190, height: 78)
                FaceLogView(now: m).frame(width: 190, height: 78)
            }
            .environment(\.widgetRenderingMode, .fullColor).padding(14).background(.black)
            let r = ImageRenderer(content: v.environment(\.colorScheme, .dark)); r.scale = 4
            try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent("face-" + name + ".png"))
        }
        // the long widget: plain, asking, logged
        for lang in ["en", "fr", "es", "ar"] {
            let m = moment(lang), ms = Date.now.timeIntervalSince1970 * 1000
            var one = m, five = m, done = m
            one.ask = Ask(t: ms / 1000, whole: false); five.ask = Ask(t: ms / 1000, whole: true); done.full = true
            let v = VStack(spacing: 10) { ForEach(Array([m, one, five, done].enumerated()), id: \.offset) { FaceLogView(now: $0.element).frame(width: 190, height: 78) } }
                .environment(\.widgetRenderingMode, .fullColor).padding(14).background(.black)
            let r = ImageRenderer(content: v.environment(\.colorScheme, .dark)); r.scale = 3
            try? r.uiImage?.pngData()?.write(to: out.appendingPathComponent("long-" + lang + ".png"))
        }
        print("drawn")
    }
}
