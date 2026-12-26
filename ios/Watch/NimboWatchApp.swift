import SwiftUI
import WatchKit
import WidgetKit

@main
struct NimboWatchApp: App {
    @StateObject private var nimbo = WatchModel()
    @Environment(\.scenePhase) private var phase

    var body: some Scene {
        WindowGroup {
            WatchRoot(nimbo: nimbo)
                // a tap on a button of the watch face opens nimbo://go/add1, adds or crave
                .onOpenURL { nimbo.open($0) }
                .onChange(of: phase) { _, now in if now == .active { nimbo.refresh() } else if now == .background { WatchLink.later() } }
        }
        // what was logged on the long widget goes to the iPhone even if nobody opens Nimbo
        .backgroundTask(.appRefresh("send")) { await WatchLink.settle(); await WatchLink.later() }
    }
}

enum Page: Hashable { case log, calm, today }

/// The screen that fills with water while you hold it
struct Hold {
    static let time = 1.1
    var began = Date.now
    var down: Date?
    var up: Date?
    var from = 0.0
    var done: Date?
    var title = ""
    var whole = false // a session, not one puff

    func level(_ now: Date) -> Double {
        if done != nil { return 1 }
        if let down { return min(1, from + (1 - from) * now.timeIntervalSince(down) / Hold.time) }
        if let up { return max(0, from - now.timeIntervalSince(up) / 0.4) }
        return 0
    }
}

@MainActor
final class WatchModel: ObservableObject {
    @Published var page = Page.log
    @Published var beat = 0
    @Published var hold: Hold?
    @Published var asking = false // the session page
    @Published var breath = Date.now // when this breathing began
    private var ticks: Task<Void, Never>?
    var kept: QuickLog? // the session whose details are being asked

    init() {
        #if DEBUG
        // only for the pictures taken on the simulator
        if let shot = ProcessInfo.processInfo.environment["NIMBO_SHOT"] {
            struct Words: Decodable { var txt: [String: String]; var puff: [String]; var lang: String }
            var snap = Moment.sample.snap
            if let b = ProcessInfo.processInfo.environment["NIMBO_WORDS"].flatMap({ Data(base64Encoded: $0) }), let w = try? JSONDecoder().decode(Words.self, from: b) {
                snap?.txt = w.txt
                snap?.puff = w.puff
                snap?.lang = w.lang
            }
            Store.write("snap", snap)
            Store.latest = nil
            Store.logs = []
            if shot == "calm" { page = .calm } else if shot == "today" { page = .today } else if shot == "logged" { Store.add(1) }
        }
        #endif
        WatchLink.shared.changed = { [weak self] in self?.beat += 1 }
        Store.tell = { await WatchLink.settle() }
        WatchLink.shared.start()
    }

    func refresh() {
        beat += 1
        WatchLink.shared.send()
    }

    // MARK: Hold to add a puff

    func press() {
        guard hold?.done == nil, hold?.down == nil else { return }
        let now = Date.now
        var next = hold ?? Hold()
        next.from = next.level(now)
        next.down = now
        next.up = nil
        hold = next
        ticks?.cancel()
        ticks = Task {
            // light taps that come closer together while the water rises
            for wait in [0.0, 0.27, 0.22, 0.18, 0.14, 0.11, 0.08] {
                try? await Task.sleep(for: .seconds(wait))
                if Task.isCancelled { return }
                WKInterfaceDevice.current().play(.click)
            }
        }
    }

    func release() {
        guard var next = hold, next.done == nil, next.down != nil else { return }
        let now = Date.now
        next.from = next.level(now)
        next.down = nil
        next.up = now
        hold = next
        ticks?.cancel()
    }

    /// Held long enough. A session is kept right away, then the watch asks for the details, like on the iPhone
    func held() {
        guard let now = hold, now.done == nil else { return }
        guard now.whole else {
            Store.add(1)
            full(Moment.current().puffs(1))
            return
        }
        kept = Store.add(Store.snap?.usual ?? 5, full: true)
        full(Moment.current().puffs(Store.snap?.usual ?? 5), stay: false)
        ticks = Task {
            try? await Task.sleep(for: .seconds(0.75))
            if Task.isCancelled { return }
            asking = true
            try? await Task.sleep(for: .seconds(0.5))
            if !Task.isCancelled { hold = nil }
        }
    }

    /// One quick tap inside the app
    func add(_ puffs: Int) {
        Store.add(puffs)
        WKInterfaceDevice.current().play(.success)
        sent()
    }

