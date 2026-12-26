import AppIntents
import SwiftUI
import WidgetKit

@main
struct NimboWidgets: WidgetBundle {
    var body: some Widget {
        LiveWidget()
        HomeWidget()
        QuickWidget()
        NextWidget()
        TodayWidget()
        RingWidget()
        LockLogWidget()
        LockPuffWidget()
        LockSessionWidget()
        LogControl()
        SessionControl()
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
            .configurationDisplayName("Your wait")
            .description("See until when to wait. Each tap adds one puff.")
            .supportedFamilies([.systemSmall, .systemMedium])
    }
}

struct HomeView: View {
    var now: Moment
    var drawn: WidgetFamily? = nil // only for the pictures in Tests
    @Environment(\.widgetFamily) private var real
    private var family: WidgetFamily { drawn ?? real }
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
                Text(say("open", "You reached your wait")).font(title(big * 0.68, now.lang)).foregroundStyle(look.text)
                    .lineLimit(2).minimumScaleFactor(0.6).fixedSize(horizontal: false, vertical: true)
                Text(count).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft)
            } else {
                Text(st.n >= st.limit ? say("max", "That’s your limit for today") : say("until", "Wait until"))
                    .font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft).lineLimit(1).minimumScaleFactor(0.65)
                Text(verbatim: clock(st.next, now.lang, now: now.date))
                    .font(title(big, now.lang)).foregroundStyle(look.text)
                    .lineLimit(1).minimumScaleFactor(0.5)
                    .environment(\.layoutDirection, .leftToRight)
                    .frame(maxWidth: .infinity, alignment: .leading)
                Text(count).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft).lineLimit(1)
            }
        }
    }
}

// MARK: Quick log, Home Screen

/// Made of buttons: a puff, two, three, or a whole session, without opening Nimbo.
struct QuickWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "quick", provider: Clock()) { QuickView(now: $0) }
            .configurationDisplayName("Quick log")
            .description("Add a puff or a whole session with one tap.")
            .supportedFamilies([.systemSmall, .systemMedium])
    }
}

struct QuickView: View {
    var now: Moment
    var drawn: WidgetFamily? = nil // only for the pictures in Tests
    @Environment(\.widgetFamily) private var real
    private var family: WidgetFamily { drawn ?? real }
    @Environment(\.colorScheme) private var scheme
    private var look: Look { Look(dark: scheme == .dark) }
    private var wide: Bool { family != .systemSmall }

    var body: some View {
        Group {
            if let st = now.status {
                VStack(alignment: .leading, spacing: 0) {
                    HStack(spacing: wide ? 10 : 4) {
                        if wide { NimboPicture(mood: st.undo == nil ? "wave" : "happy").frame(width: 62, height: 62).padding(.vertical, -6) }
                        VStack(alignment: .leading, spacing: 2) {
                            Text(now.puffs(st.puffs)).font(title(wide ? 22 : 17, now.lang)).contentTransition(.numericText())
                                .foregroundStyle(look.text).lineLimit(1).minimumScaleFactor(0.55)
                            Text(now.count).font(.system(size: 13, weight: .semibold)).foregroundStyle(look.soft).lineLimit(1).minimumScaleFactor(0.7)
                        }
                        .frame(maxWidth: .infinity, alignment: .leading)
                        if st.undo != nil { undo }
                    }
                    Spacer(minLength: 4)
                    if wide {
                        HStack(spacing: 8) {
                            plus(1).frame(width: 62); plus(2).frame(width: 62); plus(3).frame(width: 62)
                            session
                        }
                    } else {
                        VStack(spacing: 7) {
                            HStack(spacing: 7) { plus(1); plus(2) }
                            session
                        }
                    }
                }
            } else {
                Text("Open Nimbo to start").font(.system(size: 14, weight: .semibold)).multilineTextAlignment(.center).foregroundStyle(look.text)
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .containerBackground(for: .widget) { look.sky }
    }

    private var undo: some View {
        Button(intent: UndoPuff()) {
            Group {
                if wide {
                    Text(now.say("undo", "Undo")).font(.system(size: 14, weight: .bold)).padding(.horizontal, 14)
                } else {
                    Image(systemName: "arrow.uturn.backward").font(.system(size: 14, weight: .heavy)).frame(width: 34)
                }
            }
            .foregroundStyle(look.text).frame(minHeight: 34).background(look.card, in: Capsule())
        }
        .buttonStyle(.plain)
        .accessibilityLabel(now.say("undo", "Undo"))
    }
    private func plus(_ n: Int) -> some View {
        Button(intent: AddPuffs(n)) {
            Text(verbatim: "+\(n)").font(.system(size: wide ? 21 : 19, weight: .heavy, design: .rounded)).foregroundStyle(look.text)
                .frame(maxWidth: .infinity, minHeight: wide ? 54 : 42).background(look.card, in: Capsule())
                .environment(\.layoutDirection, .leftToRight)
        }
        .buttonStyle(.plain)
        .accessibilityLabel(now.puffs(n))
    }
    private var session: some View {
        Button(intent: LogSession()) {
            Text(now.say("sess", "Session")).font(.system(size: wide ? 17 : 16, weight: .bold)).foregroundStyle(.white)
                .lineLimit(1).minimumScaleFactor(0.7).padding(.horizontal, 12)
                .frame(maxWidth: .infinity, minHeight: wide ? 54 : 42).background(look.log, in: Capsule())
        }
        .buttonStyle(.plain)
        .accessibilityLabel(now.say("qlog", "Log a session"))
    }
}

// MARK: Lock Screen

/// Two slots wide: the hour of the next window, with the wait filling up under it.
struct NextWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-next", provider: Clock()) { NextView(now: $0) }
            .configurationDisplayName("Your wait")
            .description("Until when to wait. A tap opens Nimbo.")
            .supportedFamilies([.accessoryRectangular])
    }
}

