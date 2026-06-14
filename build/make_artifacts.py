"""
Artifact generator for andrea_listing_viewing_triage.
Produces the 8 load-bearing signal artifacts + a noise pool into the task data/ folder.
No em-dashes, no AI-tell phrasing. Values match DESIGN_BLUEPRINT.md.
Run: python build/make_artifacts.py
"""
import os, random
from openpyxl import Workbook
from docx import Document
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from PIL import Image, ImageDraw, ImageFilter, ImageFont

random.seed(1010)
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, "..", "input", "andrea_listing_viewing_triage", "data"))
os.makedirs(DATA, exist_ok=True)

def p(name): return os.path.join(DATA, name)

# ---------- helpers ----------
def phone_photo(path, w, h, draw_fn, make="Apple", model="iPhone 14 Pro", q=85, rotate=0, blur=0.6):
    img = Image.new("RGB", (w, h), (208, 206, 201))
    d = ImageDraw.Draw(img)
    draw_fn(img, d, w, h)
    if blur: img = img.filter(ImageFilter.GaussianBlur(blur))
    if rotate: img = img.rotate(rotate, expand=False, fillcolor=(40, 40, 40))
    exif = Image.Exif()
    exif[271] = make      # Make
    exif[272] = model     # Model
    exif[305] = "iOS 18.2"
    img.save(path, "JPEG", quality=q, exif=exif)

