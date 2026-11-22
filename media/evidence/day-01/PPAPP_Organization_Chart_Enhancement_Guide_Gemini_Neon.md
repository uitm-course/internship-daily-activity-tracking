Gemini said

Diagnostic inspection of PPAPP_Organization_Chart_Combined_4K.jpg reveals four compounding degradation mechanisms that dictate the restoration strategy:

Sub-pixel text aliasing: Although the full stitched canvas is 4K-class, each staff card's white-on-black caption bar spans only ~8–14 pixels in vertical height, falling below the Nyquist threshold required to resolve serif/sans-serif strokes or distinguish similar characters (S41 vs. S44, N19 vs. N22).

Specular acrylic glare: Overhead lighting creates severe highlight clipping on the top-most executive portrait (nearly total channel saturation across the face) and localized haze across mid-left sleeves.

Low-contrast visual clutter: Thin pale-yellow connector lines and red/magenta headers (BAHAGIAN / UNIT) sit directly over a high-frequency architectural backdrop (pillars, glass mullions, and the i-Digital / i-Komun / i-Media sculpture), degrading both human readability and automated OCR segmentation.

Stitching resampling loss: Perspective warping and blending during panorama stitching introduce micro-blur and slight geometric waviness across card borders and the building facade text.   
PPAPP_Organization_Chart_Combined_4K.jpg

Because of these constraints, pure end-to-end pixel upscaling will fail: super-resolution models will hallucinate facial identities on glare-washed sleeves and convert unreadable Malay names into plausible-looking gibberish. A decoupled hybrid pipeline—extracting and restoring portraits independently while reconstructing typography and hierarchy in vector space—is the only method that achieves publication-grade fidelity.

1. AI / Deep Learning Face & Image Restoration

Treat face restoration strictly as a cropped, per-portrait batch operation—never run a face restorer over the entire 4K board at once, as low-resolution detections trigger aggressive identity hallucination.

Model Selection & Role Comparison
Model / Tool	Best Role in This Pipeline	Pros	Risks / Limitations
CodeFormer	Primary face restorer for staff portraits	Controllable fidelity weight (
w) balances sharpness against true identity; handles heavy blur gracefully	Low 
w values drift toward dataset priors (altering eye shape, age, or Southeast Asian facial structure)
GFPGAN v1.4	Secondary / fallback face restorer	Fast, conservative texture reconstruction; fewer artifacts around eyeglasses and teeth	Less controllable than CodeFormer; can look slightly smooth on heavily blurred inputs
RestoreFormer++	Severe blur / occlusion cases (e.g., blurry sleeves with glasses or hijab edges)	Multi-head cross-attention preserves global facial context better than local CNNs	Higher compute overhead; less flexible identity-vs-quality tuning than CodeFormer
Real-ESRGAN (RealESRGAN_x2plus)	Non-face torso/clothing upscaling (paired as background upsampler with CodeFormer)	Clean edges on blazers, tudung, collars, and suit lapels	Never use on tiny text—turns blurred glyphs into sharp alien strokes; x4plus looks waxy
SUPIR / Diffusion Upscalers	Background architectural plate only (optional)	Exceptional photographic texture synthesis	Unsafe for official staff portraits or text; actively hallucinates new faces/names and requires high VRAM unless heavily tiled/quantized
Recommended Parameters (Identity-First Configuration)

To keep staff recognizable to colleagues rather than turning them into synthetic lookalikes:

Fidelity weight (CodeFormer): Set -w 0.70 to 0.80 for moderately blurry portraits, and 0.60 to 0.65 only for severely degraded crops. Never drop below 0.50 on official staff directories.

Upscaling factor: Use 2x (-s 2) with --bg_upsampler realesrgan (RealESRGAN_x2plus). Upscaling tiny 60×80 px crops by 4x forces the network to invent too much high-frequency skin texture.

Face detector: Use retinaface_resnet50 (more reliable than dlib on low-res, angled, or partially glare-obscured faces).

Execution footprint: CodeFormer + RealESRGAN_x2plus on cropped ~256–512 px portraits runs cleanly within 4–6 GB VRAM locally.

