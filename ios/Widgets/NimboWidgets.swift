import AppIntents
import SwiftUI
import WidgetKit

@main
struct NimboWidgets: WidgetBundle {
    var body: some Widget {
        HomeWidget()
        TimerWidget()
        TodayWidget()
        LockWidget()
        LogControl()
    }
}

// MARK: Time

struct Moment: TimelineEntry {
    var date: Date
    var status: Status?
    var snap: Snap?
    var txt: [String: String] { snap?.txt ?? [:] }
    var lang: String { snap?.lang ?? "en" }
    func say(_ key: String, _ other: String) -> String { txt[key] ?? other }
    func puffs(_ n: Int) -> String { snap?.puffs(n) ?? "\(n) puffs" }
    /// "3 of 8 today"
    var count: String { String(format: say("of", "%1$@ of %2$@ today"), "\(status?.n ?? 0)", "\(status?.limit ?? 0)") }
    var justAdded: Bool { status?.undo.map { $0 > date } ?? false }

    static let sample: Moment = {
        let now = Date.now, ms = now.timeIntervalSince1970 * 1000
        let s = Snap(last: ms - 50 * 6e4, next: ms + 72 * 6e4, gap: 122 * 6e4, n: 3, limit: 8, puffs: 5, day: ms + 6 * 36e5, quit: 0, sleep: [], txt: [:], lang: "en", pn: 21, sp: 4, mg: 2.1, mgp: 0.1)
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
    private func moments() -> [Moment] {
        let now = Date.now
        guard let s = Store.snap else { return [Moment(date: now)] }
        let logs = Store.logs, undone = Store.undone, latest = Store.latest
        func at(_ d: Date) -> Moment { Moment(date: d, status: Status(s, logs: logs, undone: undone, latest: latest, now: d), snap: s) }
        let first = at(now)
        var dates: Set<Date> = [Date(timeIntervalSince1970: s.day / 1000)]
        if let st = first.status {
            if let undo = st.undo { dates.insert(undo) }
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

/// Nimbo in what it wears today, or the plain cloud until the app has drawn it
struct NimboPicture: View {
    var mood: String
    var body: some View {
        Group {
            if let url = Store.folder?.appendingPathComponent(mood + ".png"), let image = UIImage(contentsOfFile: url.path) {
                Image(uiImage: image).resizable().widgetAccentedRenderingMode(.fullColor)
            } else {
                Image("Nimbo").resizable().widgetAccentedRenderingMode(.fullColor)
            }
        }
        .scaledToFit()
        .accessibilityHidden(true)
    }
}

/// The plus, with the wait drawn around it
struct PlusRing: View {
    var progress: Double
    var look: Look
    var size: CGFloat
    var body: some View {
        ZStack {
            Circle().stroke(look.track, lineWidth: size * 0.09)
            Circle().trim(from: 0, to: progress)
                .stroke(progress >= 1 ? look.green : look.blue, style: StrokeStyle(lineWidth: size * 0.09, lineCap: .round))
                .rotationEffect(.degrees(-90))
            Circle().fill(look.log).padding(size * 0.12)
            Image(systemName: "plus").font(.system(size: size * 0.36, weight: .heavy)).foregroundStyle(.white)
        }
        .frame(width: size, height: size)
        .contentShape(Circle())
    }
}

// MARK: Home Screen, 2x2 and 2x4

struct HomeWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "home", provider: Clock()) { HomeView(now: $0) }
            .configurationDisplayName("Next window")
            .description("See your next window. Each tap adds one puff.")
            .supportedFamilies([.systemSmall, .systemMedium])
    }
}

struct HomeView: View {
    var now: Moment
    @Environment(\.widgetFamily) private var family
    @Environment(\.colorScheme) private var scheme
    private var look: Look { Look(dark: scheme == .dark) }
    private func say(_ key: String, _ other: String) -> String { now.say(key, other) }

