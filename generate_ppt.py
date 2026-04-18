from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import pptx.oxml.ns as nsmap
from lxml import etree

# Brand colors
DARK_BG = RGBColor(0x0D, 0x1B, 0x2A)       # Deep navy
ACCENT = RGBColor(0x00, 0xB4, 0xD8)          # Cyan/teal
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xE0, 0xE0, 0xE0)
DARK_CARD = RGBColor(0x1A, 0x2D, 0x42)       # Slightly lighter navy for cards
ORANGE = RGBColor(0xFF, 0x8C, 0x00)

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

BLANK_LAYOUT = prs.slide_layouts[6]  # Blank

def set_bg(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, width, height, color, alpha=None):
    shape = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text(slide, text, left, top, width, height, font_size, bold=False,
             color=WHITE, align=PP_ALIGN.LEFT, wrap=True, italic=False):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = "Segoe UI"
    return txBox

def add_bullet_box(slide, items, left, top, width, height, font_size=14, title=None, title_color=ACCENT):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    first = True
    if title:
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        run = p.add_run()
        run.text = title
        run.font.size = Pt(font_size + 2)
        run.font.bold = True
        run.font.color.rgb = title_color
        run.font.name = "Segoe UI"
        first = False
    for item in items:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        run = p.add_run()
        run.text = item
        run.font.size = Pt(font_size)
        run.font.color.rgb = WHITE
        run.font.name = "Segoe UI"
    return txBox

# ─────────────────────────────────────────────────────────────────────────────
# SLIDE 1 — TITLE
# ─────────────────────────────────────────────────────────────────────────────
slide1 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(slide1, DARK_BG)

# Top accent bar
add_rect(slide1, 0, 0, 13.33, 0.08, ACCENT)

# Left decorative strip
add_rect(slide1, 0, 0.08, 0.12, 7.42, ACCENT)

# Diagonal accent rectangle (visual flair)
add_rect(slide1, 9.5, 1.5, 4.0, 4.5, DARK_CARD)

# Slide number / tag
add_text(slide1, "01 / 05", 0.3, 0.15, 3, 0.4, 10, color=ACCENT)

# Main title
add_text(slide1, "Mobile Test Automation", 0.5, 1.6, 8.5, 1.2, 44, bold=True, color=WHITE)
add_text(slide1, "for Telvi TV2Z Android App", 0.5, 2.7, 8.5, 0.9, 30, bold=False, color=ACCENT)

# Divider
add_rect(slide1, 0.5, 3.75, 5.5, 0.05, ACCENT)

# Subtitle
add_text(slide1, "End-to-end login flow automation using Appium,\nJava (TestNG), Python & WebdriverIO", 0.5, 3.95, 8.5, 1.2, 16, color=LIGHT_GRAY)

# Author / company
add_text(slide1, "Alekya Dhandu  ·  TV2Z  ·  April 2026", 0.5, 6.5, 8, 0.5, 12, color=RGBColor(0x88, 0x99, 0xAA), italic=True)

