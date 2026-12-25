import AppIntents
import SwiftUI
import WidgetKit

/// What can sit on the watch face and in the Smart Stack.
@main
struct NimboWatchWidgets: WidgetBundle {
    var body: some Widget {
        FaceWindow()
        FaceLog()
        FacePuff()
        FaceSession()
        FaceHelp()
        FaceToday()
        FaceNimbo()
        FaceOne()
        FacePuffs()
    }
}

/// The next window
struct FaceWindow: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-next", provider: Clock()) { FaceWindowView(now: $0) }
            .configurationDisplayName("Next window")
            .description("How long until your next window. A tap opens Nimbo.")
            .supportedFamilies([.accessoryCircular, .accessoryRectangular, .accessoryCorner, .accessoryInline])
    }
}

/// The long one with buttons
struct FaceLog: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-log", provider: LogClock()) { FaceLogView(now: $0) }
            .configurationDisplayName("Quick log")
            .description("For your Smart Stack. Touch once, it fills with blue, touch again to log.")
            .supportedFamilies([.accessoryRectangular])
    }
}

struct FacePuff: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-puff", provider: Clock()) { FaceButton(now: $0, look: .puff) }
            .configurationDisplayName("Add a puff")
            .description("One tap adds a puff. You can undo it.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

struct FaceSession: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-session", provider: Clock()) { FaceButton(now: $0, look: .session) }
            .configurationDisplayName("Log a session")
            .description("Tap it, then add the puffs and your mood.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

struct FaceHelp: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-help", provider: Clock()) { FaceHelpView(now: $0) }
            .configurationDisplayName("Craving help")
            .description("Breathe with Nimbo.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner, .accessoryRectangular])
    }
}

/// Sessions today, inside a ring
struct FaceToday: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-today", provider: Clock()) { FaceTodayView(now: $0) }
            .configurationDisplayName("Today")
            .description("Your sessions today.")
            .supportedFamilies([.accessoryCircular])
    }
}

/// Nimbo itself: in the ring, or next to the time of the next window
struct FaceNimbo: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-nimbo", provider: Clock()) { FaceNimboView(now: $0) }
            .configurationDisplayName("Nimbo")
            .description("Nimbo and your next window.")
            .supportedFamilies([.accessoryCircular, .accessoryRectangular])
    }
}

/// The long one with only +1
struct FaceOne: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-one", provider: LogClock()) { FaceLogView(now: $0, only: true) }
            .configurationDisplayName("Big +1")
            .description("For your Smart Stack. Touch once, it fills with blue, touch again to add a puff.")
            .supportedFamilies([.accessoryRectangular])
    }
}

/// Puffs today and the line of the week
struct FacePuffs: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-puffs", provider: Clock()) { FacePuffsView(now: $0) }
            .configurationDisplayName("Puffs today")
            .description("Today's puffs and your last seven days.")
            .supportedFamilies([.accessoryRectangular])
    }
}

// MARK: Look

private let blue = Color(0x4BA9F0)

/// A thin line that fills while you wait
private struct Line: View {
    var progress: Double
    var body: some View {
        GeometryReader { g in
            ZStack(alignment: .leading) {
                Capsule().fill(.white.opacity(0.2))
                Capsule().fill(blue).frame(width: max(5, g.size.width * progress)).widgetAccentable()
            }
        }
        .frame(height: 5)
    }
}

/// In the Smart Stack the system draws the card. A watch face doesn't, so there it is drawn here
private struct Card: ViewModifier {
    var drawn: Bool
    @Environment(\.showsWidgetContainerBackground) private var shown
    @Environment(\.widgetRenderingMode) private var mode
    func body(content: Content) -> some View {
        let own = drawn || !shown
        content
            .padding(.horizontal, own ? 11 : 0).padding(.vertical, own ? 8 : 0)
            .background { if own, mode == .fullColor { RoundedRectangle(cornerRadius: 18, style: .continuous).fill(.white.opacity(0.12)) } }
            .containerBackground(for: .widget) { Color(0x1C1F22) }
    }
}

struct FaceWindowView: View {
    var now: Moment
    var drawn: WidgetFamily? = nil // only for checking the pictures
    @Environment(\.widgetFamily) private var here
    private var family: WidgetFamily { drawn ?? here }

