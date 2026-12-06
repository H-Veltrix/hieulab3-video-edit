// Tách người khỏi nền cho từng khung PNG bằng Apple Vision (VNGeneratePersonSegmentationRequest).
// Dùng: swift segment.swift <thư_mục_vào> <thư_mục_ra>  -> ghi mặt nạ xám (trắng = người) cùng tên file.
import Foundation
import Vision
import CoreImage
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: segment <in> <out>"); exit(1) }
let inDir = URL(fileURLWithPath: args[1]), outDir = URL(fileURLWithPath: args[2])
let files = try FileManager.default.contentsOfDirectory(atPath: inDir.path).filter { $0.hasSuffix(".png") }.sorted()
let ctx = CIContext(options: [.workingColorSpace: NSNull()])
let gray = CGColorSpaceCreateDeviceGray()
let req = VNGeneratePersonSegmentationRequest()
req.qualityLevel = .accurate
req.outputPixelFormat = kCVPixelFormatType_OneComponent8
var done = 0
for f in files {
    autoreleasepool {
        let url = inDir.appendingPathComponent(f)
        guard let src = CGImageSourceCreateWithURL(url as CFURL, nil),
              let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { print("skip \(f)"); return }
        let handler = VNImageRequestHandler(cgImage: img, options: [:])
        do { try handler.perform([req]) } catch { print("err \(f): \(error)"); return }
        guard let mask = req.results?.first?.pixelBuffer else { print("no mask \(f)"); return }
        var ci = CIImage(cvPixelBuffer: mask)
        let sx = CGFloat(img.width) / ci.extent.width, sy = CGFloat(img.height) / ci.extent.height
        ci = ci.transformed(by: CGAffineTransform(scaleX: sx, y: sy))
        let rect = CGRect(x: 0, y: 0, width: img.width, height: img.height)
        guard let cg = ctx.createCGImage(ci, from: rect, format: .L8, colorSpace: gray) else { print("render fail \(f)"); return }
        let outURL = outDir.appendingPathComponent(f)
        guard let dest = CGImageDestinationCreateWithURL(outURL as CFURL, UTType.png.identifier as CFString, 1, nil) else { return }
        CGImageDestinationAddImage(dest, cg, nil)
        CGImageDestinationFinalize(dest)
        done += 1
    }
}
if let first = req.results?.first?.pixelBuffer {
    print("mask size: \(CVPixelBufferGetWidth(first))x\(CVPixelBufferGetHeight(first))")
}
print("done \(done)/\(files.count)")
