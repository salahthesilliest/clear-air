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
                .onChange(of: phase) { _, now in if now == .active { nimbo.refresh() } }
        }
    }
}

enum Page: Hashable { case log, calm, today }

@MainActor
final class WatchModel: ObservableObject {
    @Published var page = Page.log
    @Published var beat = 0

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
        WatchLink.shared.start()
    }

    func refresh() { beat += 1 }

    func add(_ puffs: Int) {
        Store.add(puffs)
        WKInterfaceDevice.current().play(.success)
        sent()
    }
    func session() { add(Store.snap?.usual ?? 5) }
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
        case "add1" where Store.snap != nil: page = .log; add(1)
        case "adds" where Store.snap != nil: page = .log; session()
        case "crave": page = .calm
        case "today": page = .today
        default: page = .log
        }
    }
}

struct WatchRoot: View {
    @ObservedObject var nimbo: WatchModel
    private let sky = LinearGradient(colors: [Color(0x4FA9E8), Color(0x9AD2F5), Color(0xD9EEFA)], startPoint: .top, endPoint: .bottom)
    private let deep = RadialGradient(colors: [Color(0x57C6B4), Color(0x12535A)], center: .center, startRadius: 10, endRadius: 150)

    var body: some View {
        let lang = Store.snap?.lang ?? "en"
        Group {
            if Store.snap == nil {
                VStack(spacing: 6) {
                    BigNimbo(mood: "wave")
                    Text("Open Nimbo on your iPhone once").font(.system(size: 15, weight: .semibold)).multilineTextAlignment(.center).foregroundStyle(Color(0x0F2B33))
                }
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background(sky.ignoresSafeArea())
            } else {
                TabView(selection: $nimbo.page) {
                    LogPage(nimbo: nimbo).containerBackground(sky, for: .tabView).tag(Page.log)
                    CalmPage(on: nimbo.page == .calm).containerBackground(deep, for: .tabView).tag(Page.calm)
                    TodayPage(nimbo: nimbo).containerBackground(Color(0x0F2B33).gradient, for: .tabView).tag(Page.today)
                }
                .tabViewStyle(.verticalPage)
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
                            Button { nimbo.session() } label: { key(now.say("sess", "Session"), .white, Color(0xC93A2B)) }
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
                    Text(now.say("open", "Your window is open")).font(.system(size: 17, weight: .heavy, design: .rounded)).lineLimit(2).minimumScaleFactor(0.7).multilineTextAlignment(.center)
                    Text(now.count).font(.system(size: 14, weight: .semibold))
                } else {
                    Text(st.n >= st.limit ? now.say("max", "That’s your limit for today") : now.say("wait", "Next window in")).font(.system(size: 14, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
                    Text(timerInterval: now.date...max(now.date, st.next), countsDown: true)
                        .font(title(23, now.lang)).monospacedDigit().lineLimit(1).minimumScaleFactor(0.6).multilineTextAlignment(.center)
                        .environment(\.layoutDirection, .leftToRight)
                }
            }
            .foregroundStyle(ink)
        }
    }
}

// MARK: Breathe

/// Four seconds in, six seconds out, for as long as the page is open
struct CalmPage: View {
    var on: Bool
    @State private var full = false
    @State private var step: Task<Void, Never>?
    @Environment(\.accessibilityReduceMotion) private var still

    var body: some View {
        let now = Moment.current()
        VStack(spacing: 0) {
            ZStack {
                Circle().fill(.white.opacity(0.14)).scaleEffect(full ? 1.22 : 0.86)
                Circle().fill(.white.opacity(0.16)).scaleEffect(full ? 1.04 : 0.78)
                BigNimbo(mood: "breathe").scaleEffect(still ? 1 : full ? 1.06 : 0.9)
            }
            .aspectRatio(1, contentMode: .fit)
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            Text(full ? now.say("bin", "Breathe in") : now.say("bout", "Breathe out"))
                .font(.system(size: 22, weight: .heavy, design: .rounded)).foregroundStyle(.white).contentTransition(.opacity)
                .lineLimit(1).minimumScaleFactor(0.6)
        }
        .padding(.top, -14)
        .onAppear { if on { run() } }
        .onDisappear { step?.cancel() }
        .onChange(of: on) { _, now in now ? run() : step?.cancel() }
    }

    private func run() {
        step?.cancel()
        step = Task { @MainActor in
            while !Task.isCancelled {
                WKInterfaceDevice.current().play(.start)
                withAnimation(.easeInOut(duration: 4)) { full = true }
                try? await Task.sleep(for: .seconds(4))
                if Task.isCancelled { return }
                WKInterfaceDevice.current().play(.click)
                withAnimation(.easeInOut(duration: 6)) { full = false }
                try? await Task.sleep(for: .seconds(6))
            }
        }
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
                            Text(now.say("at", "Next window")).font(.system(size: 13, weight: .semibold)).foregroundStyle(Color(0x8FD0F8))
                            Text(st.next, style: .time).font(.system(size: 22, weight: .heavy, design: .rounded))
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
