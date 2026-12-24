import SwiftUI
import WidgetKit

/// What can sit on the watch face and in the Smart Stack.
@main
struct NimboWatchWidgets: WidgetBundle {
    var body: some Widget {
        FaceWindow()
        FacePuff()
        FaceSession()
        FaceHelp()
    }
}

/// The next window, with Nimbo inside the ring
struct FaceWindow: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-next", provider: Clock()) { FaceWindowView(now: $0) }
            .configurationDisplayName("Next window")
            .description("When your next window opens. A tap opens Nimbo.")
            .supportedFamilies([.accessoryCircular, .accessoryRectangular, .accessoryCorner, .accessoryInline])
    }
}

struct FacePuff: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-puff", provider: Clock()) { FaceButton(now: $0, word: "+1", icon: nil, link: "add1") }
            .configurationDisplayName("Add a puff")
            .description("Tap it, then hold the screen to add a puff.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

struct FaceSession: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-session", provider: Clock()) { FaceButton(now: $0, word: nil, icon: "cloud.fill", link: "adds") }
            .configurationDisplayName("Log a session")
            .description("How many puffs, and how it felt.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
    }
}

struct FaceHelp: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "face-help", provider: Clock()) { FaceButton(now: $0, word: nil, icon: "wind", link: "crave") }
            .configurationDisplayName("Craving help")
            .description("Breathe with Nimbo.")
            .supportedFamilies([.accessoryCircular, .accessoryCorner])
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
            case .accessoryInline: inline
            case .accessoryRectangular: wide
            case .accessoryCorner:
                NimboPicture(mood: "wave").scaleEffect(1.3)
                    .widgetLabel { bar }
            default: round
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .containerBackground(.clear, for: .widget)
    }

    private var open: Bool { now.status.map { $0.quit != nil || $0.isOpen(now.date) } ?? true }
    @ViewBuilder private var bar: some View {
        if let st = now.status, !open { ProgressView(value: st.progress(now.date)).tint(Color(0x5DB4F0)) } else { Text(now.say("open", "Your window is open")) }
    }
    @ViewBuilder private var inline: some View {
        if let st = now.status, !open { Text("\(Image(systemName: "cloud.fill")) \(st.next, style: .time)") } else { Text(verbatim: "Nimbo") }
    }
    private var round: some View {
        ZStack {
            Circle().stroke(.white.opacity(0.22), lineWidth: 4).padding(2)
            Circle().trim(from: 0, to: now.status?.progress(now.date) ?? 1)
                .stroke(open ? Color(0x3DDC97) : Color(0x5DB4F0), style: StrokeStyle(lineWidth: 4, lineCap: .round))
                .rotationEffect(.degrees(-90)).padding(2).widgetAccentable()
            NimboPicture(mood: open ? "wave" : "breathe").scaleEffect(1.06).padding(4)
        }
    }
    @ViewBuilder private var wide: some View {
        if let st = now.status {
            HStack(spacing: 6) {
                NimboPicture(mood: open ? "wave" : "breathe").scaleEffect(1.25).frame(width: 58, height: 58)
                VStack(alignment: .leading, spacing: 0) {
                    if let quit = st.quit {
                        Text(now.say("free", "Vape-free")).font(.system(size: 13, weight: .semibold))
                        Text(quit, style: .relative).font(.system(size: 18, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.6).widgetAccentable()
                    } else if open {
                        Text(now.say("open", "Your window is open")).font(.system(size: 16, weight: .heavy, design: .rounded)).lineLimit(2).minimumScaleFactor(0.6).widgetAccentable()
                    } else {
                        Text(now.say("at", "Next window")).font(.system(size: 13, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
                        Text(st.next, style: .time).font(.system(size: 23, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.6).widgetAccentable()
                    }
                    if st.quit == nil { Text(now.count).font(.system(size: 13, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7).opacity(0.8) }
                }
                .frame(maxWidth: .infinity, alignment: .leading)
            }
        } else {
            Text("Open Nimbo on your iPhone once").font(.system(size: 14, weight: .semibold))
        }
    }
}

struct FaceButton: View {
    var now: Moment
    var word: String?
    var icon: String?
    var link: String
    var body: some View {
        ZStack {
            AccessoryWidgetBackground()
            Group {
                if let icon { Image(systemName: icon).font(.system(size: 21, weight: .heavy)) } else { Text(verbatim: word ?? "").font(.system(size: 20, weight: .heavy, design: .rounded)) }
            }
            .widgetAccentable()
        }
        .widgetURL(URL(string: "nimbo://go/" + link))
        .environment(\.layoutDirection, .leftToRight)
        .containerBackground(.clear, for: .widget)
    }
}