/// Two slots wide: today's puffs, sessions and nicotine.
struct TodayWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-today", provider: Clock()) { TodayView(now: $0) }
            .configurationDisplayName("Today")
            .description("Today’s puffs and sessions. A tap opens Nimbo.")
            .supportedFamilies([.accessoryRectangular])
    }
}

/// One slot: the same hour inside a ring.
struct RingWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock", provider: Clock()) { RingView(now: $0) }
            .configurationDisplayName("Ring")
            .description("Until when to wait. A tap opens Nimbo.")
            .supportedFamilies([.accessoryCircular])
    }
}

/// The frame every Lock Screen widget sits in. The ones that show the time or the day only open Nimbo;
/// only the ones made of buttons, below, can log.
struct LockFrame<Content: View>: View {
    var now: Moment
    @ViewBuilder var content: Content
    var body: some View {
        Group {
            if now.status == nil {
                Text("Open Nimbo to start").font(.system(size: 14, weight: .semibold))
            } else {
                content
            }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .containerBackground(.clear, for: .widget)
    }
}

private func small(_ t: String) -> some View {
    Text(t).font(.system(size: 13, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.65)
}
private func big(_ t: Text, _ size: CGFloat = 25) -> some View {
    t.font(.system(size: size, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.55).widgetAccentable()
}

struct NextView: View {
    var now: Moment
    var body: some View {
        LockFrame(now: now) {
            if let st = now.status {
                VStack(alignment: .leading, spacing: 1) {
                    if let quit = st.quit {
                        small(now.say("free", "Vape-free"))
                        big(Text(quit, style: .relative), 20)
                    } else if st.isOpen(now.date) {
                        big(Text(now.say("open", "You reached your wait")), 18)
                        bar { ProgressView(value: 1.0) }
                    } else {
                        small(now.say("until", "Wait until"))
                        big(Text(verbatim: clock(st.next, now.lang, now: now.date)))
                        bar { ProgressView(timerInterval: (st.last ?? now.date)...st.next, countsDown: false) { EmptyView() } currentValueLabel: { EmptyView() } }
                    }
                }
                .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
            }
        }
    }
    private func bar(@ViewBuilder _ p: () -> some View) -> some View {
        p().progressViewStyle(.linear).tint(Color.primary).padding(.top, 2)
    }
}

struct TodayView: View {
    var now: Moment
    var body: some View {
        LockFrame(now: now) {
            if let st = now.status {
                VStack(alignment: .leading, spacing: 0) {
                    big(Text(now.puffs(st.puffs)), 23)
                    small(now.count)
                    if let mg = st.nicotine { small(String(format: now.say("nic", "%1$@ mg of nic"), amount(mg))) }
                }
                .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
            }
        }
    }
    private func amount(_ x: Double) -> String {
        x.formatted(.number.precision(.fractionLength(0...(x >= 10 ? 0 : 1))).locale(Locale(identifier: ["fr", "es"].contains(now.lang) ? now.lang : "en")))
    }
}

struct RingView: View {
    var now: Moment
    var body: some View {
        LockFrame(now: now) {
            if let st = now.status {
                ZStack {
                    AccessoryWidgetBackground()
                    Circle().stroke(.primary.opacity(0.25), lineWidth: 5).padding(3)
                    Circle().trim(from: 0, to: st.progress(now.date))
                        .stroke(.primary, style: StrokeStyle(lineWidth: 5, lineCap: .round))
                        .rotationEffect(.degrees(-90)).padding(3).widgetAccentable()
                    if st.quit != nil || st.isOpen(now.date) {
                        Image(systemName: "checkmark").font(.system(size: 20, weight: .heavy))
                    } else {
                        Text(verbatim: clock(st.next, now.lang, now: now.date)).font(.system(size: 15, weight: .heavy, design: .rounded))
                            .lineLimit(1).minimumScaleFactor(0.5).padding(.horizontal, 9)
                    }
                }
            }
        }
    }
}

// MARK: Quick log, Lock Screen

/// Two slots wide, the longest there is: +1, +2 and a session.
struct LockLogWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-log", provider: Clock()) { LockLogView(now: $0) }
            .configurationDisplayName("Quick log")
            .description("Add a puff or a whole session with one tap.")
            .supportedFamilies([.accessoryRectangular])
    }
}

/// One slot: one puff.
struct LockPuffWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-puff", provider: Clock()) { LockButton(now: $0, whole: false) }
            .configurationDisplayName("Add a puff")
            .description("Adds one puff to Nimbo without opening it.")
            .supportedFamilies([.accessoryCircular])
    }
}

