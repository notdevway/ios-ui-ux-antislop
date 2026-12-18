# SwiftUI patterns (iOS 17+)

Illustrative snippets. They have **not been compiled** (no Swift toolchain was available when they were written), so build and fix as needed. Every handler below does real work through an injected dependency; nothing pretends to succeed. Names like `Plant` are placeholders for your own model.

## 1. App shell: tab bar with a stack per tab
```swift
import SwiftUI

struct RootView: View {
    let repo: PlantRepository

    var body: some View {
        TabView {
            NavigationStack { Text("Today").navigationTitle("Today") }
                .tabItem { Label("Today", systemImage: "sun.max") }
            NavigationStack { PlantsView(repo: repo) }
                .tabItem { Label("Plants", systemImage: "leaf") }
            NavigationStack { Text("Settings").navigationTitle("Settings") }
                .tabItem { Label("Settings", systemImage: "gearshape") }
        }
    }
}
```
The `Text` roots are stand-ins for your real screens.

## 2. List screen with real loading / empty / error states
```swift
import SwiftUI
import Observation

struct Plant: Identifiable, Hashable, Sendable { let id: UUID; var name: String }

protocol PlantRepository: Sendable {
    func fetch() async throws -> [Plant]
    func delete(_ plant: Plant) async throws
}

@MainActor @Observable
final class PlantsModel {
    enum Phase { case loading, loaded, failed(String) }
    private(set) var phase: Phase = .loading
    private(set) var plants: [Plant] = []
    var alertMessage: String?
    private let repo: PlantRepository

    init(repo: PlantRepository) { self.repo = repo }

    func load() async {
        if plants.isEmpty { phase = .loading }   // keep old data visible while refreshing
        do {
            plants = try await repo.fetch()
            phase = .loaded
        } catch is CancellationError {
            // Pull-to-refresh was cancelled; keep current state.
        } catch {
            if plants.isEmpty { phase = .failed(error.localizedDescription) }
            else { alertMessage = "Couldn't refresh. Showing saved plants." }
        }
    }

    func delete(_ plant: Plant) async {
        let backup = plants
        plants.removeAll { $0.id == plant.id }          // optimistic
        do { try await repo.delete(plant) }
        catch {
            plants = backup                              // roll back on failure
            alertMessage = "Couldn't delete \(plant.name). Try again."
        }
    }
}

struct PlantsView: View {
    @State private var model: PlantsModel
    @State private var query = ""

    init(repo: PlantRepository) { _model = State(initialValue: PlantsModel(repo: repo)) }

    private var visible: [Plant] {
        query.isEmpty ? model.plants
                      : model.plants.filter { $0.name.localizedCaseInsensitiveContains(query) }
    }

    var body: some View {
        Group {
            switch model.phase {
            case .loading:
                ProgressView("Loading plants")
                    .frame(maxWidth: .infinity, maxHeight: .infinity)
            case .failed(let message):
                ContentUnavailableView {
                    Label("Couldn't load plants", systemImage: "wifi.exclamationmark")
                } description: {
                    Text(message)
                } actions: {
                    Button("Try Again") { Task { await model.load() } }
                        .buttonStyle(.borderedProminent)
                }
            case .loaded where model.plants.isEmpty:
                ContentUnavailableView(
                    "No plants yet",
                    systemImage: "leaf",
                    description: Text("Add your first plant to start tracking watering.")
                )
            case .loaded:
                List(visible) { plant in
                    NavigationLink { PlantDetailView(plant: plant) } label: { Text(plant.name) }
                        .swipeActions {
                            Button("Delete", role: .destructive) {
                                Task { await model.delete(plant) }
                            }
                        }
                }
                .searchable(text: $query)
                .refreshable { await model.load() }
            }
        }
        .navigationTitle("Plants")
        .task { await model.load() }
        .alert("Something went wrong",
               isPresented: Binding(get: { model.alertMessage != nil },
                                    set: { if !$0 { model.alertMessage = nil } })) {
            Button("OK", role: .cancel) {}
        } message: { Text(model.alertMessage ?? "") }
    }
}

struct PlantDetailView: View {
    let plant: Plant
    var body: some View { Text(plant.name).navigationTitle(plant.name) }
}
```
A swipe-to-delete that can't be undone should either confirm or offer undo; see `ios-design-intelligence` (UX patterns).

