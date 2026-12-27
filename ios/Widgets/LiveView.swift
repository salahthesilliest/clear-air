import ActivityKit
import AppIntents
import SwiftUI
import WidgetKit

/// At the top of the iPhone and on the Lock Screen: today's puffs, the last days, the wait, and a plus.
struct LiveWidget: Widget {
    var body: some WidgetConfiguration {
        ActivityConfiguration(for: NimboLive.self) { context in
            LiveCard(s: context.state)
                .padding(.horizontal, 20).padding(.vertical, 16)
                .activityBackgroundTint(Color(0x0E141A).opacity(0.78))
                .activitySystemActionForegroundColor(.white)
                .widgetURL(URL(string: "nimbo://go/log"))
        } dynamicIsland: { context in
            let s = context.state
            return DynamicIsland {
                DynamicIslandExpandedRegion(.leading) { LiveCount(s: s).padding(.leading, 8) }
                DynamicIslandExpandedRegion(.trailing) { LivePlus(s: s).padding(.trailing, 4) }
                DynamicIslandExpandedRegion(.center) { LiveGraph(s: s, line: 3, filled: true).frame(height: 42).padding(.horizontal, 6).padding(.top, 8) }
                DynamicIslandExpandedRegion(.bottom) { LiveWait(s: s).padding(.horizontal, 8).padding(.top, 8) }
            } compactLeading: {
                LiveDot(size: 23)
            } compactTrailing: {
                LiveRight(s: s)
            } minimal: {
                if s.right == "t" { LiveRing(s: s) } else { Text(verbatim: "\(s.now)").font(.system(size: 14, weight: .bold)).foregroundStyle(.white).minimumScaleFactor(0.6) }
            }
            .widgetURL(URL(string: "nimbo://go/log"))
            .keylineTint(Color(0x34D989))
        }
    }
}

private extension NimboLive.ContentState {
    func say(_ key: String, _ other: String) -> String { txt[key] ?? other }
    /// iOS can draw this again after the day ended
    var over: Bool { Date.now >= day }
    var now: Int { over ? 0 : puffs }
    var graph: [Int] { over ? Array(days.dropFirst()) + [0] : days }
    var reached: Bool { Date.now >= next.addingTimeInterval(-1) || last == nil }
    var tint: Color { up == true && !over ? Color(0xFF9F8F) : Color(0x34D989) }
}

/// Only a sign that a plus is inside: iOS opens the app when this small one is touched
struct LiveDot: View {
    var size: CGFloat
    var body: some View {
        Image(systemName: "plus").font(.system(size: size * 0.52, weight: .heavy)).foregroundStyle(Color(0x04281A))
            .frame(width: size, height: size).background(Color(0x34D989), in: Circle())
    }
}

struct LiveRight: View {
    var s: NimboLive.ContentState
    var body: some View {
        Group {
            switch s.right {
            case "g": LiveGraph(s: s, line: 2.6, filled: false).frame(width: 42, height: 19)
            case "t":
                HStack(spacing: 5) {
                    if !s.reached {
                        Text(timerInterval: Date.now...max(.now, s.next), countsDown: true, showsHours: true)
                            .font(.system(size: 14, weight: .semibold)).monospacedDigit().multilineTextAlignment(.trailing)
                            .lineLimit(1).minimumScaleFactor(0.6).frame(width: s.next.timeIntervalSinceNow > 3599 ? 56 : 44)
                    }
                    LiveRing(s: s)
                }
            default:
                HStack(spacing: 4) {
                    Text(verbatim: "\(s.now)").font(.system(size: 15, weight: .semibold)).monospacedDigit().contentTransition(.numericText(value: Double(s.now)))
                        .animation(.snappy(duration: 0.22), value: s.now)
                    if s.up != nil, !s.over { Image(systemName: s.up == true ? "arrow.up" : "arrow.down").font(.system(size: 11, weight: .heavy)).foregroundStyle(s.tint) }
                }
            }
        }
        .foregroundStyle(.white)
        .environment(\.layoutDirection, .leftToRight)
    }
}

