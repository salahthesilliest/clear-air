import SwiftUI

/// The moving pictures of the watch app. Each one is drawn from the time alone, so nothing can jump or overlap.

private func mix(_ a: UInt32, _ b: UInt32, _ k: Double) -> Color {
    func part(_ s: UInt32) -> Double { let x = Double(a >> s & 255), y = Double(b >> s & 255); return (x + (y - x) * k) / 255 }
    return Color(red: part(16), green: part(8), blue: part(0))
}
private func soft(_ x: Double) -> Double { 0.5 - 0.5 * cos(.pi * min(1, max(0, x))) }

// MARK: Hold to log

/// Water with a moving surface, up to `level` (0 empty, 1 full)
struct Water: Shape {
    var level: Double
    var phase: Double
    var wave: Double

    static func surface(_ level: Double, _ height: Double, _ wave: Double) -> Double { height + wave - level * (height + 2 * wave) }

    func path(in r: CGRect) -> Path {
        let y = Water.surface(level, r.height, wave)
        return Path { p in
            p.move(to: CGPoint(x: 0, y: r.height + 40))
            for x in stride(from: 0.0, through: r.width + 8, by: 8) {
                let a = x / r.width * 2 * .pi
                p.addLine(to: CGPoint(x: x, y: y + sin(a * 1.15 + phase) * wave * 0.7 + sin(a * 2.1 - phase * 1.4) * wave * 0.3))
            }
            p.addLine(to: CGPoint(x: r.width + 8, y: r.height + 40))
            p.closeSubpath()
        }
    }
}

struct HoldArt: View {
    var level: Double
    var t: Double
    var hint: String
    var done: Double? // seconds since it was logged
    var title: String
    var line: String
    var arabic = false

    var body: some View {
        GeometryReader { g in
            let w = g.size.width, h = g.size.height
            let pop = done.map { d in d < 0.18 ? soft(d / 0.18) * 1.12 : 1.12 - 0.12 * soft((d - 0.18) / 0.22) } ?? 0
            let y = min(max(Water.surface(level, h, 7) - h * 0.10, h * 0.40), h * 0.52)
            ZStack {
                LinearGradient(colors: [Color(0x9AD2F5), Color(0xE4F3FC)], startPoint: .top, endPoint: .bottom)
                words(Color(0x0F2B33), w, h).opacity(done == nil ? 1 : 0)
                Water(level: level, phase: t * 2.6 + 1.4, wave: 8).fill(Color(0x79C2F6).opacity(0.75))
                let front = Water(level: level - 0.025 * (1 - level), phase: t * 3.4, wave: 7)
                front.fill(LinearGradient(colors: [Color(0x45C4EE), Color(0x2F86DB), Color(0x3A57C9)], startPoint: .top, endPoint: .bottom))
                Bubbles(t: t).fill(.white.opacity(0.28)).mask { front }
                if let done { Puffs(t: done).fill(.white.opacity(0.9 * max(0, 1 - done / 0.75))) }
                words(.white, w, h).opacity(done == nil ? 1 : 0).mask { front }
                NimboPicture(mood: done != nil ? "cheer" : level > 0.02 ? "happy" : "wave")
                    .frame(width: w * 0.62, height: w * 0.62)
                    .scaleEffect(done == nil ? 1 + level * 0.06 : 0.92 + 0.12 * pop)
                    .rotationEffect(.degrees(sin(t * 3.1) * (done == nil ? 2 + level * 4 : 2)))
                    .position(x: w / 2, y: done == nil ? y + sin(t * 2.4) * 2 : h * 0.40)
                if done != nil {
                    VStack(spacing: 1) {
                        Text(title).font(.system(size: 27, weight: .heavy, design: .rounded)).lineLimit(1).minimumScaleFactor(0.6)
                        Text(line).font(.system(size: 16, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.6).opacity(0.92)
                    }
                    .foregroundStyle(.white).padding(.horizontal, 12)
                    .scaleEffect(pop)
                    .position(x: w / 2, y: h * 0.79)
                }
            }
            .frame(width: w, height: h)
        }
        .clipped()
    }

    private func words(_ color: Color, _ w: Double, _ h: Double) -> some View {
        Text(hint).font(.system(size: 18, weight: .heavy, design: .rounded)).foregroundStyle(color)
            .multilineTextAlignment(.center).lineLimit(2).minimumScaleFactor(0.7)
            .frame(width: w - 28).position(x: w / 2, y: h * 0.83)
    }
}

/// Bubbles that keep rising through the water
struct Bubbles: Shape {
    var t: Double
    func path(in r: CGRect) -> Path {
        Path { p in
            for i in 0..<16 {
                let a = Double(i), k = (a * 0.618 + t * (0.16 + 0.05 * Double(i % 4))).truncatingRemainder(dividingBy: 1)
                let size = 5 + Double(i * 37 % 13), x = Double(i * 71 % 100) / 100 * r.width + sin(t * 1.6 + a) * 5
                p.addEllipse(in: CGRect(x: x, y: r.height * (1.05 - k * 1.15), width: size, height: size))
            }
        }
    }
}

/// Little clouds that fly out when something was logged
struct Puffs: Shape {
    var t: Double
    func path(in r: CGRect) -> Path {
        let k = 1 - pow(1 - min(1, t / 0.75), 3)
        return Path { p in
            for i in 0..<12 {
                let a = Double(i) / 12 * 2 * .pi + 0.2, d = r.width * (0.18 + (i % 2 == 0 ? 0.46 : 0.34) * k), s = (i % 2 == 0 ? 15.0 : 10.0) * (1 - 0.55 * k)
                p.addEllipse(in: CGRect(x: r.midX + cos(a) * d - s / 2, y: r.height * 0.40 + sin(a) * d - s / 2, width: s, height: s))
            }
        }
    }
}

// MARK: Breathe

/// Four seconds in, six seconds out
struct Breath {
    static let inhale = 4.0, exhale = 6.0
    static let taps: [Double] = [0, 0.75, 1.4, 1.95, 2.45, 2.9, 3.3, 3.65] + [4, 5.1, 6.4, 7.9] // closer together going in, further apart going out
    let size: Double   // 0 small … 1 large
    let going: Bool    // in
    let words: Double  // how clearly the words show: they are gone before the other ones come

