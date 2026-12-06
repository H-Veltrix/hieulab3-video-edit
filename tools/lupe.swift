// Dựng khung "kính lúp": làm mờ các vùng, cắt-phóng theo khung chỉ định, vẽ viền vàng.
// Dùng: lupe <thư_mục_vào> <plan.json> <thư_mục_ra>
// plan.json: {"f0180.png": {"crop":[x,y,w,h], "blur":[[x,y,w,h],...], "hl":[x,y,w,h] | null}, ...}  (toạ độ khung gốc, gốc trên-trái)
import Foundation
import CoreImage
import ImageIO
import UniformTypeIdentifiers
let a = CommandLine.arguments
let inDir = URL(fileURLWithPath: a[1]), outDir = URL(fileURLWithPath: a[3])
let plan = try JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: a[2]))) as! [String: [String: Any]]
let ctx = CIContext()
let OW = 1080, OH = 1920
let cs = CGColorSpaceCreateDeviceRGB()
var n = 0
for (f, p) in plan.sorted(by: { $0.key < $1.key }) {
    autoreleasepool {
        guard let src = CGImageSourceCreateWithURL(inDir.appendingPathComponent(f) as CFURL, nil),
              let cg = CGImageSourceCreateImageAtIndex(src, 0, nil) else { return }
        let H = CGFloat(cg.height)
        var img = CIImage(cgImage: cg)
        for b in (p["blur"] as? [[Double]]) ?? [] {
            let r = CGRect(x: b[0], y: Double(H) - b[1] - b[3], width: b[2], height: b[3]).intersection(img.extent)
            if r.isEmpty { continue }
            let bl = img.cropped(to: r.insetBy(dx: -40, dy: -40)).clampedToExtent()
                .applyingGaussianBlur(sigma: 16).cropped(to: r)
            img = bl.composited(over: img)
        }
        let c = p["crop"] as! [Double]
        let cr = CGRect(x: c[0], y: Double(H) - c[1] - c[3], width: c[2], height: c[3])
        let sx = CGFloat(OW) / cr.width, sy = CGFloat(OH) / cr.height
        let out = img.cropped(to: cr).transformed(by: CGAffineTransform(translationX: -cr.minX, y: -cr.minY))
            .transformed(by: CGAffineTransform(scaleX: sx, y: sy))
        guard let rc = ctx.createCGImage(out, from: CGRect(x: 0, y: 0, width: OW, height: OH)),
              let g = CGContext(data: nil, width: OW, height: OH, bitsPerComponent: 8, bytesPerRow: 0, space: cs,
                                bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return }
        g.draw(rc, in: CGRect(x: 0, y: 0, width: OW, height: OH))
        if let h = p["hl"] as? [Double] {
            let r = CGRect(x: (h[0] - c[0]) * Double(sx), y: Double(OH) - (h[1] - c[1] + h[3]) * Double(sy),
                           width: h[2] * Double(sx), height: h[3] * Double(sy))
            let al = (p["hla"] as? Double) ?? 1.0
            g.setStrokeColor(CGColor(red: 0.91, green: 0.77, blue: 0.28, alpha: al))
            g.setLineWidth(8)
            g.addPath(CGPath(roundedRect: r, cornerWidth: 26, cornerHeight: 26, transform: nil)); g.strokePath()
        }
        guard let im = g.makeImage(),
              let dst = CGImageDestinationCreateWithURL(outDir.appendingPathComponent(f) as CFURL, UTType.png.identifier as CFString, 1, nil) else { return }
        CGImageDestinationAddImage(dst, im, nil); CGImageDestinationFinalize(dst); n += 1
    }
}
print("lupe \(n)")
