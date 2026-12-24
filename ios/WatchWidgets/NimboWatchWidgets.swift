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

/// Two plain buttons. In the Smart Stack each one works by itself; on a watch face the whole widget opens the puff
struct FaceLogView: View {
    var now: Moment

    var body: some View {
        HStack(spacing: 7) {
            Button(intent: HoldPuff()) { key("+1", 25, blue) }.buttonStyle(.plain).frame(width: 66)
                .accessibilityLabel(now.puffs(1))
            Button(intent: HoldSession()) { key(now.say("sess", "Session"), 18, .white) }.buttonStyle(.plain)
                .accessibilityLabel(now.say("qlog", "Log a session"))
        }
        .containerBackground(for: .widget) { Color.black }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .widgetURL(URL(string: "nimbo://go/add1"))
    }
    private func key(_ t: String, _ size: Double, _ color: Color) -> some View {
        Text(verbatim: t).font(.system(size: size, weight: .bold, design: .rounded)).foregroundStyle(color).lineLimit(1).minimumScaleFactor(0.6)
            .widgetAccentable().padding(.horizontal, 6).frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(.white.opacity(0.13), in: RoundedRectangle(cornerRadius: 18, style: .continuous))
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