Bash
# Example batch command for cropped portrait tiles (CodeFormer CLI)
python inference_codeformer.py \
  -w 0.75 \
  -s 2 \
  --input_path ./crops_portraits_raw \
  --output_path ./crops_portraits_restored \
  --detection_model retinaface_resnet50 \
  --bg_upsampler realesrgan

Handling Specular Glare & Reflections (Pre-Restoration)

Neural face restorers treat white glare patches as bright skin, white hair, or fog—locking the artifact permanently into the restored image. Address glare before inference:

Check raw pre-stitch source photos first: Because the physical board was shot across multiple angles, a sleeve washed out by overhead lights in one frame often has far less reflection in an adjacent overlapping shot. Always harvest each portrait from the specific raw tile where that sleeve has the cleanest lighting.

Pre-process localized haze: For mild-to-moderate milky glare (where pixel values are elevated but not clipped to 255), apply local Dehaze / Black-point recovery or LAB-space CLAHE (clipLimit=2.0, tileGridSize=(4,4)) plus a gentle highlight-compression curve before feeding into CodeFormer.

Respect the clipping ceiling: On the top-most executive portrait, large regions of the face hit hard white saturation (RGB ≈ 255,255,255), meaning zero underlying reflectance signal exists. Do not rely on AI hallucination here—replace that portrait using PPAPP's official website directory (penanglib.gov.my), press releases, or an original headshot if accessible.   
PPAPP_Organization_Chart_Combined_4K.jpg

2. Text Deblurring & OCR / Transcription Pipeline

Running OCR directly on the stitched 4K image will produce high error rates on staff names and JPA grade codes. Treat text recovery as a source-level extraction and verification problem.

Step A: Deterministic Pre-OCR Enhancement (Use Raw Tiles)

Always crop text labels from the original un-stitched camera photos before homography warping and JPEG re-compression degrade edge acuity:

Per-card perspective rectification: Locate the 4 corners of each card frame and rectify it via cv2.getPerspectiveTransform() with cv2.INTER_CUBIC or cv2.INTER_LANCZOS4.

Color-space & contrast isolation:

For white text on dark card footers: Convert to CIELAB, extract the L channel, invert to dark-on-light (which most OCR models prefer), and apply mild CLAHE.

For white text on red/magenta BAHAGIAN and UNIT banners: Extract the Green or Blue RGB channel (where red/magenta backgrounds drop near dark gray while white text stays near 255), producing far higher contrast than standard grayscale conversion.

Optical sharpening (not GAN upscaling): Apply Richardson-Lucy deconvolution (5–10 iterations with a small Gaussian PSF, 
𝜎
=
0.8
–
1.2
σ=0.8–1.2) if the raw crop suffers slight camera defocus, or a restrained Unsharp Mask (radius=1.0, amount=120%, threshold=2). Avoid Real-ESRGAN on small text—it sharpens noise into false diacritics and wrong digits.

Step B: Multi-Stage OCR + Vision-LLM + Ground-Truth Pipeline

Automated Card Slicing & Spatial Indexing: Detect the dark rectangular card frames via OpenCV contour filtering (or a lightweight box detector) and save each crop alongside its normalized (x, y) centroid. Sorting by (x, y) preserves the exact column/branch hierarchy under each BAHAGIAN and UNIT.

Engine Selection:

PaddleOCR (PP-OCRv4) or Surya OCR outperform vanilla Tesseract on low-resolution photographic signage and colored banners.

Run OCR on upsampled (2x Lanczos) inverted crops—not the full chart.

Vision-LLM Structured Extraction with Malaysian Public-Sector Priors: Feed individual zoomed card crops (grouped 4–6 per high-res contact sheet) to a strong multimodal model (e.g., Gemini 2.5 Pro or local Qwen2.5-VL) using strict JSON output. Supply explicit domain constraints in the system prompt:

Valid Malaysian naming conventions (Bin, Binti, Hj., Hjh., Dr., Pn., En., Ts.).