    var body: some View {
        Group {
            if let st = now.status {
                if family == .systemSmall { small(st) } else { medium(st) }
            } else {
                VStack(spacing: 8) {
                    NimboPicture(mood: "happy").frame(maxHeight: 84)
                    Text("Open Nimbo to start").font(.system(size: 14, weight: .semibold)).multilineTextAlignment(.center).foregroundStyle(look.text)
                }
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .containerBackground(for: .widget) { look.sky }
    }

    private func mood(_ st: Status) -> String {
        if st.undo != nil { return "happy" }
        if st.quit != nil || st.isOpen(now.date) { return "wave" }
        return "breathe"
    }

    private func small(_ st: Status) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            words(st, big: 23)
            Spacer(minLength: 0)
            HStack(alignment: .bottom, spacing: 0) {
                NimboPicture(mood: mood(st)).frame(width: 78, height: 78).padding(.leading, -8).padding(.bottom, -8)
                Spacer(minLength: 0)
                if st.quit == nil {
                    Button(intent: AddPuff()) { PlusRing(progress: st.progress(now.date), look: look, size: 58) }
                        .buttonStyle(.plain)
                        .accessibilityLabel(say("add", "Add a puff"))
                }
            }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
    }

    private func medium(_ st: Status) -> some View {
        HStack(spacing: 14) {
            ZStack {
                Circle().stroke(look.track, lineWidth: 9)
                Circle().trim(from: 0, to: st.quit == nil ? st.progress(now.date) : 1)
                    .stroke(st.quit != nil || st.isOpen(now.date) ? look.green : look.blue, style: StrokeStyle(lineWidth: 9, lineCap: .round))
                    .rotationEffect(.degrees(-90))
                NimboPicture(mood: mood(st)).padding(15)
            }
            .aspectRatio(1, contentMode: .fit)
            .padding(4)
            VStack(alignment: .leading, spacing: 0) {
                words(st, big: 27)
                Spacer(minLength: 6)
                HStack(spacing: 8) {
                    if st.quit == nil {
                        Button(intent: AddPuff()) { pill(say("log", "1 puff"), "plus", .white, look.log) }.buttonStyle(.plain)
                    }
                    Link(destination: URL(string: "nimbo://go/crave")!) { pill(say("crave", "I’m craving"), nil, look.text, look.card) }
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private func pill(_ text: String, _ icon: String?, _ ink: Color, _ fill: Color) -> some View {
        HStack(spacing: 5) {
            if let icon { Image(systemName: icon).font(.system(size: 14, weight: .heavy)) }
            Text(text).font(.system(size: 14, weight: .bold)).lineLimit(1).minimumScaleFactor(0.7)
        }
        .foregroundStyle(ink)
        .padding(.horizontal, 10)
        .frame(maxWidth: .infinity, minHeight: 44)
        .background(fill, in: Capsule())
    }

    /// Two or three short lines: what is going on, the time, and today's count
    @ViewBuilder private func words(_ st: Status, big: CGFloat) -> some View {
        let count = now.count
        VStack(alignment: .leading, spacing: 2) {
            if let undo = st.undo, undo > now.date {
                Label(now.puffs(st.session), systemImage: "checkmark.circle.fill")
                    .font(title(big * 0.72, now.lang)).contentTransition(.numericText()).foregroundStyle(look.text).lineLimit(1).minimumScaleFactor(0.6)
                HStack(spacing: 8) {
                    Text(count).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft).lineLimit(1).minimumScaleFactor(0.7)
                    Button(intent: UndoPuff()) {
                        Text(say("undo", "Undo")).font(.system(size: 13, weight: .bold)).foregroundStyle(look.text)
                            .padding(.horizontal, 11).frame(minHeight: 30).background(look.card, in: Capsule())
                    }
                    .buttonStyle(.plain)
                }
            } else if let quit = st.quit {
                Text(say("free", "Vape-free")).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft)
                Text(quit, style: .relative).font(title(big * 0.72, now.lang)).foregroundStyle(look.text).lineLimit(2).minimumScaleFactor(0.6)
            } else if st.isOpen(now.date) {
                Text(say("open", "Your window is open")).font(title(big * 0.68, now.lang)).foregroundStyle(look.text)
                    .lineLimit(2).minimumScaleFactor(0.6).fixedSize(horizontal: false, vertical: true)
                Text(count).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft)
            } else {
                Text(st.n >= st.limit ? say("max", "That’s your limit for today") : say("wait", "Next window in"))
                    .font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft).lineLimit(1).minimumScaleFactor(0.65)
                Text(timerInterval: now.date...max(now.date, st.next), countsDown: true)
                    .font(title(big, now.lang)).monospacedDigit().foregroundStyle(look.text)
                    .lineLimit(1).minimumScaleFactor(0.5)
                    .environment(\.layoutDirection, .leftToRight)
                    .frame(maxWidth: .infinity, alignment: .leading)
                Text(count).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft).lineLimit(1)
            }
        }
    }
}

// MARK: Lock Screen

/// Two slots wide: the time until the next window, today's count, and the plus. A tap anywhere adds one puff.
struct TimerWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-timer", provider: Clock()) { TimerView(now: $0) }
            .configurationDisplayName("Timer")
            .description("Time until your next window. Each tap adds one puff.")
            .supportedFamilies([.accessoryRectangular])
    }
}

/// Two slots wide, made to sit next to the timer: today's puffs, sessions and nicotine.
struct TodayWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-today", provider: Clock()) { TodayView(now: $0) }
            .configurationDisplayName("Today")
            .description("Today’s puffs, sessions and nicotine. Each tap adds one puff.")
            .supportedFamilies([.accessoryRectangular])
    }
}

/// One slot: the plus, with the wait drawn around it.
struct LockWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock", provider: Clock()) { LockView(now: $0) }
            .configurationDisplayName("Plus")
            .description("Each tap adds one puff.")
            .supportedFamilies([.accessoryCircular])
    }
}