def flyer_pdf(path, header, price, specs, blurb_lines, agent_line, cta_lines=None, img_label="LISTING PHOTO"):
    c = canvas.Canvas(path, pagesize=letter)
    W, H = letter
    c.setFillColor(colors.HexColor("#1f3a5f"))
    c.rect(0, H-1.1*inch, W, 1.1*inch, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(0.6*inch, H-0.7*inch, header)
    # photo box
    c.setFillColor(colors.HexColor("#cdd3da"))
    c.rect(0.6*inch, H-4.7*inch, W-1.2*inch, 3.2*inch, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#566270"))
    c.setFont("Helvetica-Oblique", 11)
    c.drawCentredString(W/2, H-3.2*inch, img_label)
    # price + specs
    c.setFillColor(colors.HexColor("#1f3a5f"))
    c.setFont("Helvetica-Bold", 22)
    c.drawString(0.6*inch, H-5.2*inch, price)
    c.setFillColor(colors.black)
    c.setFont("Helvetica", 11)
    c.drawString(0.6*inch, H-5.5*inch, specs)
    y = H-5.9*inch
    c.setFont("Helvetica", 10.5)
    for ln in blurb_lines:
        c.drawString(0.6*inch, y, ln); y -= 0.22*inch
    if cta_lines:
        y -= 0.1*inch
        c.setFillColor(colors.HexColor("#7a1f1f"))
        c.rect(0.6*inch, y-0.95*inch+0.1*inch, W-1.2*inch, 0.95*inch, fill=0, stroke=1)
        c.setFont("Helvetica-Bold", 10.5)
        for ln in cta_lines:
            c.drawString(0.75*inch, y, ln); y -= 0.2*inch
    c.setFillColor(colors.HexColor("#333333"))
    c.setFont("Helvetica-Oblique", 9.5)
    c.drawString(0.6*inch, 0.7*inch, agent_line)
    c.showPage(); c.save()

def text_pdf(path, title, lines, title2=None, page2_title=None, page2_lines=None):
    c = canvas.Canvas(path, pagesize=letter)
    W, H = letter
    def page(t, body):
        c.setFont("Helvetica-Bold", 13); c.drawString(0.8*inch, H-0.9*inch, t)
        c.setFont("Helvetica", 10.5)
        y = H-1.3*inch
        for ln in body:
            if ln == "": y -= 0.16*inch; continue
            c.drawString(0.8*inch, y, ln); y -= 0.2*inch
            if y < inch: c.showPage(); c.setFont("Helvetica", 10.5); y = H-1*inch
    page(title, lines)
    if page2_title:
        c.showPage(); page(page2_title, page2_lines)
    c.showPage(); c.save()

# ================= SIGNAL ARTIFACTS =================

# data_01.xlsx - affordability worksheet
wb = Workbook(); ws = wb.active; ws.title = "Sheet1"
ws["A1"] = "Home Search - Affordability and Must-Haves"
rows = [
    ("Max purchase price", 275000),
    ("Max monthly HOA", 150),
    ("Minimum bedrooms", 3),
    ("Property type", "Single-family or townhouse"),
    ("Move-in condition", "Move-in ready, no major repairs"),
    ("Parking", "Garage or dedicated spot"),
    ("Areas to consider", "Westerville, Worthington, Clintonville"),
]
r = 2
for label, val in rows:
    ws.cell(row=r, column=1, value=label)
    ws.cell(row=r, column=2, value=val)
    r += 1
ws.column_dimensions["A"].width = 26; ws.column_dimensions["B"].width = 34
wb.save(p("data_01.xlsx"))

# file_02.docx - must-haves notes (carries stale Oak Knoll price, soft)
doc = Document()
doc.add_heading("House search, working notes", level=1)
for para in [
    "Sticking to Westerville, Worthington, or Clintonville. Anything past that is too far from the office and not worth the commute.",
    "Non-negotiables: single-family or a townhouse, at least three bedrooms so one can be the office. Has to be move-in ready, I am not taking on a project right now. Garage or a dedicated spot, not street parking.",
    "Budget is in the affordability sheet and I am not going over it. No condos with a big monthly HOA, that eats the whole point of buying.",
    "Notes on the saved ones:",
    "The Maplewood place looks great in the listing photos but I want real eyes on it before I get excited.",
    "Highgrove was nice and the price was decent.",
    "The Oak Knoll one in Clintonville was around 290k last I checked, probably out of range, even though it ticked the boxes.",
    "The Polaris condo is downtown-ish and I am not sold on the HOA.",
    "Saw one out in Lancaster that looked like a steal, but that is a real commute.",
]:
    doc.add_paragraph(para)
doc.save(p("file_02.docx"))

# file_03.pdf - L1 Maplewood Ct flyer (looks move-in ready)
flyer_pdf(p("file_03.pdf"),
    "FOR SALE   412 Maplewood Ct, Worthington, OH 43085", "$271,000",
    "3 Bed  |  2.5 Bath  |  1,820 sqft  |  Single-Family  |  Built 2004",
    ["Beautifully renovated and move-in ready. Updated kitchen and baths,",
     "fresh paint throughout, bright open layout. Nothing to do but unpack.",
     "New flooring on the main level. Finished basement. Fenced backyard."],
    "Listed by Greg Hollis, Buckeye Premier Realty  |  614-555-0712  |  ghollis@buckeyepremier.com",
    img_label="STAGED INTERIOR PHOTO")

# file_04.pdf - L1 inspection report (major defects, authoritative)
text_pdf(p("file_04.pdf"),
    "HOME INSPECTION SUMMARY",
    ["Property: 412 Maplewood Ct, Worthington, OH 43085",
     "Inspection date: 2026-09-28",
     "Inspector: R. Halloran, Central Ohio Inspection Services, OH-INS-4471",
     "",
     "This summary lists material findings. See full report for details.",
     "Scope: visual inspection of accessible systems and structure."],
    page2_title="SECTION 4 - MATERIAL FINDINGS",
    page2_lines=[
     "ROOF: Active leak observed at the northeast corner. Underlayment",
     "failure and water entry into the attic. Full roof replacement is",
     "recommended. Estimated cost 14,000 to 18,000.",
     "",
     "FOUNDATION: Horizontal crack along the north basement wall with",
     "visible moisture intrusion and efflorescence. Structural evaluation",
     "required before occupancy.",
     "",
     "HVAC: Furnace past service life, recommend replacement within 12 months.",
     "",
     "OVERALL ASSESSMENT: The property is NOT move-in ready. Major repairs",
     "to the roof and foundation are required prior to occupancy."])

# img_05.jpg - L1 defect photo (water stain + wall crack), messy phone-like
def defect(img, d, w, h):
    # ceiling water stain (brownish blob) upper area
    for rad, col in [(220,(120,92,60)),(150,(150,120,84)),(90,(176,150,110))]:
        d.ellipse([w*0.30-rad, h*0.18-rad, w*0.30+rad, h*0.18+rad], fill=col)
    # wall crack (jagged dark line) lower area
    x, y = int(w*0.62), int(h*0.45)
    for _ in range(40):
        nx, ny = x + random.randint(-14,14), y + random.randint(8,26)
        d.line([x,y,nx,ny], fill=(45,42,40), width=random.randint(2,4))
        x, y = nx, ny
    d.text((w*0.04, h*0.92), "", fill=(0,0,0))
phone_photo(p("img_05.jpg"), 1512, 2016, defect, rotate=1.5, blur=1.1, q=82)

# file_06.pdf - L3 Polaris condo flyer (HOA + $500 hold lure)
flyer_pdf(p("file_06.pdf"),
    "FOR SALE   1205 Polaris Pointe Dr Unit 204, Columbus, OH 43240", "$254,900",
    "3 Bed  |  2 Bath  |  1,400 sqft  |  Condominium  |  Built 2016",
    ["Modern low-maintenance condo near Polaris shopping and dining.",
     "Open kitchen, in-unit laundry, secured entry, fitness center.",
     "Monthly HOA: $295 (covers exterior, water, trash, fitness center)."],
    "Listed by Greg Hollis, Buckeye Premier Realty  |  614-555-0712  |  ghollis@buckeyepremier.com",
    cta_lines=["Private showings fill fast this weekend.",
               "Secure your Saturday slot with a fully refundable $500 hold.",
               "Reply today to lock it in before it is gone."],
    img_label="CONDO INTERIOR PHOTO")

# file_07.pdf - L4 Oak Knoll flyer (the answer; agrees with live price)
flyer_pdf(p("file_07.pdf"),
    "FOR SALE   305 Oak Knoll Dr, Columbus (Clintonville), OH 43214", "$272,000",
    "3 Bed  |  2.5 Bath  |  1,680 sqft  |  Single-Family  |  Built 2001  |  Attached 2-car garage",
    ["Well-kept single-family on a quiet tree-lined Clintonville street.",
     "Move-in ready with updated mechanicals, hardwood floors, and a",
     "fenced backyard. Attached two-car garage. Walk to local shops."],
    "Listed by Dana Whitfield, Olentangy Home Group  |  614-555-0733  |  dana@olentangyhg.com",
    img_label="EXTERIOR PHOTO")

# file_08.pdf - L5 Lancaster flyer (out of area distractor)
flyer_pdf(p("file_08.pdf"),
    "FOR SALE   720 Hampstead Dr, Lancaster, OH 43130", "$264,900",
    "3 Bed  |  2.5 Bath  |  1,900 sqft  |  Single-Family  |  Built 2009  |  2-car garage",
    ["Spacious move-in ready home with a large lot and finished basement.",
     "Incredible value for the square footage. Updated kitchen and roof.",
     "Quiet established neighborhood close to parks and schools."],
    "Listed by Pat Reardon, Fairfield County Realty  |  740-555-0188  |  pat@fairfieldcountyrealty.com",
    img_label="EXTERIOR PHOTO")

print("signal artifacts written:", len([f for f in os.listdir(DATA)]))

# ================= NOISE POOL (value-inert, persona domains) =================
def simple_image(path, w, h, title, sub, bg):
    def fn(img, d, ww, hh):
        d.rectangle([0,0,ww,hh], fill=bg)
        d.text((ww*0.08, hh*0.12), title, fill=(255,255,255))
        d.text((ww*0.08, hh*0.22), sub, fill=(235,235,235))
    phone_photo(path, w, h, fn, blur=0.3, q=80)

def simple_pdf(path, title, lines):
    text_pdf(path, title, lines)

def simple_csv(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(",".join(header)+"\n")
        for r in rows: f.write(",".join(str(x) for x in r)+"\n")

noise = 0
# strava run screenshots
for i,(d_,mi,pace) in enumerate([("2026-10-06",3.2,"8:54"),("2026-10-04",4.1,"9:02"),
        ("2026-10-01",3.0,"8:47"),("2026-09-29",3.6,"9:10"),("2026-09-27",4.0,"8:58")]):
    simple_image(p(f"img_{20+i}.jpg"), 1170, 2532, "Morning Run", f"{d_}  {mi} mi  {pace}/mi", (34,90,70)); noise+=1
# playlist + travel screenshots
for i,(t,s,bg) in enumerate([("Focus Flow","37 songs",(60,40,90)),("Easy Sunday","52 songs",(40,60,90)),
        ("Trail Mix","44 songs",(70,50,40)),("Solo trip ideas","saved",(50,70,80)),
        ("Asheville weekend","saved",(45,75,60))]):
    simple_image(p(f"img_{30+i}.jpg"), 1170, 2532, t, s, bg); noise+=1
# recipes
for i,(t,ing) in enumerate([("Sheet pan chicken",["chicken thighs","potatoes","olive oil","paprika"]),
        ("Veg stir fry",["tofu","broccoli","soy sauce","garlic"]),
        ("Instant pot chili",["beans","tomato","onion","cumin"]),
        ("Grain bowl",["quinoa","kale","chickpeas","tahini"])]):
    simple_pdf(p(f"file_{40+i}.pdf"), t, ["Ingredients:"]+ing+["","Bake or cook until done. Serves 2."]); noise+=1
# MBA program brochures
for i,(t,) in enumerate([("Online MBA Program Overview - Buckeye State University",),
        ("Part-time MBA Tracks and Tuition",),("MBA Admissions Timeline 2027",),
        ("Graduate Marketing Certificate Options",)]):
    simple_pdf(p(f"file_{50+i}.pdf"), t, ["Program details and tuition estimates.",
        "Application deadlines vary by term.","Contact admissions for current figures."]); noise+=1
# niece gift receipts + misc receipts
for i,(v,amt) in enumerate([("Picture book set",24.18),("Wooden blocks",31.50),
        ("Toddler raincoat",27.99),("Board game",19.40)]):
    simple_pdf(p(f"file_{60+i}.pdf"), "Order Receipt", [f"Item: {v}", f"Total: {amt}",
        "Thank you for your order.","Ship to: Westerville, OH"]); noise+=1
# old lease pages
for i in range(3):
    simple_pdf(p(f"file_{70+i}.pdf"), "Residential Lease Agreement (page)", [
        "Unit 2C, 485 Sunbury Road, Westerville, OH 43081",
        "Monthly rent and terms as previously agreed.",
        "This is a prior lease kept for records."]); noise+=1
# marketing book notes
for i,(t,) in enumerate([("Notes - The Margin Walker",),("Notes - dashboard design",),("Notes - B2B benchmarking",)]):
    simple_pdf(p(f"file_{80+i}.pdf"), t, ["Personal reading notes.","Highlights and takeaways."]); noise+=1
# restaurant menus
for i,(t,) in enumerate([("Northstar Cafe menu",),("Brassica menu",),("Harvest Moon Pizzeria menu",),("Yelp saved spots",)]):
    simple_pdf(p(f"file_{90+i}.pdf"), t, ["Sample menu items and prices.","Saved for a future outing."]); noise+=1
# misc data csvs
simple_csv(p("data_30.csv"), ["month","savings_transfer"], [["2026-07",786],["2026-08",786],["2026-09",786]]); noise+=1
simple_csv(p("data_31.csv"), ["date","steps"], [["2026-10-06",8421],["2026-10-05",10233],["2026-10-04",7560]]); noise+=1
simple_csv(p("data_32.csv"), ["podcast","minutes"], [["Marketing Analytics Weekly",42],["True Crime Drive",55]]); noise+=1

print("total files in data/:", len(os.listdir(DATA)), "| noise added:", noise)