# Right panel tech icons (text-based)
add_text(slide1, "🤖  Appium", 9.7, 2.0, 3.5, 0.5, 15, bold=True, color=ACCENT, align=PP_ALIGN.LEFT)
add_text(slide1, "☕  Java / TestNG", 9.7, 2.7, 3.5, 0.5, 15, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
add_text(slide1, "🐍  Python", 9.7, 3.4, 3.5, 0.5, 15, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
add_text(slide1, "🟨  JavaScript / WDIO", 9.7, 4.1, 3.5, 0.5, 15, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
add_text(slide1, "📱  Android UiAutomator2", 9.7, 4.8, 3.5, 0.5, 15, bold=True, color=WHITE, align=PP_ALIGN.LEFT)

# Bottom bar
add_rect(slide1, 0, 7.42, 13.33, 0.08, ACCENT)


# ─────────────────────────────────────────────────────────────────────────────
# SLIDE 2 — PROJECT OVERVIEW
# ─────────────────────────────────────────────────────────────────────────────
slide2 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(slide2, DARK_BG)
add_rect(slide2, 0, 0, 13.33, 0.08, ACCENT)
add_rect(slide2, 0, 0.08, 0.12, 7.42, ACCENT)
add_rect(slide2, 0, 7.42, 13.33, 0.08, ACCENT)

add_text(slide2, "02 / 05", 0.3, 0.15, 3, 0.4, 10, color=ACCENT)
add_text(slide2, "Project Overview", 0.5, 0.55, 10, 0.9, 32, bold=True, color=WHITE)
add_rect(slide2, 0.5, 1.45, 5, 0.05, ACCENT)

add_text(slide2, "What was built?", 0.5, 1.65, 12, 0.5, 16, bold=True, color=ACCENT)
add_text(slide2,
    "An automated regression suite for the TV2Z Android app login flow,\n"
    "capable of running on real devices and emulators without manual interaction.",
    0.5, 2.15, 12.3, 0.9, 14, color=LIGHT_GRAY)

# Three feature cards
card_data = [
    ("🎯  Goal",
     "Automate the end-to-end\nlogin journey for the Telvi TV2Z\nAndroid application"),
    ("🔄  Flow Automated",
     "Launch App → My Account\n→ Login Screen → Enter Credentials\n→ Accept T&C → Verify Login"),
    ("✅  Outcome",
     "Repeatable, fast regression\nchecks replacing manual QA\nfor login scenarios"),
]
for i, (title, body) in enumerate(card_data):
    x = 0.5 + i * 4.25
    add_rect(slide2, x, 3.2, 3.9, 3.6, DARK_CARD)
    add_rect(slide2, x, 3.2, 3.9, 0.06, ACCENT)
    add_text(slide2, title, x + 0.15, 3.35, 3.6, 0.55, 14, bold=True, color=ACCENT)
    add_text(slide2, body, x + 0.15, 3.95, 3.6, 2.6, 13, color=LIGHT_GRAY)


# ─────────────────────────────────────────────────────────────────────────────
# SLIDE 3 — TECH STACK
# ─────────────────────────────────────────────────────────────────────────────
slide3 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(slide3, DARK_BG)
add_rect(slide3, 0, 0, 13.33, 0.08, ACCENT)
add_rect(slide3, 0, 0.08, 0.12, 7.42, ACCENT)
add_rect(slide3, 0, 7.42, 13.33, 0.08, ACCENT)

add_text(slide3, "03 / 05", 0.3, 0.15, 3, 0.4, 10, color=ACCENT)
add_text(slide3, "Tech Stack", 0.5, 0.55, 10, 0.9, 32, bold=True, color=WHITE)
add_rect(slide3, 0.5, 1.45, 3.5, 0.05, ACCENT)

tech_cards = [
    ("🤖  Appium", "Core mobile automation\nframework (v2.x)\nUiAutomator2 driver", ACCENT),
    ("☕  Java + TestNG", "Primary test language\nTestNG 7.8.0 suite\nMaven build tool", RGBColor(0xFF, 0x8C, 0x00)),
    ("🐍  Python", "Appium Python Client\nv2.11.1  ·  Direct\nWebDriver scripts", RGBColor(0x3B, 0xD4, 0x6A)),
    ("🟨  WebdriverIO", "JS async/await tests\nModern WDIO runner\nNode.js ecosystem", RGBColor(0xFF, 0xD1, 0x66)),
    ("📱  Android SDK", "ADB + UiAutomator2\nTarget: Android 11+\nDevice: Samsung R9PT", RGBColor(0xFF, 0x6B, 0x6B)),
    ("🔌  MCP Servers", "Appium MCP + Playwright\nAI-assisted test runs\nClaude Code integration", RGBColor(0xBB, 0x86, 0xFC)),
]
cols = 3
for idx, (title, body, color) in enumerate(tech_cards):
    row = idx // cols
    col = idx % cols
    x = 0.5 + col * 4.25
    y = 1.65 + row * 2.75
    add_rect(slide3, x, y, 4.0, 2.45, DARK_CARD)
    add_rect(slide3, x, y, 4.0, 0.06, color)
    add_text(slide3, title, x + 0.15, y + 0.12, 3.7, 0.5, 13, bold=True, color=color)
    add_text(slide3, body, x + 0.15, y + 0.65, 3.7, 1.6, 12, color=LIGHT_GRAY)


# ─────────────────────────────────────────────────────────────────────────────
# SLIDE 4 — ARCHITECTURE & IMPLEMENTATION
# ─────────────────────────────────────────────────────────────────────────────
slide4 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(slide4, DARK_BG)
add_rect(slide4, 0, 0, 13.33, 0.08, ACCENT)
add_rect(slide4, 0, 0.08, 0.12, 7.42, ACCENT)
add_rect(slide4, 0, 7.42, 13.33, 0.08, ACCENT)

add_text(slide4, "04 / 05", 0.3, 0.15, 3, 0.4, 10, color=ACCENT)
add_text(slide4, "Architecture & Implementation", 0.5, 0.55, 12, 0.9, 32, bold=True, color=WHITE)
add_rect(slide4, 0.5, 1.45, 6.5, 0.05, ACCENT)

# Left column — design patterns
add_rect(slide4, 0.5, 1.65, 5.8, 5.5, DARK_CARD)
add_rect(slide4, 0.5, 1.65, 5.8, 0.06, ACCENT)
add_text(slide4, "Design Patterns", 0.65, 1.75, 5.5, 0.5, 15, bold=True, color=ACCENT)
patterns = [
    "📐  Page Object Model (POM)",
    "     LoginPage.java abstracts all UI\n     elements and interactions",
    "",
    "🏗️  Base Test Pattern",
    "     BaseTest.java provides shared\n     Appium driver setup / teardown",
    "",
    "⏳  Explicit Waits",
    "     WebDriverWait (20s) ensures\n     stable, flake-resistant tests",
    "",
    "🔗  Fluent Interface",
    "     login() method chains actions\n     for readable test code",
]
add_bullet_box(slide4, patterns, 0.65, 2.35, 5.5, 4.5, font_size=12)

# Right column — project structure
add_rect(slide4, 6.7, 1.65, 6.3, 5.5, DARK_CARD)
add_rect(slide4, 6.7, 1.65, 6.3, 0.06, ORANGE)
add_text(slide4, "Project Structure", 6.85, 1.75, 6.0, 0.5, 15, bold=True, color=ORANGE)
structure = [
    "📁 src/test/java/com/telvi/",
    "    ├── base/BaseTest.java",
    "    ├── pages/LoginPage.java",
    "    └── tests/LoginTest.java",
    "",
    "📄 launch_app.py          (Python)",
    "📄 wdio_login_test.js     (JS/WDIO)",
    "📄 pom.xml                (Maven)",
    "📄 testng.xml             (Suite)",
    "📄 requirements.txt       (Python deps)",
    "📄 .mcp.json              (MCP config)",
    "📄 run-tests.bat          (runner script)",
]
add_bullet_box(slide4, structure, 6.85, 2.35, 6.0, 4.5, font_size=12)


# ─────────────────────────────────────────────────────────────────────────────
# SLIDE 5 — KEY HIGHLIGHTS & NEXT STEPS
# ─────────────────────────────────────────────────────────────────────────────
slide5 = prs.slides.add_slide(BLANK_LAYOUT)
set_bg(slide5, DARK_BG)
add_rect(slide5, 0, 0, 13.33, 0.08, ACCENT)
add_rect(slide5, 0, 0.08, 0.12, 7.42, ACCENT)
add_rect(slide5, 0, 7.42, 13.33, 0.08, ACCENT)

add_text(slide5, "05 / 05", 0.3, 0.15, 3, 0.4, 10, color=ACCENT)
add_text(slide5, "Key Highlights & Next Steps", 0.5, 0.55, 12, 0.9, 32, bold=True, color=WHITE)
add_rect(slide5, 0.5, 1.45, 6.0, 0.05, ACCENT)

# Highlights
add_rect(slide5, 0.5, 1.65, 5.9, 5.5, DARK_CARD)
add_rect(slide5, 0.5, 1.65, 5.9, 0.06, ACCENT)
add_text(slide5, "✨  What Was Achieved", 0.65, 1.75, 5.6, 0.5, 15, bold=True, color=ACCENT)
highlights = [
    "✅  Multi-language test coverage",
    "     Java, Python & JavaScript all automate\n     the same login flow independently",
    "",
    "✅  Runs on real Android device",
    "     Tested on Samsung (R9PT2034QTP)\n     via USB / ADB over Appium",
    "",
    "✅  AI-assisted automation",
    "     MCP servers let Claude Code\n     directly drive Appium sessions",
    "",
    "✅  Professional test architecture",
    "     POM pattern, base class, explicit\n     waits — production-ready structure",
]
add_bullet_box(slide5, highlights, 0.65, 2.35, 5.6, 4.5, font_size=12)

# Next Steps
add_rect(slide5, 6.9, 1.65, 6.0, 5.5, DARK_CARD)
add_rect(slide5, 6.9, 1.65, 6.0, 0.06, ORANGE)
add_text(slide5, "🚀  Next Steps", 7.05, 1.75, 5.7, 0.5, 15, bold=True, color=ORANGE)
next_steps = [
    "🔲  Extend to more flows",
    "     Content browsing, search,\n     subscription & playback tests",
    "",
    "🔲  CI / CD integration",
    "     GitHub Actions pipeline to run\n     tests on every PR automatically",
    "",
    "🔲  Cross-platform (iOS)",
    "     Add XCUITest driver support\n     for iPhone test parity",
    "",
    "🔲  Reporting",
    "     Allure / Extent Reports for\n     visual HTML test dashboards",
]
add_bullet_box(slide5, next_steps, 7.05, 2.35, 5.7, 4.5, font_size=12)


# ─────────────────────────────────────────────────────────────────────────────
# SAVE
# ─────────────────────────────────────────────────────────────────────────────
output = r"c:\Users\AlekyaDhandu\Documents\MobileAutomation\TV2Z_Mobile_Automation.pptx"
prs.save(output)
print(f"Saved: {output}")