/// The wait as a small circle that fills by itself
struct LiveRing: View {
    var s: NimboLive.ContentState
    var body: some View {
        if s.reached {
            Image(systemName: "checkmark").font(.system(size: 13, weight: .heavy)).foregroundStyle(Color(0x34D989))
        } else {
            ProgressView(timerInterval: (s.last ?? .now)...max(s.last ?? .now, s.next), countsDown: false) { EmptyView() } currentValueLabel: { EmptyView() }
                .progressViewStyle(.circular).tint(Color(0x5DB5F2)).frame(width: 19, height: 19)
        }
    }
}

struct LiveCount: View {
    var s: NimboLive.ContentState
    var body: some View {
        VStack(alignment: .leading, spacing: 1) {
            Text(verbatim: "\(s.now)").font(.system(size: 42, weight: .bold)).monospacedDigit().contentTransition(.numericText(value: Double(s.now))).foregroundStyle(.white)
                .animation(.snappy(duration: 0.22), value: s.now)
                .lineLimit(1).minimumScaleFactor(0.6)
            Text(s.say("ptd", "puffs today")).font(.system(size: 13, weight: .medium)).foregroundStyle(Color(0x9AA7AE)).lineLimit(1).minimumScaleFactor(0.7)
        }
    }
}

struct LivePlus: View {
    var s: NimboLive.ContentState
    var body: some View {
        Button(intent: LivePuff()) { LiveDot(size: 56) }.buttonStyle(.plain).accessibilityLabel(s.say("add", "Add a puff"))
    }
}

/// The last 7 days as one soft line
struct LiveGraph: View {
    var s: NimboLive.ContentState
    var line: CGFloat
    var filled: Bool
    var body: some View {
        ZStack {
            if filled {
                Curve(v: s.graph.map(Double.init), inset: line, closed: true).fill(LinearGradient(colors: [s.tint.opacity(0.45), s.tint.opacity(0)], startPoint: .top, endPoint: .bottom))
            }
            Curve(v: s.graph.map(Double.init), inset: line, closed: false).stroke(s.tint, style: StrokeStyle(lineWidth: line, lineCap: .round, lineJoin: .round))
        }
        .animation(.snappy(duration: 0.3), value: s.graph)
        .accessibilityHidden(true)
    }
}

/// The heights of a line, as numbers SwiftUI can move between
struct Points: VectorArithmetic {
    var v: [Double]
    init(_ v: [Double]) { self.v = v }
    static var zero: Points { Points([]) }
    private static func mix(_ a: Points, _ b: Points, _ f: (Double, Double) -> Double) -> Points {
        Points((0..<max(a.v.count, b.v.count)).map { f($0 < a.v.count ? a.v[$0] : 0, $0 < b.v.count ? b.v[$0] : 0) })
    }
    static func + (a: Points, b: Points) -> Points { mix(a, b, +) }
    static func - (a: Points, b: Points) -> Points { mix(a, b, -) }
    mutating func scale(by k: Double) { v = v.map { $0 * k } }
    var magnitudeSquared: Double { v.reduce(0) { $0 + $1 * $1 } }
}

struct Curve: Shape {
    var v: [Double]
    /// Lets the line move to its new place instead of jumping
    var animatableData: Points {
        get { Points(v) }
        set { v = newValue.v }
    }
    var inset: CGFloat
    var closed: Bool
    func path(in r: CGRect) -> Path {
        var p = Path()
        guard v.count > 1 else { return p }
        let top = CGFloat(max(4, v.max() ?? 0)) * 1.05, low = CGFloat(v.min() ?? 0) * 0.55
        let pts = v.enumerated().map { i, n in
            CGPoint(x: r.minX + inset + CGFloat(i) * (r.width - 2 * inset) / CGFloat(v.count - 1),
                    y: r.maxY - inset - (CGFloat(n) - low) / (top - low) * (r.height - 2 * inset))
        }
        p.move(to: pts[0])
        for i in 1..<pts.count {
            let a = pts[i - 1], b = pts[i], m = (a.x + b.x) / 2
            p.addCurve(to: b, control1: CGPoint(x: m, y: a.y), control2: CGPoint(x: m, y: b.y))
        }
        if closed {
            p.addLine(to: CGPoint(x: pts[pts.count - 1].x, y: r.maxY))
            p.addLine(to: CGPoint(x: pts[0].x, y: r.maxY))
            p.closeSubpath()
        }
        return p
    }
}

