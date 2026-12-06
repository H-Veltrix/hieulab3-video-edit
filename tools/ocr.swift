// Đọc chữ trong từng khung PNG bằng Apple Vision. Dùng: ocr <thư_mục> <file_json>
// Ghi JSON: {file: [[text, x, y, w, h], ...]} (toạ độ pixel, gốc trên-trái)
import Foundation
import Vision
import ImageIO
let a = CommandLine.arguments
let dir = URL(fileURLWithPath: a[1])
let files = try FileManager.default.contentsOfDirectory(atPath: dir.path).filter { $0.hasSuffix(".png") }.sorted()
var out: [String: [[Any]]] = [:]
let req = VNRecognizeTextRequest()
req.recognitionLevel = .accurate
req.recognitionLanguages = ["vi-VT", "en-US"]
req.usesLanguageCorrection = false
for f in files {
    autoreleasepool {
        guard let src = CGImageSourceCreateWithURL(dir.appendingPathComponent(f) as CFURL, nil),
              let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { return }
        let W = Double(img.width), H = Double(img.height)
        try? VNImageRequestHandler(cgImage: img, options: [:]).perform([req])
        var rows: [[Any]] = []
        for o in req.results ?? [] {
            guard let c = o.topCandidates(1).first else { continue }
            let b = o.boundingBox
            rows.append([c.string, b.minX * W, (1 - b.maxY) * H, b.width * W, b.height * H])
        }
        out[f] = rows
    }
}
let d = try JSONSerialization.data(withJSONObject: out)
try d.write(to: URL(fileURLWithPath: a[2]))
print("ocr \(files.count)")
