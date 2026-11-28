import docx
import os
import re

doc = docx.Document(r"D:\MINOR_PROJECT\ISE_Department_Portal_Design_Phase_Report.docx")
out_dir = r"D:\MINOR_PROJECT\Design_PDF_Diagrams_Clean"
os.makedirs(out_dir, exist_ok=True)

rId_to_image = {}
for rId, part in doc.part.related_parts.items():
    if "image" in part.content_type:
        rId_to_image[rId] = part.blob

paragraphs = doc.paragraphs
for i, p in enumerate(paragraphs):
    xml = p._p.xml
    if "drawing" in xml:
        embeds = re.findall(r'r:embed="([^"]+)"', xml)
        # Check next or previous paragraph for caption
        caption = "Unknown"
        for nearby in range(max(0, i-2), min(len(paragraphs), i+3)):
            t = paragraphs[nearby].text.strip()
            if t.startswith("Fig") or t.startswith("Figure"):
                caption = t
                break
        
        for emb in embeds:
            if emb in rId_to_image:
                clean_name = re.sub(r'[^a-zA-Z0-9_\-\.]', '_', caption)[:60] + ".png"
                path = os.path.join(out_dir, clean_name)
                with open(path, "wb") as f:
                    f.write(rId_to_image[emb])
                print(f"Extracted: {clean_name} ({len(rId_to_image[emb])} bytes)")