/// One slot: a session.
struct LockSessionWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "lock-session", provider: Clock()) { LockButton(now: $0, whole: true) }
            .configurationDisplayName("Log a session")
            .description("Logs your usual session without opening Nimbo.")
            .supportedFamilies([.accessoryCircular])
    }
}

struct LockLogView: View {
    var now: Moment
    var body: some View {
        LockFrame(now: now) {
            if let st = now.status {
                VStack(spacing: 5) {
                    HStack(spacing: 6) {
                        Text(now.puffs(st.puffs)).font(.system(size: 15, weight: .heavy, design: .rounded)).contentTransition(.numericText())
                            .lineLimit(1).minimumScaleFactor(0.65).widgetAccentable()
                            .frame(maxWidth: .infinity, alignment: .leading)
                        if st.undo != nil {
                            Button(intent: UndoPuff()) {
                                Text(now.say("undo", "Undo")).font(.system(size: 14, weight: .bold)).underline().padding(.leading, 14).contentShape(Rectangle())
                            }
                            .buttonStyle(.plain)
                        }
                    }
                    .frame(height: 21)
                    HStack(spacing: 5) {
                        Button(intent: AddPuffs(1)) { key("+1").frame(width: 45) }.buttonStyle(.plain).accessibilityLabel(now.puffs(1))
                        Button(intent: AddPuffs(2)) { key("+2").frame(width: 45) }.buttonStyle(.plain).accessibilityLabel(now.puffs(2))
                        Button(intent: LogSession()) { key(now.say("sess", "Session")) }.buttonStyle(.plain).accessibilityLabel(now.say("qlog", "Log a session"))
                    }
                }
            }
        }
    }
    private func key(_ t: String) -> some View {
        Text(verbatim: t).font(.system(size: 16, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.6)
            .padding(.horizontal, 6).frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(.primary.opacity(0.22), in: Capsule()).contentShape(Capsule())
            .environment(\.layoutDirection, .leftToRight)
    }
}

/// The small round button, with today's number under the sign. Right after a tap it shows a tick.
struct LockButton: View {
    var now: Moment
    var whole: Bool
    var body: some View {
        LockFrame(now: now) {
            if let st = now.status {
                if whole {
                    Button(intent: LogSession()) { face("cloud.fill", st.n, just(st)) }.buttonStyle(.plain).accessibilityLabel(now.say("qlog", "Log a session"))
                } else {
                    Button(intent: AddPuff()) { face(nil, st.puffs, just(st)) }.buttonStyle(.plain).accessibilityLabel(now.say("add", "Add a puff"))
                }
            }
        }
    }
    private func just(_ st: Status) -> Bool { st.undo != nil && now.date.timeIntervalSince(st.last ?? .distantPast) < 20 }
    private func face(_ icon: String?, _ n: Int, _ done: Bool) -> some View {
        ZStack {
            AccessoryWidgetBackground()
            VStack(spacing: 0) {
                Group {
                    if done { Image(systemName: "checkmark") } else if let icon { Image(systemName: icon) } else { Text(verbatim: "+1") }
                }
                .font(.system(size: icon == nil || done ? 22 : 19, weight: .heavy, design: .rounded)).frame(height: 25).widgetAccentable()
                Text(verbatim: "\(n)").font(.system(size: 13, weight: .bold, design: .rounded)).contentTransition(.numericText()).opacity(0.8)
            }
        }
        .contentShape(Circle())
        .environment(\.layoutDirection, .leftToRight)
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

/// A whole session, for the same places
struct SessionControl: ControlWidget {
    var body: some ControlWidgetConfiguration {
        StaticControlConfiguration(kind: "log-session") {
            ControlWidgetButton(action: LogSession()) {
                Label("Log a session", systemImage: "cloud.fill")
            }
        }
        .displayName("Log a session")
        .description("Logs your usual session without opening Nimbo.")
    }
}