Valid Malaysian public-sector / library service scheme codes (S54, S52, S48, S44, S41, S32, S29, S22, S19, N29, N22, N19, W29, W19, FA29, FT19, or updated SSPA grade equivalents if reflected on the board).

Anti-hallucination rule: Explicitly instruct the VLM to output [UNREADABLE] and a confidence: "low" flag whenever glyphs are ambiguous rather than guessing.

Mandatory Ground-Truth Reconciliation: Cross-check every extracted name, designation, and grade against PPAPP's official online staff directory (Direktori Pegawai PPAPP) or official administrative listings. In an official academic report or internship logbook, a single hallucinated syllable in a supervisor's or director's name is a critical error.

3. Hybrid / Vector Re-creation Approach

For an academic report or official logbook, rebuilding the chart as a clean vector layout populated with restored portrait cutouts will outperform any pixel-restoration pipeline by an order of magnitude.

Why Hybrid Vector Reconstruction Beats Pure Pixel Upscaling

Print legibility on A4 / A3: A 3-meter physical lobby board scaled down onto an A4 landscape page shrinks raster caption text into unreadable 3-pixel smudges. Vector typography renders razor-sharp at 300–600 DPI and remains crisp when zoomed in digital PDF submissions.

Signal-to-noise ratio: Removing (or fading to a 10% opacity watermark) the busy PPAPP building photograph eliminates visual competition behind the thin yellow connector lines and department headers, while also saving toner/ink in printed copies.

Uniformity & accuracy: Vacant white slots, slightly crooked physical sleeves, overhead lighting gradients, and stitching seams are eliminated completely.

Zero-friction corrections: When a grade code, spelling, or vacancy status changes during review, updating a single text field takes seconds instead of re-editing raster pixels.

Recommended Tooling Architectures
Approach	Tool Stack	Strengths	Best Use Case
Programmatic Data-Driven (Recommended)	JSON/YAML data + Python/Jinja2 → HTML/CSS (Flex/Grid + SVG lines) → Playwright / WeasyPrint PDF & 300-DPI PNG	Single source of truth; mathematically perfect alignment; instant re-renders when fixing a typo; exports crisp vector PDF/SVG	Engineers/developers comfortable with HTML/CSS/Python who want repeatable, publication-grade precision
Interactive Vector Design	Figma (Auto Layout + Card Components + Google Sheets Sync plugin)	Pixel-precise visual tweaking; easy to drag connector lines and drop in SVG logos; exports clean PDF/SVG	Users wanting direct WYSIWYG layout control with strong typography
Desktop Publishing	Adobe Illustrator / InDesign	Full CMYK print preflight control and master styling	Formal printed brochures or large-format wall reprints
Rapid Diagramming	Draw.io (diagrams.net)	Free, fast, built-in org-chart connectors, exports SVG/PDF	Quick turnaround where minimal custom styling is needed
Visual Normalization for Portrait Cutouts

Even after CodeFormer restoration, raw cutouts taken from different regions of the physical board will have mismatched exposure and color cast (warmer on the left, cooler/darker near the top-right vignette). Standardize them automatically before inserting into the vector layout:   
PPAPP_Organization_Chart_Combined_4K.jpg

Consistent aspect ratio & head alignment: Use facial landmarks (from RetinaFace/MediaPipe) to align eye lines horizontally across every card (e.g., eyes positioned consistently at 38–42% from the top of a 3:4 portrait frame).

Optional background standardization: Run an open-source matting model (BiRefNet or RMBG-2.0) on each restored portrait to replace uneven/glared studio backdrops with a uniform neutral light-gray or soft institutional blue gradient.

Batch white-balance & luminance matching: Match mean luminance and skin-tone neutral balance across all cutouts (e.g., via OpenCV histogram/LAB mean-std matching against your cleanest reference portrait) so the entire chart looks photographed in one studio session.

4. Actionable Step-by-Step Workflow

Follow this end-to-end roadmap to move from your physical board captures to a crisp, publication-ready chart:

Archive the Stitched 4K Image as a Spatial Map Only

Use PPAPP_Organization_Chart_Combined_4K.jpg solely to map the macro structure: 3 top management tiers, 6 BAHAGIAN columns, sub-UNIT groupings, vacant slots, and connector routing.   
PPAPP_Organization_Chart_Combined_4K.jpg