## 3. Form that saves for real
```swift
struct Profile: Sendable { var name: String; var email: String; var reminders: Bool }

struct ProfileForm: View {
    @Environment(\.theme) private var theme
    let onSave: (Profile) async throws -> Void

    @State private var name = ""
    @State private var email = ""
    @State private var reminders = true
    @State private var isSaving = false
    @State private var errorMessage: String?

    private var isValid: Bool { !name.trimmingCharacters(in: .whitespaces).isEmpty && email.contains("@") }

    var body: some View {
        Form {
            Section("Account") {
                TextField("Name", text: $name)
                    .textContentType(.name)
                    .submitLabel(.next)
                TextField("Email", text: $email)
                    .textContentType(.emailAddress)
                    .keyboardType(.emailAddress)
                    .textInputAutocapitalization(.never)
                    .autocorrectionDisabled()
                    .submitLabel(.done)
            }
            Section {
                Toggle("Watering reminders", isOn: $reminders)
            } footer: {
                if let errorMessage { Text(errorMessage).foregroundStyle(theme.error) }
                else { Text("We'll send one notification per day at most.") }
            }
        }
        .disabled(isSaving)
        .navigationTitle("Profile")
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .confirmationAction) {
                if isSaving { ProgressView() }
                else { Button("Save") { Task { await save() } }.disabled(!isValid) }
            }
        }
    }

    private func save() async {
        guard !isSaving else { return }           // no duplicate submissions
        isSaving = true
        errorMessage = nil
        defer { isSaving = false }                // always leaves the saving state
        do { try await onSave(Profile(name: name, email: email, reminders: reminders)) }
        catch { errorMessage = "Couldn't save: \(error.localizedDescription)" }
    }
}
```
Tell users why Save is disabled (helper text) instead of leaving them guessing.

## 4. Sheet for a create/edit task
```swift
struct AddPlantSheet: View {
    @Environment(\.theme) private var theme
    let onAdd: (String) async throws -> Void
    @Environment(\.dismiss) private var dismiss
    @State private var name = ""
    @State private var errorMessage: String?
    @State private var isAdding = false

    var body: some View {
        NavigationStack {
            Form {
                TextField("Plant name", text: $name)
                if let errorMessage { Text(errorMessage).foregroundStyle(theme.error) }
            }
            .navigationTitle("New Plant")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button("Cancel") { dismiss() } }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Add") {
                        Task {
                            isAdding = true; defer { isAdding = false }
                            do { try await onAdd(name); dismiss() }   // dismiss only after success
                            catch { errorMessage = "Couldn't add the plant. Try again." }
                        }
                    }
                    .disabled(name.isEmpty || isAdding)
                }
            }
        }
        .presentationDetents([.medium, .large])
        .interactiveDismissDisabled(isAdding)
    }
}
// Presenting it: .sheet(isPresented: $showAdd) { AddPlantSheet(onAdd: { try await repo.add($0) }) }
```

## 5. Primary button and destructive confirmation
```swift
struct DeletePlantButton: View {
    let plant: Plant
    let onDelete: (Plant) async -> Void
    @State private var confirm = false

    var body: some View {
        Button("Delete plant", role: .destructive) { confirm = true }
            .confirmationDialog("Delete \(plant.name)?", isPresented: $confirm, titleVisibility: .visible) {
                Button("Delete", role: .destructive) { Task { await onDelete(plant) } }
            } message: { Text("This can't be undone.") }
    }
}
// Primary action style: .buttonStyle(.borderedProminent).controlSize(.large)
```

## 6. Dynamic Type, scaled metrics, Reduce Motion
```swift
struct WaterBadge: View {
    @Binding var needsWater: Bool
    @ScaledMetric(relativeTo: .body) private var size = 28
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        Button { needsWater.toggle() } label: {
            Image(systemName: needsWater ? "drop.fill" : "drop")
                .frame(width: size, height: size)
                .scaleEffect(needsWater ? 1.12 : 1)
        }
        .frame(minWidth: 44, minHeight: 44)
        .animation(reduceMotion ? nil : .spring(duration: 0.35, bounce: 0.3), value: needsWater)
        .accessibilityLabel("Needs water")
        .accessibilityAddTraits(needsWater ? .isSelected : [])
    }
}
```
Prefer text styles (`.font(.body)`) over fixed sizes. For layouts that break at large sizes, use `ViewThatFits` or switch `HStack` to `VStack` when `dynamicTypeSize.isAccessibilitySize`.

## 7. Safe area and keyboard
- Backgrounds: `.background(Color(.systemGroupedBackground).ignoresSafeArea())`.
- Content stays inside safe areas; for bottom bars use `.safeAreaInset(edge: .bottom) { ... }`.
- Put inputs inside `ScrollView` or `Form`; add `.scrollDismissesKeyboard(.interactively)`.