    init(_ t: Double) {
        let x = max(0, t).truncatingRemainder(dividingBy: Breath.inhale + Breath.exhale)
        going = x < Breath.inhale
        let at = going ? x : x - Breath.inhale, long = going ? Breath.inhale : Breath.exhale
        size = going ? soft(at / long) : 1 - soft(at / long)
        words = soft(min(at / 0.45, (long - at) / 0.35))
    }
}

struct BreathSky: View {
    var t: Double
    var body: some View {
        let b = Breath(t).size
        GeometryReader { g in
            RadialGradient(colors: [mix(0x6A55E0, 0x4FD8D0, b), mix(0x35309A, 0x1E8FD0, b), mix(0x17164A, 0x0C4C86, b)], center: UnitPoint(x: 0.5, y: 0.44), startRadius: 4, endRadius: g.size.height * (0.62 + 0.12 * b))
        }
    }
}

/// A soft round shape whose edge keeps moving
struct Blob: Shape {
    var t: Double
    var turn: Double
    func path(in r: CGRect) -> Path {
        let c = CGPoint(x: r.midX, y: r.midY), R = min(r.width, r.height) / 2
        return Path { p in
            for i in 0...44 {
                let a = Double(i) / 44 * 2 * .pi
                let k = 1 + 0.045 * sin(a * 3 + t * 0.9 + turn) + 0.03 * sin(a * 5 - t * 0.7 + turn * 2)
                let q = CGPoint(x: c.x + cos(a) * R * k, y: c.y + sin(a) * R * k)
                i == 0 ? p.move(to: q) : p.addLine(to: q)
            }
            p.closeSubpath()
        }
    }
}

struct BreathArt: View {
    var t: Double
    var inWord: String
    var outWord: String
    var calm = false // Reduce Motion: only the colours and the words change

    var body: some View {
        let b = Breath(t), s = calm ? 0.6 : b.size
        GeometryReader { g in
            let w = g.size.width, h = g.size.height, d = min(w, h * 0.86)
            ZStack {
                ZStack {
                    ForEach(0..<4, id: \.self) { i in
                        let k = Double(i)
                        Blob(t: calm ? 0 : t, turn: k * 1.7)
                            .fill(mix(0xB9A8FF, 0xC9FFF4, b.size).opacity(0.13 + 0.05 * k))
                            .frame(width: d * (0.98 - 0.13 * k), height: d * (0.98 - 0.13 * k))
                            .scaleEffect(0.86 + (0.40 - 0.05 * k) * s)
                            .rotationEffect(.degrees(t * (i % 2 == 0 ? 7 : -9)))
                    }
                    NimboPicture(mood: "breathe").frame(width: d, height: d).scaleEffect(1.02 + 0.32 * s) // the picture has air around Nimbo
                }
                .position(x: w / 2, y: h * 0.43)
                Text(b.going ? inWord : outWord)
                    .font(.system(size: 22, weight: .heavy, design: .rounded)).foregroundStyle(.white)
                    .lineLimit(1).minimumScaleFactor(0.6)
                    .opacity(b.words).offset(y: (1 - b.words) * 5)
                    .frame(width: w - 16).position(x: w / 2, y: h * 0.91)
            }
        }
    }
}

// MARK: A session

/// How many puffs, how it felt, and what was going on
struct SessionForm: View {
    var now: Moment
    var puffs: Int
    var mood: Int?
    var trig: [String]
    var change: (Int) -> Void = { _ in }
    var feel: (Int) -> Void = { _ in }
    var pick: (String) -> Void = { _ in }
    var save: () -> Void = {}