/// Makes the whole widget the button, except when there is nothing to add to
struct TapToAdd<Content: View>: View {
    var now: Moment
    @ViewBuilder var content: Content
    var body: some View {
        Group {
            if now.status == nil || now.status?.quit != nil {
                content // a tap opens Nimbo
            } else {
                Button(intent: AddPuff()) { content.contentShape(Rectangle()) }
                    .buttonStyle(.plain)
                    .accessibilityHint(now.say("add", "Add a puff"))
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .containerBackground(.clear, for: .widget)
    }
}

/// The ring and its plus. Just after a tap it shows the puffs in this session.
struct LockPlus: View {
    var now: Moment
    var line: CGFloat = 5
    var body: some View {
        ZStack {
            Circle().stroke(.primary.opacity(0.25), lineWidth: line)
            Circle().trim(from: 0, to: now.status?.progress(now.date) ?? 0)
                .stroke(.primary, style: StrokeStyle(lineWidth: line, lineCap: .round))
                .rotationEffect(.degrees(-90)).widgetAccentable()
            if now.justAdded, let st = now.status {
                Text("\(st.session)").font(.system(size: 20, weight: .heavy, design: .rounded)).minimumScaleFactor(0.5).lineLimit(1)
                    .contentTransition(.numericText()).padding(line + 2)
            } else {
                Image(systemName: now.status?.quit == nil ? "plus" : "checkmark").font(.system(size: line * 4, weight: .heavy))
            }
        }
        .padding(line / 2)
    }
}

struct TimerView: View {
    var now: Moment
    var body: some View {
        TapToAdd(now: now) {
            if let st = now.status {
                HStack(spacing: 6) {
                    VStack(alignment: .leading, spacing: 0) { lines(st) }
                        .frame(maxWidth: .infinity, alignment: .leading)
                    LockPlus(now: now, line: 4).frame(width: 42, height: 42)
                }
            } else {
                Text("Open Nimbo to start").font(.system(size: 14, weight: .semibold))
            }
        }
    }

    @ViewBuilder private func lines(_ st: Status) -> some View {
        if let quit = st.quit {
            small(now.say("free", "Vape-free"))
            Text(quit, style: .relative).font(.system(size: 18, weight: .heavy, design: .rounded)).lineLimit(2).minimumScaleFactor(0.6)
        } else if st.isOpen(now.date) {
            Text(now.say("open", "Your window is open")).font(.system(size: 17, weight: .heavy, design: .rounded))
                .lineLimit(2).minimumScaleFactor(0.65).widgetAccentable()
            small(now.count)
        } else {
            small(st.n >= st.limit ? now.say("max", "That’s your limit for today") : now.say("wait", "Next window in"))
            Text(timerInterval: now.date...max(now.date, st.next), countsDown: true)
                .font(.system(size: 25, weight: .heavy, design: .rounded)).monospacedDigit()
                .lineLimit(1).minimumScaleFactor(0.6)
                .environment(\.layoutDirection, .leftToRight)
                .frame(maxWidth: .infinity, alignment: .leading).widgetAccentable()
            small(now.count)
        }
    }
    private func small(_ t: String) -> some View {
        Text(t).font(.system(size: 13, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.65)
    }
}

struct TodayView: View {
    var now: Moment
    var body: some View {
        TapToAdd(now: now) {
            if let st = now.status {
                VStack(alignment: .leading, spacing: 0) {
                    Text(now.puffs(st.puffs)).font(.system(size: 23, weight: .heavy, design: .rounded))
                        .lineLimit(1).minimumScaleFactor(0.55).contentTransition(.numericText()).widgetAccentable()
                    Text(now.count).font(.system(size: 13, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.65)
                    if let mg = st.nicotine {
                        Text(String(format: now.say("nic", "%1$@ mg of nicotine"), amount(mg)))
                            .font(.system(size: 13, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.65)
                    }
                }
                .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
            } else {
                Text("Open Nimbo to start").font(.system(size: 14, weight: .semibold))
            }
        }
    }
    private func amount(_ x: Double) -> String {
        let places = x >= 10 ? 0 : 1, text = x.formatted(.number.precision(.fractionLength(0...places)).locale(Locale(identifier: ["fr", "es"].contains(now.lang) ? now.lang : "en")))
        return text
    }
}

struct LockView: View {
    var now: Moment
    var body: some View {
        TapToAdd(now: now) {
            ZStack {
                AccessoryWidgetBackground()
                LockPlus(now: now).padding(1)
            }
        }
    }
}

/// The same plus for the corners of the Lock Screen, Control Center and the Action button
struct LogControl: ControlWidget {
    var body: some ControlWidgetConfiguration {
        StaticControlConfiguration(kind: "log") {
            ControlWidgetButton(action: AddPuff()) {
                Label("Add a puff", systemImage: "plus.circle.fill")
            }
        }
        .displayName("Add a puff")
        .description("Adds one puff to Nimbo without opening it.")
    }
}
