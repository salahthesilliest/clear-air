import SwiftUI

/// The first thing people see: Nimbo standing on its logo while the app loads.
/// The still picture iOS shows first (UILaunchScreen) has the same logo in the same place, so nothing jumps.
struct Opening: View {
    /// Long enough to read the words, short enough not to wait
    static let time = 1.4
    @State private var up = false
    @State private var drift = false
    @Environment(\.accessibilityReduceMotion) private var still
    @Environment(\.colorScheme) private var look

    private var words: String {
        let lang = Store.snap?.lang ?? Bundle.main.preferredLocalizations.first ?? "en"
        switch lang.prefix(2) {
        case "fr": return "Bienvenue dans la liberté"
        case "es": return "Te damos la bienvenida a la libertad"
        case "ar": return "مرحباً بك في الحرية"
        default: return "Welcome to freedom"
        }
    }

    var body: some View {
        let dark = look == .dark
        ZStack {
            Color("Opening")
            LinearGradient(colors: dark ? [Color(red: 0.03, green: 0.11, blue: 0.19), Color(red: 0.07, green: 0.26, blue: 0.37), Color(red: 0.17, green: 0.42, blue: 0.53)]
                           : [Color(red: 0.36, green: 0.70, blue: 0.93), Color(red: 0.65, green: 0.85, blue: 0.98), Color(red: 0.92, green: 0.97, blue: 1)], startPoint: .top, endPoint: .bottom)
                .opacity(up ? 1 : 0)
            GeometryReader { g in
                let w = g.size.width, h = g.size.height
                ForEach(Array([(0.06, 0.16, 150.0, 0.75), (0.95, 0.25, 170.0, 0.6), (0.05, 0.80, 210.0, 0.8), (0.92, 0.90, 230.0, 0.9)].enumerated()), id: \.offset) { _, c in
                    Puff().fill(.white.opacity(dark ? 0.13 : c.3)).frame(width: c.2, height: c.2 * 0.56)
                        .position(x: w * c.0 + (drift ? 14 : -4), y: h * c.1)
                }
            }
            .opacity(up ? 1 : 0)
            Image("Opening").accessibilityLabel("Nimbo")
            Text(words)
                .font(.system(size: 20, weight: .bold, design: .rounded)).multilineTextAlignment(.center)
                .foregroundStyle(dark ? Color(red: 0.84, green: 0.93, blue: 0.98) : Color(red: 0.06, green: 0.17, blue: 0.2))
                .frame(maxWidth: 300).offset(y: 134 + (up || still ? 0 : 14)).opacity(up ? 1 : 0)
        }
        .ignoresSafeArea()
        .environment(\.layoutDirection, .leftToRight)
        .onAppear {
            withAnimation(.easeOut(duration: still ? 0.2 : 0.5)) { up = true }
            if !still { withAnimation(.easeInOut(duration: 6)) { drift = true } }
        }
    }
}

/// A small cloud, flat at the bottom
private struct Puff: Shape {
    func path(in r: CGRect) -> Path {
        let s = r.width / 95
        var p = Path()
        p.addEllipse(in: CGRect(x: 0, y: 22 * s, width: 31 * s, height: 31 * s))
        p.addEllipse(in: CGRect(x: 20 * s, y: 0, width: 42 * s, height: 42 * s))
        p.addEllipse(in: CGRect(x: 60 * s, y: 20 * s, width: 33 * s, height: 33 * s))
        p.addRect(CGRect(x: 15 * s, y: 30 * s, width: 62 * s, height: 23 * s))
        return p
    }
}
