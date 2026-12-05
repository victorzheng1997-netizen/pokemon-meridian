import AppKit

// Play Pokémon Meridian: opens the ROM beside this app in the bundled mGBA.
// On first launch it also gives mGBA the Meridian keyboard layout, unless the
// player already has keyboard bindings of their own.

func showError(_ detail: String) -> Never {
    NSApplication.shared.activate(ignoringOtherApps: true)
    let alert = NSAlert()
    alert.alertStyle = .warning
    alert.messageText = "Couldn’t open Pokémon Meridian"
    alert.informativeText = detail
    alert.runModal()
    exit(1)
}

// Qt key codes: letters are their ASCII capitals; Return 16777220, Backspace 16777219.
// WASD moves, O = A, P = B, Q = L, E = R, Return = Start, Backspace = Select.
let meridianKeys = """

[gba.input.QT_K]
keyUp=87
keyLeft=65
keyDown=83
keyRight=68
keyA=79
keyB=80
keyL=81
keyR=69
keyStart=16777220
keySelect=16777219

"""

// Same place mGBA looks: $XDG_CONFIG_HOME/mgba, else ~/.config/mgba.
func mgbaConfigFile() -> URL {
    let env = ProcessInfo.processInfo.environment
    let base: URL
    if let xdg = env["XDG_CONFIG_HOME"], xdg.hasPrefix("/") {
        base = URL(fileURLWithPath: xdg)
    } else {
        base = FileManager.default.homeDirectoryForCurrentUser.appendingPathComponent(".config")
    }
    return base.appendingPathComponent("mgba/config.ini")
}

// Adds the keyboard section only when none exists. Never edits other settings.
// Returns true if it wrote the keys.
@discardableResult
func installMeridianKeys() -> Bool {
    let file = mgbaConfigFile()
    let existing = (try? String(contentsOf: file, encoding: .utf8)) ?? ""
    if existing.contains("[gba.input.QT_K]") { return false }
    do {
        try FileManager.default.createDirectory(at: file.deletingLastPathComponent(),
                                                withIntermediateDirectories: true)
        var text = existing
        if !text.isEmpty && !text.hasSuffix("\n") { text += "\n" }
        text += meridianKeys
        try text.write(to: file, atomically: true, encoding: .utf8)
        return true
    } catch {
        return false  // Keys are a convenience; still start the game.
    }
}

if CommandLine.arguments.contains("--install-keys-only") {
    print(installMeridianKeys() ? "keys written: \(mgbaConfigFile().path)" : "keys unchanged: \(mgbaConfigFile().path)")
    exit(0)
}

let launcher = Bundle.main.bundleURL
let emulator = launcher.appendingPathComponent("Contents/Resources/mGBA.app")
let rom = launcher.deletingLastPathComponent().appendingPathComponent("Pokémon Meridian.gba")
guard FileManager.default.isReadableFile(atPath: rom.path) else {
    showError("Keep Pokémon Meridian.gba in the same folder as this app.")
}
guard FileManager.default.isExecutableFile(atPath: emulator.appendingPathComponent("Contents/MacOS/mGBA").path) else {
    showError("The bundled mGBA emulator is missing.")
}

installMeridianKeys()

let openROM = Process()
openROM.executableURL = URL(fileURLWithPath: "/usr/bin/open")
openROM.arguments = ["-a", emulator.path, rom.path]
if CommandLine.arguments.contains("--verify-muted") {
    openROM.arguments?.append(contentsOf: ["--args", "-C", "mute=1"])
}
do {
    try openROM.run()
    openROM.waitUntilExit()
    if openROM.terminationStatus != 0 {
        showError("macOS couldn’t start mGBA.")
    }
} catch {
    showError(error.localizedDescription)
}
