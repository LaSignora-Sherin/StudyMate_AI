
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas

# Create a blank image
image = Image.new("RGB", (1200, 1600), "white")
draw = ImageDraw.Draw(image)

# Add sample textbook content
font = ImageFont.truetype("arial.ttf", 42)

draw.text(
    (100, 150),
    "Introduction to Machine Learning",
    fill="black",
    font=font
)

draw.text(
    (100, 260),
    "Machine learning enables computers to learn",
    fill="black",
    font=font
)

draw.text(
    (100, 330),
    "patterns from data and make predictions.",
    fill="black",
    font=font
)

draw.text(
    (100, 450),
    "Supervised learning uses labelled training data.",
    fill="black",
    font=font
)

# Save image
image.save("sample_scanned_page.png")

# Convert image into a PDF page
pdf = canvas.Canvas("sample_scanned.pdf", pagesize=(600, 800))
pdf.drawImage(
    "sample_scanned_page.png",
    0, 0,
    width=600,
    height=800
)
pdf.save()

print("Sample scanned PDF created successfully!")
