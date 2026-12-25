// recorta: máscaras y caras de una carpeta de fotogramas con Apple Vision (macOS 14 o posterior).
// Compilar:  swiftc -O recorta.swift -o recorta
// Uso:       recorta persona <carpeta con .jpg/.png> <carpeta de salida>   → solo personas          (<nombre>.png)
//            recorta sujeto  <carpeta con .jpg/.png> <carpeta de salida>   → personas + lo que hay delante: micro, portátil, vasos
//            recorta caras   <carpeta con .jpg/.png> <salida.json>         → {"nombre": [[x,y,ancho,alto], …]} en píxeles, origen arriba a la izquierda
// En algún Mac el método por personas o el de sujeto puede no estar disponible (se sabe porque da error). Entonces se usa el de macOS 12, que solo ve personas:
// el micro y el portátil hay que declararlos en «fijos». RECORTA_FORZAR=persona lo fuerza, para probarlo. Código de salida 3 = no ha funcionado ninguno.
// OJO: estas máscaras son el PUNTO DE PARTIDA, nunca el resultado. Cortan el pelo a tijera y cambian en cada fotograma. El borde bueno lo saca p5_mascaras.py.
import CoreImage
import Foundation
import Vision
import ImageIO
import UniformTypeIdentifiers

let a = CommandLine.arguments
guard a.count > 3 else { print("uso: recorta persona|sujeto|caras <entrada> <salida>"); exit(1) }
let ctx = CIContext()
func guarda(_ b: CVPixelBuffer, _ u: URL) {
  let ci = CIImage(cvPixelBuffer: b); ctx.clearCaches()
  try? ctx.writePNGRepresentation(of: ci, to: u, format: .L8, colorSpace: CGColorSpace(name: CGColorSpace.linearGray)!)
}
let fs = try FileManager.default.contentsOfDirectory(at: URL(fileURLWithPath: a[2]), includingPropertiesForKeys: nil)
  .filter { ["png", "jpg"].contains($0.pathExtension) }.sorted { $0.path < $1.path }
if a[1] != "caras" { try? FileManager.default.createDirectory(at: URL(fileURLWithPath: a[3]), withIntermediateDirectories: true) }
var caras = [String: [[Int]]](); let candado = NSLock(); let forzar = ProcessInfo.processInfo.environment["RECORTA_FORZAR"] == "persona"
var plan = 0, rotos = 0; var motivo = ""
func antiguo(_ h: VNImageRequestHandler, _ f: URL, _ u: URL) {   // macOS 12: todas las personas juntas, a menos resolución
  let r = VNGeneratePersonSegmentationRequest(); r.qualityLevel = .accurate; r.outputPixelFormat = kCVPixelFormatType_OneComponent8
  do { try h.perform([r]) } catch { candado.lock(); rotos += 1; motivo = error.localizedDescription; candado.unlock(); return }
  guard let b = r.results?.first?.pixelBuffer, let g = CIImage(contentsOf: f) else { return }
  let m = CIImage(cvPixelBuffer: b), e = m.transformed(by: CGAffineTransform(scaleX: g.extent.width / m.extent.width, y: g.extent.height / m.extent.height))
  try? ctx.writePNGRepresentation(of: e.cropped(to: g.extent), to: u, format: .L8, colorSpace: CGColorSpace(name: CGColorSpace.linearGray)!); candado.lock(); plan += 1; candado.unlock()
}

DispatchQueue.concurrentPerform(iterations: fs.count) { i in autoreleasepool {
  let f = fs[i], h = VNImageRequestHandler(url: f, options: [:]), n = f.deletingPathExtension().lastPathComponent
  switch a[1] {
  case "persona", "sujeto":
    let u = URL(fileURLWithPath: a[3]).appendingPathComponent(n + ".png")
    if forzar { antiguo(h, f, u); return }
    do {
      if a[1] == "persona" {
        let r = VNGeneratePersonInstanceMaskRequest(); try h.perform([r])
        if let q = r.results?.first { guarda(try q.generateScaledMaskForImage(forInstances: q.allInstances, from: h), u) }
      } else {
        let r = VNGenerateForegroundInstanceMaskRequest(); try h.perform([r])
        if let q = r.results?.first { guarda(try q.generateScaledMaskForImage(forInstances: q.allInstances, from: h), u) }
      }
    } catch { antiguo(VNImageRequestHandler(url: f, options: [:]), f, u) }
  default:
    guard let s = CGImageSourceCreateWithURL(f as CFURL, nil), let p = CGImageSourceCopyPropertiesAtIndex(s, 0, nil) as? [CFString: Any],
          let w = p[kCGImagePropertyPixelWidth] as? Double, let al = p[kCGImagePropertyPixelHeight] as? Double else { return }
    let r = VNDetectFaceRectanglesRequest(); try? h.perform([r])
    let L = (r.results ?? []).filter { $0.confidence > 0.5 }.map { o -> [Int] in let b = o.boundingBox
      return [Int(b.minX * w), Int((1 - b.maxY) * al), Int(b.width * w), Int(b.height * al)] }.sorted { $0[0] < $1[0] }
    candado.lock(); caras[n] = L; candado.unlock()
  }
} }
if a[1] == "caras" { try JSONSerialization.data(withJSONObject: caras, options: [.sortedKeys]).write(to: URL(fileURLWithPath: a[3])) }
if plan > 0 && !forzar { print("AVISO: \(plan) de \(fs.count) con el método antiguo de Apple (solo personas)") }
if rotos > 0 { print("ERROR en \(rotos) de \(fs.count): \(motivo)"); if rotos == fs.count { exit(3) } }