    var body: some View {
        VStack(spacing: 8) {
            ask(now.say("howm", "How many puffs?"))
            HStack(spacing: 4) {
                step("minus", -1)
                Text(verbatim: "\(puffs)").font(.system(size: 44, weight: .heavy, design: .rounded)).monospacedDigit()
                    .contentTransition(.numericText(value: Double(puffs))).animation(.snappy(duration: 0.25), value: puffs)
                    .fixedSize().frame(maxWidth: .infinity)
                step("plus", 1)
            }
            .environment(\.layoutDirection, .leftToRight)
            ask(now.say("feel", "How did you feel?")).padding(.top, 6)
            VStack(spacing: 6) {
                HStack(spacing: 6) { ForEach(0..<3, id: \.self) { face($0) } }
                HStack(spacing: 6) { ForEach(3..<5, id: \.self) { face($0) } }
            }
            if let cats = now.snap?.cats, !cats.isEmpty {
                ask(now.say("why", "What was going on?")).padding(.top, 6)
                LazyVGrid(columns: [GridItem(.flexible(), spacing: 6), GridItem(.flexible())], spacing: 6) {
                    ForEach(cats.filter { $0.count == 2 }, id: \.self) { cat in
                        let on = trig.contains(cat[0])
                        Button { pick(cat[0]) } label: {
                            Text(verbatim: cat[1]).font(.system(size: 15, weight: .bold)).foregroundStyle(on ? Color(0x0F2B33) : .white)
                                .multilineTextAlignment(.center).lineLimit(2).minimumScaleFactor(0.8).padding(.horizontal, 6)
                                .frame(maxWidth: .infinity, minHeight: 42).background(on ? Color(0x8FD0F8) : .white.opacity(0.14), in: Capsule())
                        }
                        .buttonStyle(.plain).accessibilityAddTraits(on ? .isSelected : [])
                    }
                }
            }
            Button(action: save) {
                Text(now.say("save", "Save")).font(.system(size: 19, weight: .heavy, design: .rounded)).foregroundStyle(.white)
                    .frame(maxWidth: .infinity, minHeight: 48).background(Color(0xC93A2B), in: Capsule())
            }
            .buttonStyle(.plain).padding(.top, 6)
        }
        .foregroundStyle(.white)
        .padding(.horizontal, 6)
    }

    private func face(_ i: Int) -> some View {
        let on = mood == i, name = now.say("m\(i)", ["Awful", "Meh", "Okay", "Good", "Great"][i])
        return Button { feel(i) } label: {
            VStack(spacing: -1) {
                Image("Mood\(i)").resizable().scaledToFit().frame(height: 46)
                Text(name).font(.system(size: 13, weight: .bold)).lineLimit(1).minimumScaleFactor(0.6)
            }
            .padding(.vertical, 5).padding(.horizontal, 3).frame(width: 60)
            .background(on ? Color(0x3E9FEC) : .white.opacity(0.11), in: RoundedRectangle(cornerRadius: 18))
            .scaleEffect(on ? 1.07 : 1).opacity(mood == nil || on ? 1 : 0.6)
            .animation(.bouncy(duration: 0.3), value: mood)
        }
        .buttonStyle(.plain).accessibilityLabel(name).accessibilityAddTraits(on ? .isSelected : [])
    }
    private func ask(_ t: String) -> some View {
        Text(t).font(.system(size: 16, weight: .bold)).lineLimit(1).minimumScaleFactor(0.7).foregroundStyle(.white.opacity(0.85))
    }
    private func step(_ icon: String, _ by: Int) -> some View {
        Button { change(by) } label: {
            Image(systemName: icon).font(.system(size: 20, weight: .heavy)).frame(width: 48, height: 48).background(.white.opacity(0.16), in: Circle())
        }
        .buttonStyle(.plain).buttonRepeatBehavior(.enabled)
    }
}