    var body: some View {
        Group {
            switch family {
            case .accessoryInline: inline.containerBackground(.clear, for: .widget)
            case .accessoryRectangular: wide.modifier(Card(drawn: drawn != nil))
            case .accessoryCorner:
                Image(systemName: "cloud.fill").font(.system(size: 22, weight: .bold)).foregroundStyle(.white)
                    .widgetLabel { bar }.containerBackground(.clear, for: .widget)
            default: round.containerBackground(.clear, for: .widget)
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
    }

    private var open: Bool { now.status.map { $0.quit != nil || $0.isOpen(now.date) } ?? true }
    private var progress: Double { now.status?.progress(now.date) ?? 1 }

    @ViewBuilder private var bar: some View {
        if now.status != nil, !open { ProgressView(value: progress).tint(blue) } else { Text(now.say("open", "Your window is open")) }
    }
    @ViewBuilder private var inline: some View {
        if let st = now.status, !open { Text("\(Image(systemName: "cloud.fill")) \(st.next, style: .time)") } else { Text(verbatim: "Nimbo") }
    }

    /// The time left inside a thin ring, or a tick when the window is open
    private var round: some View {
        GeometryReader { g in
            let w = min(g.size.width, g.size.height), line = w * 0.08
            ZStack {
                Circle().stroke(.white.opacity(0.2), lineWidth: line).padding(line / 2)
                Circle().trim(from: 0, to: progress)
                    .stroke(open ? Color(0x3DDC97) : blue, style: StrokeStyle(lineWidth: line, lineCap: .round))
                    .rotationEffect(.degrees(-90)).padding(line / 2).widgetAccentable()
                Group {
                    if let st = now.status, !open {
                        Text(left(st)).font(.system(size: w * 0.32, weight: .bold, design: .rounded)).monospacedDigit()
                            .lineLimit(1).minimumScaleFactor(0.5).frame(width: w * 0.72)
                    } else {
                        Image(systemName: "checkmark").font(.system(size: w * 0.34, weight: .heavy))
                    }
                }
                .foregroundStyle(.white).environment(\.layoutDirection, .leftToRight)
            }
            .frame(width: g.size.width, height: g.size.height)
        }
    }
    /// 1:12, the timeline brings a fresh one every few minutes
    private func left(_ st: Status) -> String {
        let m = max(1, Int((st.next.timeIntervalSince(now.date) / 60).rounded(.up)))
        return "\(m / 60):" + String(format: "%02d", m % 60)
    }

    @ViewBuilder private var wide: some View {
        if let st = now.status {
            VStack(alignment: .leading, spacing: 0) {
                HStack(spacing: 6) {
                    small(st.quit != nil ? now.say("free", "Vape-free") : open ? " " : now.say("wait", "Next window in"))
                    Spacer(minLength: 0)
                    if st.quit == nil { small("\(st.n)/\(st.limit)") }
                }
                Group {
                    if let quit = st.quit { Text(quit, style: .relative) }
                    else if open { Text(now.say("open", "Your window is open")) }
                    else { Text(timerInterval: now.date...max(now.date, st.next), countsDown: true).monospacedDigit() }
                }
                .font(.system(size: open ? 20 : 27, weight: .bold, design: .rounded)).foregroundStyle(.white).lineLimit(1).minimumScaleFactor(0.55)
                .frame(maxWidth: .infinity, alignment: .leading)
                Spacer(minLength: 2)
                Line(progress: progress)
            }
        } else {
            Text("Open Nimbo on your iPhone once").font(.system(size: 15, weight: .semibold)).foregroundStyle(.white).frame(maxWidth: .infinity, maxHeight: .infinity)
        }
    }
    private func small(_ t: String) -> some View {
        Text(t).font(.system(size: 13, weight: .semibold)).foregroundStyle(.white.opacity(0.65)).lineLimit(1).minimumScaleFactor(0.7)
    }
}

/// Everything the clock knows, plus the few seconds in which the long widget is blue
struct LogClock: TimelineProvider {
    func placeholder(in context: Context) -> Moment { .sample }
    func getSnapshot(in context: Context, completion: @escaping (Moment) -> Void) { Clock().getSnapshot(in: context, completion: completion) }
    /// Only two pictures: every extra one has to be drawn before the widget can answer the finger
    func getTimeline(in context: Context, completion: @escaping (Timeline<Moment>) -> Void) {
        var now = Moment.current(), later = now
        var blue = true
        if let ask = Store.ask, case let end = Date(timeIntervalSince1970: ask.t + Ask.stays), end > now.date {
            now.ask = ask
            later.date = end
        } else if let stream = Store.stream, case let end = Date(timeIntervalSince1970: stream.t + Stream.stays), end > now.date {
            now.full = stream.n
            later.date = end
        } else {
            blue = false
        }
        // the taps are over: now the other widgets can catch up
        if !blue, Store.others {
            Store.others = false
            for kind in ["face-next", "face-today", "face-nimbo", "face-puffs"] { WidgetCenter.shared.reloadTimelines(ofKind: kind) }
        }
        completion(Timeline(entries: blue ? [now, later] : [now], policy: blue ? .after(later.date.addingTimeInterval(1)) : .never))
    }
}

/// The front of the water: a tall wave on the side it moves to
private struct Front: Shape {
    func path(in r: CGRect) -> Path {
        var p = Path()
        p.move(to: CGPoint(x: r.minX, y: r.minY))
        for i in 0...40 {
            let y = Double(i) / 40
            p.addLine(to: CGPoint(x: r.maxX - 9 + 7 * sin(y * 2 * .pi * 1.25 + 0.6), y: r.minY + r.height * y))
        }
        p.addLine(to: CGPoint(x: r.minX, y: r.maxY))
        p.closeSubpath()
        return p
    }
}

/// Two plain buttons. In the Smart Stack the first touch fills the widget with blue, the second one logs, and Nimbo stays closed.
/// On a watch face the system opens Nimbo for every touch
struct FaceLogView: View {
    var now: Moment
    var only = false // just the +1

    private var level: Double { now.ask != nil || now.full != nil ? 1 : 0 }
    private var arabic: Bool { now.lang == "ar" }

    var body: some View {
        GeometryReader { g in
            let w = g.size.width, away = -(w + 45) * (1 - level) * (arabic ? -1 : 1)
            ZStack {
                HStack(spacing: 7) {
                    Toggle(isOn: false, intent: AskPuff()) { Text(verbatim: "+1") }.toggleStyle(Key(size: only ? 32 : 25, color: blue)).frame(maxWidth: only ? .infinity : 66)
                        .accessibilityLabel(now.puffs(1))
                    if !only {
                        Button(intent: AskSession()) { Text(verbatim: now.say("sess", "Session")) }.buttonStyle(Press(size: 18, color: .white))
                            .accessibilityLabel(now.say("qlog", "Log a session"))
                    }
                }
                .environment(\.layoutDirection, arabic ? .rightToLeft : .leftToRight)
                .opacity(1 - level)
                ZStack {
                    water(blue).offset(x: away)
                    water(Color(0x1F72C8)).offset(x: away * 1.2)
                }
                .widgetAccentable()
                if level > 0 {
                    // one and the same button for the question and for every puff after it, so no tap falls in between
                    Button(intent: ConfirmLog()) {
                        ZStack {
                            Color(0x1F72C8).opacity(0.001)
                            if let ask = now.ask {
                                words(now.puffs(ask.whole ? now.snap?.usual ?? 5 : 1), now.say("again", "Tap again to add"))
                            } else {
                                HStack(spacing: 8) {
                                    Image(systemName: "checkmark.circle.fill").font(.system(size: 25, weight: .bold))
                                    VStack(alignment: .leading, spacing: 0) {
                                        Text(now.puffs(now.full ?? 1)).font(.system(size: 20, weight: .bold, design: .rounded))
                                        Text(verbatim: "\(now.status?.n ?? 0)/\(now.status?.limit ?? 0)").font(.system(size: 14, weight: .semibold)).opacity(0.85)
                                    }
                                    .lineLimit(1).minimumScaleFactor(0.6)
                                    Spacer(minLength: 46)
                                }
                                .foregroundStyle(.white).padding(.horizontal, 13)
                            }
                        }
                        .frame(maxWidth: .infinity, maxHeight: .infinity).contentShape(Rectangle())
                        .transaction { $0.animation = nil }
                    }
                    .buttonStyle(.plain)
                    .environment(\.layoutDirection, arabic ? .rightToLeft : .leftToRight)
                    if now.full != nil {
                        HStack {
                            Spacer(minLength: 0)
                            Button(intent: TakeBack()) {
                                Image(systemName: "arrow.uturn.backward").font(.system(size: 16, weight: .bold)).foregroundStyle(.white)
                                    .frame(width: 40, height: 40).background(.white.opacity(0.22), in: Circle())
                            }
                            .buttonStyle(.plain).accessibilityLabel(now.say("undo", "Undo"))
                        }
                        .padding(.horizontal, 13)
                        .environment(\.layoutDirection, arabic ? .rightToLeft : .leftToRight)
                    }
                }
            }
            .frame(width: w, height: g.size.height)
            .clipShape(RoundedRectangle(cornerRadius: 18, style: .continuous))
            .animation(.easeOut(duration: 0.55), value: level)
        }
        .environment(\.layoutDirection, .leftToRight)
        .containerBackground(for: .widget) { Color.black }
        .widgetURL(URL(string: "nimbo://go/log"))
    }
    private func water(_ c: Color) -> some View {
        Front().fill(c).padding(.trailing, -22).scaleEffect(x: arabic ? -1 : 1)
    }
    private func words(_ big: String, _ small: String) -> some View {
        VStack(spacing: 0) {
            Text(big).font(.system(size: 24, weight: .bold, design: .rounded))
            Text(small).font(.system(size: 14, weight: .semibold)).opacity(0.9)
        }
        .foregroundStyle(.white).lineLimit(1).minimumScaleFactor(0.6).padding(.horizontal, 12)
    }
}

/// A key of the long widget. It turns blue under the finger
private struct Key: ToggleStyle {
    var size: Double
    var color: Color
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.font(.system(size: size, weight: .bold, design: .rounded))
            .foregroundStyle(configuration.isOn ? .white : color).lineLimit(1).minimumScaleFactor(0.6)
            .widgetAccentable().padding(.horizontal, 6).frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(configuration.isOn ? Color(0x1F72C8) : .white.opacity(0.13), in: RoundedRectangle(cornerRadius: 18, style: .continuous))
    }
}

private struct Press: ButtonStyle {
    var size: Double
    var color: Color
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.font(.system(size: size, weight: .bold, design: .rounded))
            .foregroundStyle(color).lineLimit(1).minimumScaleFactor(0.6)
            .widgetAccentable().padding(.horizontal, 6).frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(configuration.isPressed ? Color(0x1F72C8) : .white.opacity(0.13), in: RoundedRectangle(cornerRadius: 18, style: .continuous))
    }
}

