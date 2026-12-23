// Turns text into SVG path data, so the artwork never depends on the viewer's fonts.
// stdin: JSON [{key,text,size,wght,italic,track}]  stdout: JSON {key:{d,w}}
import Foundation
import CoreText
struct Job: Decodable { let key: String; let text: String; let size: Double; let wght: Double; let italic: Bool; let track: Double; let mono: Bool }
let dir = NSHomeDirectory() + "/Library/Fonts/"
func font(_ j: Job) -> CTFont {
    let file = j.italic ? "Newsreader-Italic-VariableFont_opsz,wght.ttf" : "Newsreader-VariableFont_opsz,wght.ttf"
    // JetBrains Mono (OFL) lives in build/fonts/, which is not committed
    let mono = URL(fileURLWithPath: #filePath).deletingLastPathComponent().appendingPathComponent("fonts/jetbrainsmono.ttf")
    let ds = CTFontManagerCreateFontDescriptorsFromURL((j.mono ? mono : URL(fileURLWithPath: dir + file)) as CFURL) as! [CTFontDescriptor]
    let opsz = min(72, max(14, j.size / 1.6))
    let v: [NSNumber: NSNumber] = [NSNumber(value: 0x6F70737A): NSNumber(value: opsz), NSNumber(value: 0x77676874): NSNumber(value: j.wght)]
    let d = CTFontDescriptorCreateCopyWithAttributes(ds[0], [kCTFontVariationAttribute: v] as CFDictionary)
    return CTFontCreateWithFontDescriptor(d, CGFloat(j.size), nil)
}
let jobs = try! JSONDecoder().decode([Job].self, from: FileHandle.standardInput.readDataToEndOfFile())
var out: [String: [String: Any]] = [:]
func n(_ v: CGFloat) -> String { String(format: "%.1f", Double(v)) }
for j in jobs {
    let attr = NSAttributedString(string: j.text, attributes: [NSAttributedString.Key(kCTFontAttributeName as String): font(j), NSAttributedString.Key(kCTKernAttributeName as String): j.track])
    let line = CTLineCreateWithAttributedString(attr)
    var d = ""
    var glyphs: [String] = []
    for run in CTLineGetGlyphRuns(line) as! [CTRun] {
        let f = (CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName as String] as! CTFont
        let c = CTRunGetGlyphCount(run)
        var g = [CGGlyph](repeating: 0, count: c); var p = [CGPoint](repeating: .zero, count: c)
        CTRunGetGlyphs(run, CFRange(), &g); CTRunGetPositions(run, CFRange(), &p)
        for i in 0..<c {
            let start = d.endIndex.utf16Offset(in: d)
            var t = CGAffineTransform(translationX: p[i].x, y: 0).scaledBy(x: 1, y: -1)
            guard let path = CTFontCreatePathForGlyph(f, g[i], &t) else { continue }
            path.applyWithBlock { e in
                let q = e.pointee.points
                switch e.pointee.type {
                case .moveToPoint: d += "M\(n(q[0].x)) \(n(q[0].y))"
                case .addLineToPoint: d += "L\(n(q[0].x)) \(n(q[0].y))"
                case .addQuadCurveToPoint: d += "Q\(n(q[0].x)) \(n(q[0].y)) \(n(q[1].x)) \(n(q[1].y))"
                case .addCurveToPoint: d += "C\(n(q[0].x)) \(n(q[0].y)) \(n(q[1].x)) \(n(q[1].y)) \(n(q[2].x)) \(n(q[2].y))"
                case .closeSubpath: d += "Z"
                @unknown default: break
                }
            }
            let piece = String(Array(d.utf16).dropFirst(start).map { Character(UnicodeScalar($0)!) })
            if !piece.isEmpty { glyphs.append(piece) }
        }
    }
    out[j.key] = ["d": d, "g": glyphs, "w": CTLineGetTypographicBounds(line, nil, nil, nil) - j.track]
}
print(String(data: try! JSONSerialization.data(withJSONObject: out), encoding: .utf8)!)