    /// The details of the session that was just logged
    func session(puffs: Int, mood: Int?, trig: [String]) {
        if let kept { Store.swap(kept, puffs: puffs, mood: mood, trig: trig.isEmpty ? nil : trig) } else { Store.add(puffs, mood: mood, trig: trig.isEmpty ? nil : trig, full: true) }
        kept = nil
        asking = false
        hold = nil
        full(Moment.current().puffs(puffs))
    }

    /// The screen is full: it says what was logged, then makes room
    private func full(_ title: String, stay: Bool = true) {
        ticks?.cancel()
        var next = hold ?? Hold()
        next.down = nil
        next.done = .now
        next.title = title
        hold = next
        page = .log
        WKInterfaceDevice.current().play(.success)
        sent()
        guard stay else { return }
        ticks = Task {
            try? await Task.sleep(for: .seconds(1.9))
            if !Task.isCancelled { hold = nil }
        }
    }

    func close() {
        ticks?.cancel()
        hold = nil
    }

    func undo() {
        Store.undo()
        WKInterfaceDevice.current().play(.click)
        sent()
    }
    private func sent() {
        beat += 1
        Store.refresh()
        WatchLink.shared.send()
    }

    func open(_ url: URL) {
        guard url.scheme == "nimbo", url.host() == "go" else { return }
        switch url.lastPathComponent {
        case "add1" where Store.snap != nil: page = .log; asking = false; hold = nil; add(1) // one tap, one puff
        case "hold1" where Store.snap != nil: page = .log; asking = false; hold = Hold()
        case "adds" where Store.snap != nil: page = .log; asking = false; kept = nil; hold = Hold(whole: true)
        case "crave": asking = false; hold = nil; page = .calm
        case "today": page = .today
        default: page = .log
        }
    }
}

struct WatchRoot: View {
    @ObservedObject var nimbo: WatchModel
    private let sky = LinearGradient(colors: [Color(0x4FA9E8), Color(0x9AD2F5), Color(0xD9EEFA)], startPoint: .top, endPoint: .bottom)

    var body: some View {
        let lang = Store.snap?.lang ?? "en", calm = nimbo.page == .calm && nimbo.hold == nil && !nimbo.asking
        Group {
            if Store.snap == nil {
                VStack(spacing: 6) {
                    BigNimbo(mood: "wave")
                    Text("Open Nimbo on your iPhone once").font(.system(size: 15, weight: .semibold)).multilineTextAlignment(.center).foregroundStyle(Color(0x0F2B33))
                }
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background(sky.ignoresSafeArea())
            } else {
                ZStack {
                    TabView(selection: $nimbo.page) {
                        LogPage(nimbo: nimbo).containerBackground(sky, for: .tabView).tag(Page.log)
                        CalmPage(nimbo: nimbo, on: calm).tag(Page.calm)
                            .containerBackground(for: .tabView) {
                                TimelineView(.animation(paused: !calm)) { clock in BreathSky(t: max(0, clock.date.timeIntervalSince(nimbo.breath))) }
                            }
                        TodayPage(nimbo: nimbo).containerBackground(Color(0x0F2B33).gradient, for: .tabView).tag(Page.today)
                    }
                    .tabViewStyle(.verticalPage)
                    if nimbo.hold != nil {
                        HoldPage(nimbo: nimbo).transition(.opacity)
                    }
                }
                .animation(.easeOut(duration: 0.22), value: nimbo.hold == nil)
                .sheet(isPresented: $nimbo.asking) { SessionPage(nimbo: nimbo) }
            }
        }
        .environment(\.layoutDirection, lang == "ar" ? .rightToLeft : .leftToRight)
        .environment(\.locale, Locale(identifier: lang))
    }
}

/// Nimbo as large as its space allows: the picture has air around it, so it is drawn past its frame
struct BigNimbo: View {
    var mood: String
    var body: some View { NimboPicture(mood: mood).scaleEffect(1.3) }
}

// MARK: Log

struct LogPage: View {
    @ObservedObject var nimbo: WatchModel
    private let ink = Color(0x0F2B33)

    var body: some View {
        TimelineView(.everyMinute) { _ in
            let now = Moment.current()
            if let st = now.status {
                GeometryReader { g in
                    VStack(spacing: 0) {
                        BigNimbo(mood: st.undo != nil ? "happy" : st.isOpen(now.date) || st.quit != nil ? "wave" : "breathe")
                            .frame(maxWidth: .infinity, maxHeight: .infinity)
                        words(now, st).padding(.bottom, 5)
                        HStack(spacing: 6) {
                            Button { nimbo.add(1) } label: { key("+1", ink, .white.opacity(0.95)) }
                                .frame(width: g.size.width * 0.34).accessibilityLabel(now.puffs(1))
                            Button { nimbo.add(Store.snap?.usual ?? 5) } label: { key(now.say("sess", "Session"), .white, Color(0xC93A2B)) }
                                .accessibilityLabel(now.say("qlog", "Log a session"))
                        }
                        .buttonStyle(.plain)
                    }
                }
                .padding(.horizontal, 10)
                .padding(.top, -30)
                .padding(.bottom, 10)
                .ignoresSafeArea(edges: .bottom)
                .animation(.snappy, value: nimbo.beat)
            }
        }
        .id(nimbo.beat / 1_000_000) // redraws with every beat through nimbo
    }

