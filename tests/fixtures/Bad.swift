import SwiftUI
struct Bad: View {
    @State var ok = false
    var body: some View {
        Button { ok.toggle() } label: {
            Image(systemName: "heart").frame(width: 24, height: 24)
        }
        Button("Save") { }
        Text("hi").font(.system(size: 12))
        Task { try? await Task.sleep(for: .seconds(1)); ok = true; phase = .succeeded }
    }
}
