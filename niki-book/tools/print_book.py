"""Build the files a print-on-demand book printer asks for: one PDF of single pages with bleed, and wrap-around cover PDFs.

Each page is a 300 dpi CMYK picture of the art with the words on top as real (vector) type, body text in black ink only, saved
as PDF/X-3:2002. Page order suits a book that opens on a single right-hand page: key, then month spreads, then a closing page.
usage (from niki-book/): python3 tools/print_book.py          needs pikepdf and the printer's profile at out/Blurb_ICC_Profile.icc
"""
import datetime
import io
import json
import os
import subprocess
import sys

import pikepdf
from pikepdf import Array, Dictionary, Name, Operator, String
from PIL import Image, ImageCms

MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november"]
ICC = "out/Blurb_ICC_Profile.icc"
TMP, OUT = "out/print", "out/blurb"
IN = 72.0
BODY = (0x3a, 0x2e, 0x28)                       # --ink in book.css: printed as 100% black

profile = ImageCms.getOpenProfile(ICC)
to_cmyk = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), profile, "RGB", "CMYK",
                                  ImageCms.Intent.RELATIVE_COLORIMETRIC, flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)


def ink(rgb):
    """An sRGB text colour (0-1 floats) as CMYK fractions."""
    c = tuple(round(v * 255) for v in rgb)
    if max(abs(a - b) for a, b in zip(c, BODY)) <= 2:
        return (0, 0, 0, 1)
    px = ImageCms.applyTransform(Image.new("RGB", (1, 1), c), to_cmyk).getpixel((0, 0))
    return tuple(round(v / 255, 3) if v > 7 else 0 for v in px)


def type_layer(pdf, path, seen):
    """The words of one page as a form, with every RGB colour swapped for CMYK."""
    src = pikepdf.open(path)
    assert len(src.pages) == 1, path
    page = src.pages[0]
    ops = []
    for operands, op in pikepdf.parse_content_stream(page):
        o = str(op)
        if o in ("rg", "RG"):
            c = ink([float(v) for v in operands]); seen[tuple(round(float(v) * 255) for v in operands)] = c
            ops.append(([Name.K1 if c == (0, 0, 0, 1) else Name.K0], Operator("gs")))
            ops.append((list(c), Operator("k" if o == "rg" else "K")))
        elif o in ("g", "G"):
            raise SystemExit(f"grey text in {path}")
        elif o in ("BDC", "BMC", "EMC"):
            continue
        elif o == "Do":
            raise SystemExit(f"unexpected picture in the type of {path}")
        else:
            ops.append((operands, op))
    box = [float(v) for v in page.MediaBox]
    form = pdf.make_stream(pikepdf.unparse_content_stream(ops))
    form.Type, form.Subtype, form.BBox = Name.XObject, Name.Form, Array(box)
    res = pdf.copy_foreign(src.make_indirect(page.Resources))
    gs = res.get("/ExtGState", Dictionary())
    for k, g in gs.items():
        assert float(g.get("/ca", 1)) == 1 and float(g.get("/CA", 1)) == 1, f"see-through text in {path}"
        for drop in ("/ca", "/CA", "/BM", "/SMask", "/AIS"):
            if drop in g:
                del g[drop]
    # pure black prints over the art instead of knocking a hole in it, so a hair of misalignment never shows
    gs["/K1"] = Dictionary(Type=Name.ExtGState, OP=True, op=True, OPM=1)
    gs["/K0"] = Dictionary(Type=Name.ExtGState, OP=False, op=False, OPM=0)
    res["/ExtGState"] = gs
    form.Resources = res
    return form, box[2], box[3]


def picture(pdf, png):
    im = ImageCms.applyTransform(Image.open(png).convert("RGB"), to_cmyk)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=95, subsampling=0)
    x = pikepdf.Stream(pdf, b.getvalue())
    x.Type, x.Subtype, x.Width, x.Height = Name.XObject, Name.Image, im.width, im.height
    x.ColorSpace, x.BitsPerComponent, x.Filter = Name.DeviceCMYK, 8, Name.DCTDecode
    x.Decode = Array([1, 0] * 4)                 # PIL stores CMYK JPEGs inverted
    return x