    private func key(_ t: String, _ color: Color, _ fill: Color) -> some View {
        Text(verbatim: t).font(.system(size: 18, weight: .heavy, design: .rounded)).foregroundStyle(color)
            .lineLimit(1).minimumScaleFactor(0.6).padding(.horizontal, 8)
            .frame(maxWidth: .infinity, minHeight: 44).background(fill, in: Capsule()).contentShape(Capsule())
    }

    @ViewBuilder private func words(_ now: Moment, _ st: Status) -> some View {
        if st.undo != nil {
            HStack(spacing: 8) {
                Label(now.puffs(st.session), systemImage: "checkmark.circle.fill").font(.system(size: 17, weight: .bold)).lineLimit(1).minimumScaleFactor(0.6)
                Button { nimbo.undo() } label: {
                    Text(now.say("undo", "Undo")).font(.system(size: 15, weight: .bold)).padding(.horizontal, 12).frame(minHeight: 34).background(.white.opacity(0.75), in: Capsule())
                }
                .buttonStyle(.plain)
            }
            .foregroundStyle(ink)
        } else {
            VStack(spacing: -1) {
                if let quit = st.quit {
                    Text(now.say("free", "Vape-free")).font(.system(size: 14, weight: .semibold))
                    Text(quit, style: .relative).font(.system(size: 19, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.6)
                } else if st.isOpen(now.date) {
                    Text(now.say("open", "You reached your wait")).font(.system(size: 17, weight: .heavy, design: .rounded)).lineLimit(2).minimumScaleFactor(0.7).multilineTextAlignment(.center)
                    Text(now.count).font(.system(size: 14, weight: .semibold))
                } else {
                    Text(st.n >= st.limit ? now.say("max", "That’s your limit for today") : now.say("until", "Wait until")).font(.system(size: 14, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
                    Text(verbatim: clock(st.next, now.lang, now: now.date))
                        .font(title(23, now.lang)).monospacedDigit().lineLimit(1).minimumScaleFactor(0.6).multilineTextAlignment(.center)
                        .environment(\.layoutDirection, .leftToRight)
                }
            }
            .foregroundStyle(ink)
        }
    }
}

// MARK: Breathe

/// Breathing with Nimbo for as long as the page is open. Only light taps on the wrist, no chimes
struct CalmPage: View {
    @ObservedObject var nimbo: WatchModel
    var on: Bool
    @State private var taps: Task<Void, Never>?
    @State private var stay = Stay()
    @Environment(\.accessibilityReduceMotion) private var still

    var body: some View {
        let now = Moment.current()
        TimelineView(.animation(paused: !on)) { clock in
            BreathArt(t: max(0, clock.date.timeIntervalSince(nimbo.breath)), inWord: now.say("bin", "Breathe in"), outWord: now.say("bout", "Breathe out"), calm: still)
        }
        .onAppear { if on { run() } }
        .onDisappear { stop() }
        .onChange(of: on) { _, now in now ? run() : stop() }
    }

    private func stop() {
        taps?.cancel()
        stay.end()
    }

    private func run() {
        taps?.cancel()
        stay.begin()
        let from = Date.now
        nimbo.breath = from
        taps = Task { @MainActor in
            var turn = 0.0
            while !Task.isCancelled {
                for tap in Breath.taps {
                    let wait = turn * (Breath.inhale + Breath.exhale) + tap - Date.now.timeIntervalSince(from)
                    if wait > 0 { try? await Task.sleep(for: .seconds(wait)) }
                    if Task.isCancelled { return }
                    if wait > -0.3 { WKInterfaceDevice.current().play(.click) }
                }
                turn += 1
            }
        }
    }
}

/// Keeps Nimbo on the watch, with its taps, when the wrist goes down in the middle of a breath
@MainActor
final class Stay {
    private var session: WKExtendedRuntimeSession?
    func begin() {
        guard session == nil || session?.state == .invalid else { return }
        let s = WKExtendedRuntimeSession()
        s.start()
        session = s
    }
    func end() {
        if session?.state != .invalid { session?.invalidate() }
        session = nil
    }
}

// MARK: Hold

struct HoldPage: View {
    @ObservedObject var nimbo: WatchModel
    @Environment(\.accessibilityReduceMotion) private var still

    var body: some View {
        let now = Moment.current(), hold = nimbo.hold ?? Hold()
        TimelineView(.animation) { clock in
            HoldArt(level: hold.level(clock.date), t: still ? 0 : clock.date.timeIntervalSince(hold.began), hint: hold.whole ? now.say("holds", "Hold to log a session") : now.say("hold", "Hold to add a puff"),
                    done: hold.done.map { clock.date.timeIntervalSince($0) }, title: hold.title, line: now.count)
        }
        .contentShape(Rectangle())
        .onLongPressGesture(minimumDuration: Hold.time, maximumDistance: 200) { nimbo.held() } onPressingChanged: { $0 ? nimbo.press() : nimbo.release() }
        .overlay(alignment: .topLeading) {
            if hold.done == nil, hold.down == nil {
                Button { nimbo.close() } label: {
                    Image(systemName: "xmark").font(.system(size: 14, weight: .heavy)).foregroundStyle(Color(0x0F2B33)).frame(width: 32, height: 32).background(.white.opacity(0.8), in: Circle())
                }
                .buttonStyle(.plain).padding(.leading, 12).padding(.top, 12)
                .accessibilityLabel(now.say("close", "Close"))
            }
        }
        .ignoresSafeArea()
        .accessibilityElement(children: .combine).accessibilityAddTraits(.isButton).accessibilityAction { nimbo.held() }
    }
}

// MARK: A session

struct SessionPage: View {
    @ObservedObject var nimbo: WatchModel
    @State private var puffs = Double(Store.snap?.usual ?? 5)
    @State private var mood: Int?
    @State private var trig: [String] = []

    var body: some View {
        let now = Moment.current()
        NavigationStack {
        ScrollView {
            SessionForm(now: now, puffs: Int(puffs.rounded()), mood: mood, trig: trig,
                        change: { puffs = min(200, max(1, puffs.rounded() + Double($0))); WKInterfaceDevice.current().play(.click) },
                        feel: { mood = mood == $0 ? nil : $0; WKInterfaceDevice.current().play(.click) },
                        pick: { t in if trig.contains(t) { trig.removeAll { $0 == t } } else { trig.append(t) }; WKInterfaceDevice.current().play(.click) },
                        save: { nimbo.session(puffs: Int(puffs.rounded()), mood: mood, trig: trig) })
        }
        .containerBackground(Color(0x0F2B33).gradient, for: .navigation)
        .toolbar {
            ToolbarItem(placement: .confirmationAction) {
                Button { nimbo.session(puffs: Int(puffs.rounded()), mood: mood, trig: trig) } label: { Image(systemName: "checkmark") }
                    .tint(Color(0xE0503F)).accessibilityLabel(now.say("save", "Save"))
            }
        }
        }
        .environment(\.layoutDirection, now.lang == "ar" ? .rightToLeft : .leftToRight)
        .environment(\.locale, Locale(identifier: now.lang))
    }
}

// MARK: Today

struct TodayPage: View {
    @ObservedObject var nimbo: WatchModel
    var body: some View {
        let now = Moment.current()
        if let st = now.status {
            VStack(alignment: .leading, spacing: 3) {
                Text(now.puffs(st.puffs)).font(.system(size: 30, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.6)
                Text(now.count).font(.system(size: 17, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
                if let mg = st.nicotine {
                    Text(String(format: now.say("nic", "%1$@ mg of nic"), mg.formatted(.number.precision(.fractionLength(0...1)).locale(Locale(identifier: ["fr", "es"].contains(now.lang) ? now.lang : "en")))))
                        .font(.system(size: 17, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
                }
                Spacer(minLength: 0)
                HStack(alignment: .bottom, spacing: 4) {
                    if st.quit == nil, !st.isOpen(now.date) {
                        VStack(alignment: .leading, spacing: 0) {
                            Text(now.say("until", "Wait until")).font(.system(size: 13, weight: .semibold)).foregroundStyle(Color(0x8FD0F8))
                            Text(verbatim: clock(st.next, now.lang, now: now.date)).font(.system(size: 22, weight: .heavy, design: .rounded))
                        }
                        .lineLimit(1).minimumScaleFactor(0.55).frame(maxWidth: .infinity, alignment: .leading)
                    } else {
                        Spacer(minLength: 0)
                    }
                    BigNimbo(mood: "wave").frame(width: 78, height: 78)
                }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
            .padding(.horizontal, 10)
            .padding(.bottom, 14)
            .ignoresSafeArea(edges: .bottom)
        }
    }
}
