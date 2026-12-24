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
        StaticConfiguration(kind: "face-log", provider: Clock()) { FaceLogView(now: $0) }
            .configurationDisplayName("Quick log")
            .description("Tap, then hold the screen to log a puff or a session.")
            .supportedFamilies([.accessoryRectangular])
    }
}

struct FacePuff: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-puff", provider: Clock()) { FaceButton(now: $0, look: .puff) }
            .configurationDisplayName("Add a puff")
            .description("Tap it, then hold the screen to add a puff.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

struct FaceSession: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-session", provider: Clock()) { FaceButton(now: $0, look: .session) }
            .configurationDisplayName("Log a session")
            .description("Tap it, hold the screen, then add the puffs and your mood.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

struct FaceHelp: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-help", provider: Clock()) { FaceButton(now: $0, look: .help) }
            .configurationDisplayName("Craving help")
            .description("Breathe with Nimbo.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

// MARK: Look

private let skyColors = [Color(0x9AD2F5), Color(0xE4F3FC)]

/// A quiet sea, `level` of the height
struct Sea: Shape {
    var level: Double
    var shift = 0.0
    func path(in r: CGRect) -> Path {
        let y = r.height * (1 - level), a = min(4, r.height * 0.05)
        return Path { p in
            p.move(to: CGPoint(x: 0, y: r.height))
            for x in stride(from: 0.0, through: r.width + 2, by: 2) { p.addLine(to: CGPoint(x: x, y: y + sin(x / r.width * 4 * .pi + shift) * a)) }
            p.addLine(to: CGPoint(x: r.width + 2, y: r.height))
            p.closeSubpath()
        }
    }
}

/// The sky, with water that rises while you wait
struct SeaSky: View {
    var level: Double
    var body: some View {
        ZStack {
            LinearGradient(colors: skyColors, startPoint: .top, endPoint: .bottom)
            if level > 0 {
                Sea(level: level + 0.06, shift: 1.6).fill(Color(0x79C2F6).opacity(0.75))
                Sea(level: level).fill(Color(0x3E9FEC))
            }
        }
    }
}

/// In the Smart Stack the system draws the card. A watch face doesn't, so the card is drawn here
private struct Card: ViewModifier {
    var level: Double
    var always: Bool
    @Environment(\.showsWidgetContainerBackground) private var shown
    @Environment(\.widgetRenderingMode) private var mode
    func body(content: Content) -> some View {
        content
            .background { if mode == .fullColor, always || !shown { SeaSky(level: level).clipShape(RoundedRectangle(cornerRadius: 18, style: .continuous)) } }
            .containerBackground(for: .widget) { SeaSky(level: level) }
    }
}

struct FaceWindowView: View {
    var now: Moment
    var drawn: WidgetFamily? = nil // only for checking the pictures
    @Environment(\.widgetFamily) private var here
    @Environment(\.widgetRenderingMode) private var mode
    @Environment(\.showsWidgetContainerBackground) private var shown
    private var family: WidgetFamily { drawn ?? here }

    var body: some View {
        Group {
            switch family {
            case .accessoryInline: inline.containerBackground(.clear, for: .widget)
            case .accessoryRectangular: wide.modifier(Card(level: open ? 0.24 : 0.2 + 0.42 * progress, always: drawn != nil))
            case .accessoryCorner:
                NimboPicture(mood: "wave").scaleEffect(1.3)
                    .widgetLabel { bar }.containerBackground(.clear, for: .widget)
            default: round.containerBackground(.clear, for: .widget)
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
    }

    private var open: Bool { now.status.map { $0.quit != nil || $0.isOpen(now.date) } ?? true }
    private var progress: Double { now.status?.progress(now.date) ?? 1 }
    private var ink: Color { mode == .fullColor ? Color(0x0F2B33) : .primary }

    @ViewBuilder private var bar: some View {
        if now.status != nil, !open { ProgressView(value: progress).tint(Color(0x5DB4F0)) } else { Text(now.say("open", "Your window is open")) }
    }
    @ViewBuilder private var inline: some View {
        if let st = now.status, !open { Text("\(Image(systemName: "cloud.fill")) \(st.next, style: .time)") } else { Text(verbatim: "Nimbo") }
    }

    /// The time left inside a thick ring, or Nimbo when the window is open
    private var round: some View {
        GeometryReader { g in
            let w = min(g.size.width, g.size.height), line = w * 0.115
            ZStack {
                Circle().fill(mode == .fullColor ? Color(0x10222E) : .clear)
                Circle().stroke(.white.opacity(0.2), lineWidth: line).padding(line / 2)
                Circle().trim(from: 0, to: progress)
                    .stroke(open ? Color(0x3DDC97) : Color(0x5DB4F0), style: StrokeStyle(lineWidth: line, lineCap: .round))
                    .rotationEffect(.degrees(-90)).padding(line / 2).widgetAccentable()
                if let st = now.status, !open {
                    Text(left(st)).font(.system(size: w * 0.31, weight: .heavy, design: .rounded)).monospacedDigit().foregroundStyle(.white)
                        .lineLimit(1).minimumScaleFactor(0.5).frame(width: w * 0.68)
                        .environment(\.layoutDirection, .leftToRight)
                } else {
                    NimboPicture(mood: "wave").scaleEffect(1.12).padding(line)
                }
            }
            .frame(width: g.size.width, height: g.size.height)
        }
    }
    /// 1:12 — the timeline brings a fresh one every few minutes
    private func left(_ st: Status) -> String {
        let m = max(1, Int((st.next.timeIntervalSince(now.date) / 60).rounded(.up)))
        return "\(m / 60):" + String(format: "%02d", m % 60)
    }

    @ViewBuilder private var wide: some View {
        if let st = now.status {
            HStack(spacing: 0) {
                VStack(alignment: .leading, spacing: -1) {
                    if let quit = st.quit {
                        small(now.say("free", "Vape-free"))
                        big(Text(quit, style: .relative))
                    } else if open {
                        big(Text(now.say("open", "Your window is open")), 19, 2)
                    } else {
                        small(now.say("wait", "Next window in"))
                        big(Text(timerInterval: now.date...max(now.date, st.next), countsDown: true).monospacedDigit(), 25)
                            .environment(\.layoutDirection, .leftToRight)
                    }
                    Spacer(minLength: 0)
                    if st.quit == nil {
                        Text(now.count).font(.system(size: 13, weight: .bold)).lineLimit(1).minimumScaleFactor(0.7)
                            .foregroundStyle(mode == .fullColor ? .white : .secondary)
                    }
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                NimboPicture(mood: open ? "cheer" : "wave").scaleEffect(1.34).frame(width: 60, height: 60)
            }
            .padding(.horizontal, shown && drawn == nil ? 0 : 9).padding(.vertical, shown && drawn == nil ? 0 : 6)
        } else {
            Text("Open Nimbo on your iPhone once").font(.system(size: 15, weight: .bold)).foregroundStyle(ink).frame(maxWidth: .infinity, maxHeight: .infinity)
        }
    }
    private func small(_ t: String) -> some View {
        Text(t).font(.system(size: 13.5, weight: .bold)).foregroundStyle(ink).lineLimit(1).minimumScaleFactor(0.7)
    }
    private func big(_ t: Text, _ size: Double = 21, _ lines: Int = 1) -> some View {
        t.font(.system(size: size, weight: .heavy, design: .rounded)).foregroundStyle(ink).lineLimit(lines).minimumScaleFactor(0.6).widgetAccentable()
    }
}

/// Nimbo and two big buttons. In the Smart Stack each one works by itself; on a watch face the whole widget opens the puff
struct FaceLogView: View {
    var now: Moment
    var drawn = false
    @Environment(\.showsWidgetContainerBackground) private var shown
    @Environment(\.widgetRenderingMode) private var mode

    var body: some View {
        HStack(spacing: 6) {
            NimboPicture(mood: "happy").scaleEffect(1.28).frame(width: 42).frame(maxHeight: .infinity)
            Button(intent: HoldPuff()) { face("+1", 21, [Color(0x4BA9F0), Color(0x1F72C8)]) }.buttonStyle(.plain).frame(width: 48)
                .accessibilityLabel(now.puffs(1))
            Button(intent: HoldSession()) { face(now.say("sess", "Session"), 16, [Color(0xF0604C), Color(0xC93A2B)]) }.buttonStyle(.plain)
                .accessibilityLabel(now.say("qlog", "Log a session"))
        }
        .padding(shown && !drawn ? 0 : 7)
        .modifier(Card(level: 0, always: drawn))
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .widgetURL(URL(string: "nimbo://go/add1"))
    }
    private func face(_ t: String, _ size: Double, _ colors: [Color]) -> some View {
        Text(verbatim: t).font(.system(size: size, weight: .heavy, design: .rounded)).foregroundStyle(.white).lineLimit(1).minimumScaleFactor(0.6)
            .padding(.horizontal, 5).frame(maxWidth: .infinity, maxHeight: .infinity)
            .background { RoundedRectangle(cornerRadius: 15, style: .continuous).fill(mode == .fullColor ? AnyShapeStyle(LinearGradient(colors: colors, startPoint: .top, endPoint: .bottom)) : AnyShapeStyle(.white.opacity(0.25))) }
    }
}

struct FaceButton: View {
    enum Look { case puff, session, help }
    var now: Moment
    var look: Look
    @Environment(\.widgetRenderingMode) private var mode

    var body: some View {
        GeometryReader { g in
            let w = min(g.size.width, g.size.height)
            ZStack {
                if mode == .fullColor { back } else { AccessoryWidgetBackground() }
                switch look {
                case .puff:
                    Text(verbatim: "+1").font(.system(size: w * 0.46, weight: .heavy, design: .rounded)).foregroundStyle(.white)
                        .shadow(color: Color(0x1F72C8).opacity(mode == .fullColor ? 0.9 : 0), radius: 2.5).widgetAccentable()
                case .session:
                    NimboPicture(mood: "happy").frame(width: w, height: w).scaleEffect(1.06).offset(y: w * 0.03)
                case .help:
                    Circle().fill(.white.opacity(0.14)).frame(width: w * 0.84)
                    Circle().fill(.white.opacity(0.16)).frame(width: w * 0.66)
                    NimboPicture(mood: "breathe").frame(width: w * 0.9, height: w * 0.9)
                }
            }
            .frame(width: w, height: w).clipShape(Circle())
            .frame(width: g.size.width, height: g.size.height)
        }
        .widgetURL(URL(string: "nimbo://go/" + (look == .puff ? "add1" : look == .session ? "adds" : "crave")))
        .environment(\.layoutDirection, .leftToRight)
        .containerBackground(.clear, for: .widget)
    }

    @ViewBuilder private var back: some View {
        switch look {
        case .puff:
            ZStack {
                LinearGradient(colors: [Color(0xA9DBFA), Color(0x6DBBF5)], startPoint: .top, endPoint: .bottom)
                Sea(level: 0.58, shift: 1.6).fill(Color(0x4BA4EE).opacity(0.8))
                Sea(level: 0.52).fill(Color(0x1F72C8))
            }
        case .session: LinearGradient(colors: [Color(0xFF8A73), Color(0xD8402F)], startPoint: .top, endPoint: .bottom)
        case .help: RadialGradient(colors: [Color(0x8E7BFF), Color(0x3A2FA6)], center: UnitPoint(x: 0.5, y: 0.42), startRadius: 0, endRadius: 34)
        }
    }
}