/// Until when to wait, with the wait filling up. Right after a tap: how many were added, and Undo
struct LiveWait: View {
    var s: NimboLive.ContentState
    /// A little before the moment iOS draws it again, so "Undo" is gone by then
    private var undo: Bool { s.added > 0 && Live.batch != nil }

    var body: some View {
        Group {
            if undo {
                HStack {
                    Text(s.say("added", "+\(s.added)")).font(.system(size: 14, weight: .semibold)).foregroundStyle(.white).contentTransition(.numericText()).lineLimit(1)
                    Spacer(minLength: 8)
                    Button(intent: LiveUndo()) {
                        Label(s.say("undo", "Undo"), systemImage: "arrow.uturn.backward").font(.system(size: 14, weight: .semibold)).foregroundStyle(.white)
                            .padding(.horizontal, 15).frame(height: 32).background(.white.opacity(0.18), in: Capsule())
                    }
                    .buttonStyle(.plain)
                }
                .transition(.opacity)
            } else {
                VStack(spacing: 7) {
                    HStack(spacing: 8) {
                        if s.reached {
                            Text(s.say("open", "You reached your wait")).foregroundStyle(.white)
                            Spacer(minLength: 0)
                        } else {
                            (Text(s.say("until", "Wait until") + " ") + Text(clock(s.next, s.lang)).foregroundStyle(.white).bold())
                            Spacer(minLength: 0)
                            LiveLeft(s: s)
                        }
                    }
                    .font(.system(size: 13, weight: .medium)).foregroundStyle(Color(0xC9D3D8)).lineLimit(1).minimumScaleFactor(0.75)
                    Group {
                        if s.reached {
                            Capsule().fill(Color(0x34D989))
                        } else {
                            ProgressView(timerInterval: (s.last ?? .now)...max(s.last ?? .now, s.next), countsDown: false) { EmptyView() } currentValueLabel: { EmptyView() }
                                .progressViewStyle(.linear).tint(Color(0x34D989))
                        }
                    }
                    .frame(height: 5)
                }
            }
        }
        .frame(height: 34)
        .animation(.easeOut(duration: 0.18), value: undo)
        .environment(\.locale, Locale(identifier: s.lang == "ar" ? "ar@numbers=latn" : s.lang)) // the language of Nimbo, not of the iPhone
        .environment(\.layoutDirection, .leftToRight)
    }
}

/// "58m left", counted by iOS
struct LiveLeft: View {
    var s: NimboLive.ContentState
    var body: some View {
        let parts = s.say("left", "%1$@ left").components(separatedBy: "%1$@")
        let time = Text(.currentDate, format: .offset(to: s.next, allowedFields: [.day, .hour, .minute], maxFieldCount: 2, sign: .never))
        return Text(parts.first ?? "") + time + Text(parts.count > 1 ? parts[1] : "")
    }
}

/// The Lock Screen
struct LiveCard: View {
    var s: NimboLive.ContentState
    var body: some View {
        VStack(spacing: 8) {
            HStack(spacing: 14) {
                LiveCount(s: s)
                LiveGraph(s: s, line: 3, filled: true).frame(height: 42)
                LivePlus(s: s)
            }
            LiveWait(s: s)
        }
        .environment(\.layoutDirection, .leftToRight)
    }
}