struct FaceButton: View {
    enum Look { case puff, session, help }
    var now: Moment
    var look: Look

    var body: some View {
        GeometryReader { g in
            let w = min(g.size.width, g.size.height)
            ZStack {
                Circle().fill(.white.opacity(0.13))
                switch look {
                case .puff: Text(verbatim: "+1").font(.system(size: w * 0.42, weight: .bold, design: .rounded)).foregroundStyle(blue).widgetAccentable()
                case .session: Image(systemName: "cloud.fill").font(.system(size: w * 0.42, weight: .bold)).foregroundStyle(.white)
                case .help: Image(systemName: "wind").font(.system(size: w * 0.42, weight: .bold)).foregroundStyle(.white)
                }
            }
            .frame(width: w, height: w)
            .frame(width: g.size.width, height: g.size.height)
        }
        .widgetURL(URL(string: "nimbo://go/" + (look == .puff ? "add1" : look == .session ? "adds" : "crave")))
        .environment(\.layoutDirection, .leftToRight)
        .containerBackground(.clear, for: .widget)
    }
}

/// A thin ring with anything inside
private struct Ring<Inside: View>: View {
    var progress: Double
    var color: Color
    @ViewBuilder var inside: (Double) -> Inside
    var body: some View {
        GeometryReader { g in
            let w = min(g.size.width, g.size.height), line = w * 0.08
            ZStack {
                Circle().stroke(.white.opacity(0.2), lineWidth: line).padding(line / 2)
                Circle().trim(from: 0, to: min(1, progress))
                    .stroke(color, style: StrokeStyle(lineWidth: line, lineCap: .round))
                    .rotationEffect(.degrees(-90)).padding(line / 2).widgetAccentable()
                inside(w)
            }
            .frame(width: g.size.width, height: g.size.height)
        }
        .environment(\.layoutDirection, .leftToRight)
        .containerBackground(.clear, for: .widget)
    }
}