Locate your original un-stitched raw photos for all portrait and text extraction.

Build the Verified Org-Chart Schema (ppapp_org.json)

Map every department (Bahagian Khidmat Pengurusan, Bahagian Pengurusan dan Pembangunan Koleksi, Bahagian Perancangan dan Pembangunan, Bahagian Teknologi Maklumat, Bahagian Perkhidmatan..., Bahagian Rangkaian Perpustakaan) and unit (Unit Pentadbiran dan Sumber Manusia, Unit Kewangan, Unit Perolehan Koleksi, Unit Pendokumentasian dan Teknikal, Unit Gerakan Literasi, Unit Perkhidmatan Maklumat, Cawangan, Pekan, Desa, Bergerak).   
PPAPP_Organization_Chart_Combined_4K.jpg

Extract raw zoomed crops of every card footer, run PaddleOCR or a Vision-LLM for draft transcription, and cross-verify 100% of names, titles, grades, and vacant slots against PPAPP's official staff directory or internal records.

Harvest & Clean Staff Portraits (Per-Tile Best-Frame Selection)

Crop each portrait from the raw photo with the least specular glare and sharpest focus.

For severe glare-clipped portraits (such as the top-most executive card), source a clean replacement headshot from official PPAPP publications/directory rather than letting AI fabricate facial features.

Run mild glare/dehaze correction on hazy crops, then batch-process through CodeFormer (w=0.75, scale=2, RealESRGAN_x2plus).

Mandatory Identity QA: Visually compare every restored portrait side-by-side with its raw crop at 100% zoom. If any face looks altered, bump w up to 0.85 or fall back to GFPGAN v1.4.

Normalize Cutouts & Gather Vector Logos

Align eye-lines and crop all portraits uniformly to 3:4 (e.g., 600×800 px PNG).

Harmonize exposure/white balance across all cards; optionally standardize backdrops with BiRefNet.

Obtain clean vector (SVG/EPS) or high-res transparent PNG versions of the three header emblems (PPAPP logo, Penang State crest, and Penang2030 logo) rather than cropping them from the photographed board.   
PPAPP_Organization_Chart_Combined_4K.jpg

Reconstruct the Vector Layout

Option A (Code-first): Write a clean HTML/CSS Grid + SVG connector template driven by ppapp_org.json and render to vector PDF + 300-DPI PNG via headless Chromium (Playwright) or WeasyPrint.

Option B (GUI-first): Build a single master Staff Card component in Figma (Photo Frame + Name + Position + Grade), bind your verified CSV/JSON, and route crisp orthogonal connectors using the institutional red (BAHAGIAN) and magenta (UNIT) palette.

Background choice: Use a clean white or ultra-light gray canvas for maximum academic report readability. If you want to honor the wall board's visual identity, place a clean, straightened photo of the PPAPP building behind the chart at 8–12% opacity with a white overlay veil so connector lines and text retain high contrast.

Export & Print-Scale Preflight

Sizing for Reports: With 6 major departments and 30+ staff cards, squeezing the full chart into A4 portrait will shrink text below readable limits. Design natively for A3 Landscape (as a foldout appendix) or A4 Landscape with minimum caption text size 
≥
6.5
–
7
 pt
≥6.5–7 pt (if inserting into an A4 portrait document, consider splitting into an Overview Chart + per-Bahagian detail charts, or rotating full-page landscape).   
PPAPP_Organization_Chart_Combined_4K.jpg

Export formats: Save a Vector PDF (for direct insertion into LaTeX/PDF reports or crisp printing) and a 300–600 DPI lossless PNG (for Microsoft Word / DOCX embedding, since Word can inconsistently rasterize complex SVGs).

If you'd like to move directly into implementation, I can write either a Python batch script to detect/crop/align/normalize the portraits and run CodeFormer, or a complete JSON-driven HTML/SVG generator matching PPAPP's exact 6-department hierarchy so you only need to plug in the verified names and restored image paths. Which part would you like to build first?