def add_page(pdf, base, w, h, trim, seen):
    """w, h in points; trim = (left, bottom, right, top) in points."""
    form, fw, fh = type_layer(pdf, base + "-text.pdf", seen)
    art = picture(pdf, base + "-art.png")
    s = f"q {w:.3f} 0 0 {h:.3f} 0 0 cm /Art Do Q\nq 1 0 0 1 0 {h - fh:.3f} cm /Type Do Q\n"
    page = pdf.make_indirect(Dictionary(
        Type=Name.Page, MediaBox=Array([0, 0, round(w, 3), round(h, 3)]), BleedBox=Array([0, 0, round(w, 3), round(h, 3)]),
        TrimBox=Array([round(v, 3) for v in trim]),
        Resources=Dictionary(XObject=Dictionary(Art=pdf.make_indirect(art), Type=pdf.make_indirect(form))),
        Contents=pdf.make_stream(s.encode())))
    pdf.pages.append(pikepdf.Page(page))


def save(pdf, path, title):
    now = datetime.datetime.now(datetime.timezone.utc).strftime("D:%Y%m%d%H%M%SZ")
    icc = pdf.make_stream(open(ICC, "rb").read()); icc.N = 4
    pdf.Root.OutputIntents = Array([Dictionary(Type=Name.OutputIntent, S=Name.GTS_PDFX, OutputConditionIdentifier=String("Custom"),
                                               Info=String("GRACoL2006 (printer profile)"), DestOutputProfile=icc)])
    for k, v in dict(Title=title, Creator="tools/print_book.py", Producer="pikepdf", CreationDate=now, ModDate=now,
                     GTS_PDFXVersion="PDF/X-3:2002").items():
        pdf.docinfo["/" + k] = String(v)
    pdf.docinfo["/Trapped"] = Name("/False")
    pdf.save(path, force_version="1.3", object_stream_mode=pikepdf.ObjectStreamMode.disable, deterministic_id=True)
    print(f"{path}: {len(pdf.pages)} pages, {os.path.getsize(path) / 1e6:.1f} MB")


def main():
    os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    book = [("pages/key.html", "p2", "right")]
    for m in MONTHS:
        book += [(f"pages/{m}.html", "p1", "left"), (f"pages/{m}.html", "p2", "right")]
    book.append(("pages/closing.html", "p1", "left"))
    assert len(book) % 2 == 0 and all((side == "right") == (i % 2 == 0) for i, (_, _, side) in enumerate(book))
    covers = {"matte": (17.569, 10.986), "layflat": (17.667, 10.986)}      # inches, from the printer's calculator
    jobs = [[h, i, s, f"{TMP}/{n + 1:02d}"] for n, (h, i, s) in enumerate(book)]
    jobs += [[f"pages/cover_{k}.html", "p1", "cover", f"{TMP}/cover-{k}"] for k in covers]
    if "--keep" not in sys.argv:
        subprocess.run(["node", "tools/print_pages.js"], input=json.dumps(jobs), text=True, check=True)
    seen = {}
    pdf = pikepdf.new()
    w, h, b = 8.125 * IN, 10.25 * IN, 0.125 * IN
    for n, (_, _, side) in enumerate(book):
        add_page(pdf, f"{TMP}/{n + 1:02d}", w, h, (b if side == "left" else 0, b, w if side == "left" else w - b, h - b), seen)
    save(pdf, f"{OUT}/pages.pdf", "Rose, Bud, Thorn")
    for k, (cw, ch) in covers.items():
        pdf = pikepdf.new(); e = 0.306 * IN
        add_page(pdf, f"{TMP}/cover-{k}", cw * IN, ch * IN, (e, e, cw * IN - e, ch * IN - e), seen)
        save(pdf, f"{OUT}/cover-{k}.pdf", "Rose, Bud, Thorn (cover)")
    for rgb, c in seen.items():
        print("type colour", "#%02x%02x%02x" % rgb, "->", " ".join(f"{v * 100:.0f}" for v in c))


if __name__ == "__main__":
    main()