struct FaceTodayView: View {
    var now: Moment
    var body: some View {
        let n = now.status?.n ?? 0, limit = max(1, now.status?.limit ?? 1)
        Ring(progress: Double(n) / Double(limit), color: n > limit ? Color(0xF7B92B) : Color(0x3DDC97)) { w in
            Text(verbatim: "\(n)/\(limit)").font(.system(size: w * 0.32, weight: .bold, design: .rounded)).foregroundStyle(.white)
                .lineLimit(1).minimumScaleFactor(0.5).frame(width: w * 0.72)
        }
        .widgetURL(URL(string: "nimbo://go/today"))
    }
}

struct FaceNimboView: View {
    var now: Moment
    @Environment(\.widgetFamily) private var family
    private var open: Bool { now.status.map { $0.quit != nil || $0.isOpen(now.date) } ?? true }
    var body: some View {
        if family == .accessoryRectangular {
            HStack(spacing: 8) {
                NimboPicture(mood: open ? "wave" : "breathe").frame(width: 70)
                VStack(alignment: .leading, spacing: 0) {
                    if let st = now.status, !open {
                        Text(verbatim: now.say("at", "Next window")).font(.system(size: 13, weight: .semibold)).foregroundStyle(.white.opacity(0.65))
                        Text(st.next, style: .time).font(.system(size: 26, weight: .bold, design: .rounded))
                    } else {
                        Text(verbatim: now.say("open", "Your window is open")).font(.system(size: 18, weight: .bold, design: .rounded)).lineLimit(2)
                    }
                }
                .foregroundStyle(.white).lineLimit(1).minimumScaleFactor(0.6)
                Spacer(minLength: 0)
            }
            .modifier(Card(drawn: false))
            .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        } else {
            Ring(progress: now.status?.progress(now.date) ?? 1, color: open ? Color(0x3DDC97) : blue) { w in
                NimboPicture(mood: open ? "wave" : "breathe").frame(width: w * 0.74)
            }
        }
    }
}

/// The week as one soft line
private struct Week: Shape {
    var days: [Int]
    func path(in r: CGRect) -> Path {
        var p = Path()
        guard days.count > 1, let top = days.max(), let low = days.min() else { return p }
        let at = days.enumerated().map { i, v in
            CGPoint(x: r.minX + r.width * Double(i) / Double(days.count - 1), y: r.maxY - r.height * Double(v - low) / Double(max(1, top - low)))
        }
        p.move(to: at[0])
        for i in 1..<at.count {
            let mid = (at[i - 1].x + at[i].x) / 2
            p.addCurve(to: at[i], control1: CGPoint(x: mid, y: at[i - 1].y), control2: CGPoint(x: mid, y: at[i].y))
        }
        return p
    }
}

struct FacePuffsView: View {
    var now: Moment
    var body: some View {
        let today = now.status?.puffs ?? 0
        let week = Array((now.snap?.wk ?? []).dropLast()) + [today]
        HStack(alignment: .center, spacing: 12) {
            VStack(alignment: .leading, spacing: 0) {
                Text(verbatim: now.say("ptoday", "Puffs today")).font(.system(size: 13, weight: .semibold)).foregroundStyle(.white.opacity(0.65))
                Text(verbatim: "\(today)").font(.system(size: 36, weight: .bold, design: .rounded)).foregroundStyle(.white)
            }
            .lineLimit(1).minimumScaleFactor(0.6)
            Week(days: week).stroke(blue, style: StrokeStyle(lineWidth: 4, lineCap: .round, lineJoin: .round))
                .frame(height: 34).padding(.vertical, 4).widgetAccentable().environment(\.layoutDirection, .leftToRight)
        }
        .frame(maxHeight: .infinity)
        .modifier(Card(drawn: false))
        .widgetURL(URL(string: "nimbo://go/today"))
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
    }
}

struct FaceHelpView: View {
    var now: Moment
    @Environment(\.widgetFamily) private var family
    @Environment(\.showsWidgetContainerBackground) private var shown
    @Environment(\.widgetRenderingMode) private var mode
    private var sky: LinearGradient { LinearGradient(colors: [Color(0x35D08F), Color(0x4F9BF5)], startPoint: .topLeading, endPoint: .bottomTrailing) }
    var body: some View {
        if family == .accessoryRectangular {
            HStack(spacing: 4) {
                NimboPicture(mood: "happy").frame(width: 68)
                Text(verbatim: now.say("crave", "I\u{2019}m craving")).font(.system(size: 21, weight: .bold, design: .rounded))
                    .foregroundStyle(mode == .fullColor ? Color(0x0B2A33) : .white).lineLimit(1).minimumScaleFactor(0.6)
                Spacer(minLength: 0)
            }
            .frame(maxHeight: .infinity).padding(.horizontal, shown ? 0 : 8)
            .background { if !shown, mode == .fullColor { RoundedRectangle(cornerRadius: 18, style: .continuous).fill(sky) } }
            .containerBackground(for: .widget) { sky }
            .widgetURL(URL(string: "nimbo://go/crave"))
            .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        } else {
            FaceButton(now: now, look: .help)
        }
    }
}
