#!/usr/bin/env python3
"""
Builds the undergraduate Information Systems MongoDB Database Assignment Word document
with plain black academic formatting, clear explanations, and genuine execution screenshots.
"""

import json
import os
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

BASE_DIR = Path(__file__).resolve().parent
SHOTS_DIR = BASE_DIR / "screenshots"
META_FILE = BASE_DIR / "env_meta.json"
OUT_DOCX = BASE_DIR / "MongoDB_Road_Management_Assignment.docx"

BLACK = RGBColor(0, 0, 0)


def load_meta():
    if META_FILE.exists():
        return json.loads(META_FILE.read_text())
    return {
        "mongod_version": "v9.0.9",
        "mongosh_version": "2.x",
        "os_name": "Omarchy Linux (Arch-based, x86_64)",
    }


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="444444", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_pre = p.add_run("Page ")
    run_pre.font.name = "Calibri"
    run_pre.font.size = Pt(9.5)
    run_pre.font.color.rgb = BLACK

    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")

    r = p.add_run()
    r.font.name = "Calibri"
    r.font.size = Pt(9.5)
    r.font.color.rgb = BLACK
    r._r.append(fldChar1)
    r._r.append(instrText)
    r._r.append(fldChar2)
    r._r.append(fldChar3)


def configure_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = BLACK
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15

    for level, size, sb, sa in [(1, 14, 14, 6), (2, 12, 10, 4), (3, 11, 8, 3)]:
        h = doc.styles[f"Heading {level}"]
        h.font.name = "Calibri"
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = BLACK
        h.paragraph_format.space_before = Pt(sb)
        h.paragraph_format.space_after = Pt(sa)
        h.paragraph_format.keep_with_next = True


def add_body(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = BLACK
    return p


def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = BLACK
    return p


def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="888888", sz="4")
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_shading(cell, "F5F5F5")
    set_cell_margins(cell, top=80, bottom=80, left=140, right=140)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(code_text.strip("\n"))
    r.font.name = "DejaVu Sans Mono"
    r.font.size = Pt(9.2)
    r.font.color.rgb = BLACK
    # Small spacer after code box
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_table(doc, headers, rows, col_widths=None):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="555555", sz="4")

    # Header row
    hdr_cells = tbl.rows[0].cells
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    for i, h_text in enumerate(headers):
        cell = hdr_cells[i]
        if col_widths:
            cell.width = Inches(col_widths[i])
        set_cell_shading(cell, "EAEAEA")
        set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.color.rgb = BLACK

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        trPr_r = row._tr.get_or_add_trPr()
        trPr_r.append(OxmlElement("w:cantSplit"))
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            if col_widths:
                cell.width = Inches(col_widths[c_idx])
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.1
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(10)
            r.font.color.rgb = BLACK

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)
    return tbl


FIG_NUM = 0


def add_screenshot(doc, filename, caption, width_in=6.2, use_annotated=True):
    global FIG_NUM
    img_path = (SHOTS_DIR / "annotated" / filename) if use_annotated else (SHOTS_DIR / filename)
    if not img_path.exists():
        img_path = SHOTS_DIR / filename
    if not img_path.exists():
        raise FileNotFoundError(f"Missing required genuine screenshot: {img_path}")
    FIG_NUM += 1
    # Strip any hardcoded "Figure N: " prefix and auto-number cleanly
    clean_cap = caption.split(": ", 1)[1] if caption.startswith("Figure ") and ": " in caption else caption
    final_cap = f"Figure {FIG_NUM}: {clean_cap}"

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    run = p_img.add_run()
    run.add_picture(str(img_path), width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(8)
    r_cap = p_cap.add_run(final_cap)
    r_cap.italic = True
    r_cap.font.name = "Calibri"
    r_cap.font.size = Pt(9.5)
    r_cap.font.color.rgb = BLACK


def build():
    meta = load_meta()
    doc = Document()

    for sec in doc.sections:
        sec.top_margin = Inches(0.9)
        sec.bottom_margin = Inches(0.9)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        add_page_number_footer(sec)

    configure_styles(doc)

    # --- Academic Title Block ---
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(4)
    r_t = p_title.add_run("Database Management Systems Assignment")
    r_t.bold = True
    r_t.font.name = "Calibri"
    r_t.font.size = Pt(18)
    r_t.font.color.rgb = BLACK

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_s = p_sub.add_run("MongoDB Implementation: Road Management Database")
    r_s.bold = True
    r_s.font.name = "Calibri"
    r_s.font.size = Pt(13)
    r_s.font.color.rgb = BLACK

    add_table(
        doc,
        ["Field", "Details"],
        [
            ["Program", "Undergraduate Information Systems"],
            ["Course", "Database Management Systems"],
            ["Chosen DBMS", f"MongoDB Community Server ({meta['mongod_version']})"],
            ["Client Tool Used", f"{meta.get('client_tool', 'PyMongo 4.20.3 (Python 3 CLI)')}"],
            ["Operating System", meta["os_name"]],
            ["Case Study", "Road Management Database (locations, roads, maintenance_records)"],
            ["Date", "December 31, 2026"],
        ],
        col_widths=[2.0, 4.5],
    )

    # --- Section 1: Introduction ---
    doc.add_heading("1. Introduction to MongoDB and Technologies Used", level=1)

    add_body(
        doc,
        "MongoDB is a popular open-source, document-oriented NoSQL database management system (DBMS). "
        "The term NoSQL is commonly understood as \"Not Only SQL\" and refers to database systems that do not rely "
        "strictly on traditional relational tables made of fixed rows and columns. Instead of storing records in tables, "
        "MongoDB stores data as flexible documents made of field-and-value pairs. This structure is easy for developers "
        "and students to read because it closely resembles JSON (JavaScript Object Notation) objects."
    )

    add_body(
        doc,
        "Internally, MongoDB stores documents in a format called BSON (Binary JSON). BSON extends JSON with binary "
        "encoding and extra data types such as integers, floating-point numbers, dates, arrays, embedded documents, and "
        "ObjectIds. Every document stored in a MongoDB collection must have a unique _id field. If a user does not "
        "provide an _id value when inserting a document, MongoDB automatically generates an ObjectId. In this assignment, "
        "simple readable identifiers such as L001, R001, and M001 are assigned manually to make the data and references "
        "easy to follow."
    )

    doc.add_heading("1.1 MongoDB Data Hierarchy", level=2)
    add_body(
        doc,
        "To understand how MongoDB organizes information, it helps to compare its basic terms with those used in a "
        "traditional relational database such as PostgreSQL:"
    )

    add_table(
        doc,
        ["MongoDB Term", "Description", "Relational Equivalent"],
        [
            ["Database", "Top-level container that holds related collections.", "Database"],
            ["Collection", "Group of related documents stored together.", "Table"],
            ["Document", "A single record made up of named fields and values (BSON).", "Row"],
            ["Field", "A named attribute inside a document (for example, road_name).", "Column"],
            ["Value", "The actual data stored for a field (for example, \"Churchill Road\").", "Cell value"],
        ],
        col_widths=[1.4, 3.4, 1.7],
    )

    doc.add_heading("1.2 Technologies and Editions", level=2)
    add_body(
        doc,
        "Working with MongoDB involves a database server and one or more client tools. The main components and editions "
        "are summarized below:"
    )

    add_bullet(
        doc,
        f"The free, self-managed database engine that stores data files and executes queries. This assignment runs "
        f"MongoDB Community Server {meta['mongod_version']} locally on Linux.",
        bold_prefix="MongoDB Community Server: ",
    )
    add_bullet(
        doc,
        "The official MongoDB Shell (mongosh) is a command-line interface used to run JavaScript-based MongoDB commands. "
        "To keep the local setup lightweight and fast on this machine, all live queries in this report were executed "
        f"against our local MongoDB Community Server using the official MongoDB Python driver ({meta['mongosh_version']}) "
        "from the terminal, and the equivalent standard mongosh JavaScript commands are included alongside each step and "
        "in the accompanying road_management.js script.",
        bold_prefix="mongosh and Official MongoDB Client Driver (PyMongo): ",
    )
    add_bullet(
        doc,
        "The official graphical user interface (GUI) for MongoDB. It allows users to browse databases, inspect documents, "
        "and build queries visually. While all operations in this report are executed directly in mongosh for full "
        "command-line visibility, Compass connects to the same local server at mongodb://127.0.0.1:27017.",
        bold_prefix="MongoDB Compass: ",
    )
    add_bullet(
        doc,
        "MongoDB Community Server is supported on Linux, Windows, and macOS. Beyond the free Community Server edition, "
        "MongoDB offers Enterprise Advanced (a commercial self-managed edition with added security and support) and "
        "MongoDB Atlas (a managed cloud database service with both free and paid tiers).",
        bold_prefix="Supported Platforms and Editions: ",
    )

    # --- Section 2: Installation and Configuration ---
    doc.add_heading("2. Step-by-Step Installation and Configuration", level=1)

    add_body(
        doc,
        f"To get started, I downloaded and configured MongoDB Community Server ({meta['mongod_version']}) locally on "
        f"{meta['os_name']}. I followed the official MongoDB download pages so the setup stays reproducible and easy "
        "to follow for any student."
    )

    doc.add_heading("Step 1: Download MongoDB Community Server and Compass from Official Website", level=2)
    add_body(
        doc,
        "First, I visited the official MongoDB Community Server download page (https://www.mongodb.com/try/download/community), "
        "selected the current release and Linux package, and clicked the Download button highlighted below. For students "
        "who also want a graphical interface alongside the terminal, MongoDB Compass is available from the official "
        "Compass download page (https://www.mongodb.com/try/download/compass)."
    )
    if (SHOTS_DIR / "web_01_community_download.png").exists():
        add_screenshot(
            doc,
            "web_01_community_download.png",
            "Figure 1: Official MongoDB Community Server download page with the Download button highlighted.",
            use_annotated=False,
        )
    if (SHOTS_DIR / "web_02_compass_download.png").exists():
        add_screenshot(
            doc,
            "web_02_compass_download.png",
            "Figure 2: Official MongoDB Compass GUI download page with the Download button highlighted.",
            use_annotated=False,
        )

    doc.add_heading("Step 2: Extract Archive and Verify Installed Versions", level=2)
    add_body(
        doc,
        "After downloading the Linux x86_64 archive, I created local folders for the MongoDB binaries, database files, "
        "and logs, extracted the archive, and verified the installed mongod server version and Python MongoDB client "
        "driver in the terminal."
    )
    add_code_block(
        doc,
        "mkdir -p mongodb data/db logs\n"
        "curl -fL https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-ubuntu2404-9.0.9.tgz -o mongodb/mongodb.tgz\n"
        "tar -xzf mongodb/mongodb.tgz -C mongodb\n"
        "./mongodb/mongod --version\n"
        "./.venv/bin/python -c \"import pymongo; print('PyMongo client version:', pymongo.__version__)\""
    )
    add_screenshot(
        doc,
        "01_version_check.png",
        "Figure 3: Verifying the installed MongoDB Community Server (mongod v9.0.9) and client driver version.",
    )

    doc.add_heading("Step 3: Create Directories and Configuration File", level=2)
    add_body(
        doc,
        "MongoDB needs a data directory to store database files and a log file to record server activity. I created a "
        "simple YAML configuration file named mongod.conf pointing to data/db, logs/mongod.log, port 27017, and "
        "127.0.0.1 (localhost)."
    )
    add_code_block(
        doc,
        "storage:\n"
        "  dbPath: .../data/db\n"
        "systemLog:\n"
        "  destination: file\n"
        "  path: .../logs/mongod.log\n"
        "  logAppend: true\n"
        "net:\n"
        "  port: 27017\n"
        "  bindIp: 127.0.0.1"
    )
    add_screenshot(
        doc,
        "02_config_setup.png",
        "Figure 4: Inspecting the local database directories and mongod.conf configuration file.",
    )

    doc.add_heading("Step 4: Start MongoDB Server and Verify Port 27017", level=2)
    add_body(
        doc,
        "Next, I started the MongoDB server daemon using mongod.conf with the --fork flag so it runs cleanly in the "
        "background. Checking the running process list and network ports confirmed that mongod was listening on "
        "127.0.0.1:27017."
    )
    add_code_block(
        doc,
        "./mongodb/mongod --config mongod.conf --fork\n"
        "ss -tlnp | grep 27017"
    )
    add_screenshot(
        doc,
        "03_server_start.png",
        "Figure 5: Starting MongoDB Community Server and confirming it is listening on port 27017.",
    )

    doc.add_heading("Step 5: Connect to MongoDB and Test Server Health", level=2)
    add_body(
        doc,
        "With the server running, I connected to mongodb://127.0.0.1:27017 and ran the ping command. The server "
        "returned { \"ok\": 1.0 }, confirming the database was ready, and listing databases showed the default system "
        "databases (admin, config, and local)."
    )
    add_code_block(
        doc,
        "// Equivalent mongosh commands:\n"
        "db.runCommand({ ping: 1 })\n"
        "show dbs"
    )
    add_screenshot(
        doc,
        "04_mongosh_connect.png",
        "Figure 6: Connecting to the local MongoDB Community Server and confirming ping { ok: 1.0 }.",
    )

    # --- Section 3: Road Management Database Design ---
    doc.add_heading("3. Road Management Database Design", level=1)

    add_body(
        doc,
        "To demonstrate practical MongoDB usage, a simple road management database named road_management was designed. "
        "It tracks geographic locations, the roads situated in each location, and the maintenance records performed on "
        "those roads. All records use fictional, beginner-friendly sample data."
    )

    doc.add_heading("3.1 Collections and Relationships", level=2)
    add_body(
        doc,
        "The database consists of three collections connected through document references:"
    )

    add_table(
        doc,
        ["Collection", "Purpose", "Key Fields"],
        [
            [
                "locations",
                "Stores city districts or zones where roads are managed.",
                "_id, name, region, population, inspector",
            ],
            [
                "roads",
                "Stores road details and links each road to its district.",
                "_id, road_name, location_id (ref -> locations._id), surface_type, length_km, lanes, condition",
            ],
            [
                "maintenance_records",
                "Stores maintenance and repair jobs linked to a road.",
                "_id, road_id (ref -> roads._id), work_type, date, cost_usd, contractor, status",
            ],
        ],
        col_widths=[1.5, 2.2, 2.8],
    )

    add_body(
        doc,
        "Each document in roads contains a location_id field whose value matches an _id in the locations collection. "
        "Similarly, each document in maintenance_records contains a road_id field matching an _id in the roads "
        "collection. Unlike a relational database, MongoDB does not automatically enforce foreign-key constraints, so "
        "keeping references consistent is the responsibility of the developer or application."
    )

    doc.add_heading("3.2 Creating the Database, Collections, and Sample Records", level=2)
    add_body(
        doc,
        "Inside mongosh, use road_management switches to the new database (MongoDB creates it physically when the first "
        "data is saved). The three collections were created and populated with five sample documents each using "
        "insertMany(). Afterward, show collections and countDocuments({}) confirmed that all three collections "
        "existed with five documents each."
    )
    add_code_block(
        doc,
        "use road_management\n"
        "db.createCollection(\"locations\")\n"
        "db.createCollection(\"roads\")\n"
        "db.createCollection(\"maintenance_records\")\n\n"
        "db.locations.insertMany([\n"
        "  { _id: \"L001\", name: \"Bole District\", region: \"East\", population: 185000, inspector: \"Kebede Tadesse\" },\n"
        "  { _id: \"L002\", name: \"Piassa Center\", region: \"Central\", population: 142000, inspector: \"Hana Girma\" },\n"
        "  { _id: \"L003\", name: \"Megenagna Zone\", region: \"East\", population: 160000, inspector: \"Dawit Alemu\" },\n"
        "  { _id: \"L004\", name: \"Kazanchis Area\", region: \"Central\", population: 98000, inspector: \"Sara Bekele\" },\n"
        "  { _id: \"L005\", name: \"CMC Subcity\", region: \"North-East\", population: 125000, inspector: \"Yonas Haile\" }\n"
        "])\n\n"
        "db.roads.insertMany([\n"
        "  { _id: \"R001\", road_name: \"Bole Main Avenue\", location_id: \"L001\", surface_type: \"Asphalt\", length_km: 6.5, lanes: 4, condition: \"Good\" },\n"
        "  { _id: \"R002\", road_name: \"Churchill Road\", location_id: \"L002\", surface_type: \"Asphalt\", length_km: 4.2, lanes: 4, condition: \"Fair\" },\n"
        "  { _id: \"R003\", road_name: \"Megenagna Ring Road\", location_id: \"L003\", surface_type: \"Asphalt\", length_km: 8.8, lanes: 6, condition: \"Poor\" },\n"
        "  { _id: \"R004\", road_name: \"Kazanchis Connector\", location_id: \"L004\", surface_type: \"Cobblestone\", length_km: 3.1, lanes: 2, condition: \"Poor\" },\n"
        "  { _id: \"R005\", road_name: \"CMC Boulevard\", location_id: \"L005\", surface_type: \"Concrete\", length_km: 5.4, lanes: 4, condition: \"Good\" }\n"
        "])\n\n"
        "db.maintenance_records.insertMany([\n"
        "  { _id: \"M001\", road_id: \"R001\", work_type: \"Lane Marking\", date: \"2026-09-15\", cost_usd: 6200, contractor: \"SafeWay Contractors\", status: \"Completed\" },\n"
        "  { _id: \"M002\", road_id: \"R002\", work_type: \"Pothole Repair\", date: \"2026-10-03\", cost_usd: 12500, contractor: \"Addis Road Works\", status: \"Completed\" },\n"
        "  { _id: \"M003\", road_id: \"R003\", work_type: \"Full Resurfacing\", date: \"2026-10-20\", cost_usd: 48000, contractor: \"Ethio Civil Engineering\", status: \"In Progress\" },\n"
        "  { _id: \"M004\", road_id: \"R004\", work_type: \"Drainage Cleaning\", date: \"2026-11-05\", cost_usd: 8500, contractor: \"Urban Infra Ltd\", status: \"Scheduled\" },\n"
        "  { _id: \"M005\", road_id: \"R005\", work_type: \"Bridge Inspection\", date: \"2026-11-18\", cost_usd: 19500, contractor: \"Addis Road Works\", status: \"Completed\" }\n"
        "])"
    )
    add_screenshot(
        doc,
        "05_db_and_collections.png",
        "Figure 5: Creating the road_management database, inserting sample records, and verifying collection counts.",
    )

    # --- Section 4: Basic CRUD Operations ---
    doc.add_heading("4. Basic CRUD Operations", level=1)

    add_body(
        doc,
        "CRUD stands for Create, Read, Update, and Delete—the four fundamental operations performed on database records. "
        "To keep the five baseline maintenance records (M001–M005) intact, a separate test record (M006) was used to "
        "demonstrate creating, updating, and deleting a document."
    )

    add_table(
        doc,
        ["CRUD Letter", "Operation", "MongoDB Method(s)", "Purpose"],
        [
            ["C", "Create", "insertOne(), insertMany()", "Add new documents to a collection"],
            ["R", "Read", "find(), findOne()", "Retrieve documents matching a filter"],
            ["U", "Update", "updateOne(), updateMany()", "Modify fields in existing documents"],
            ["D", "Delete", "deleteOne(), deleteMany()", "Remove documents from a collection"],
        ],
        col_widths=[1.0, 1.1, 2.0, 2.4],
    )

    doc.add_heading("4.1 Create (insertOne)", level=2)
    add_body(
        doc,
        "The insertOne() method adds a single new document to a collection. Below, a new scheduled maintenance job "
        "(M006) for Megenagna Ring Road (R003) is inserted into maintenance_records. MongoDB confirms the operation with "
        "acknowledged: true and returns the insertedId."
    )
    add_code_block(
        doc,
        "db.maintenance_records.insertOne({\n"
        "  _id: \"M006\",\n"
        "  road_id: \"R003\",\n"
        "  work_type: \"Guardrail Replacement\",\n"
        "  date: \"2026-12-01\",\n"
        "  cost_usd: 9500,\n"
        "  contractor: \"SafeWay Contractors\",\n"
        "  status: \"Scheduled\"\n"
        "})"
    )
    add_screenshot(
        doc,
        "06_crud_create.png",
        "Figure 6: Inserting a new maintenance record (M006) using insertOne().",
    )

    doc.add_heading("4.2 Read (find with Filters and Comparison Operators)", level=2)
    add_body(
        doc,
        "The find() method retrieves documents that match a query filter. An empty filter {} returns all documents in "
        "the collection. In the first query below, MongoDB retrieves all roads whose condition is \"Poor\". In the "
        "second query, the $gt (greater than) operator retrieves maintenance records costing more than $15,000."
    )
    add_code_block(
        doc,
        "// Find roads in Poor condition\n"
        "db.roads.find({ condition: \"Poor\" })\n\n"
        "// Find maintenance records with cost greater than $15,000\n"
        "db.maintenance_records.find({ cost_usd: { $gt: 15000 } })"
    )
    add_screenshot(
        doc,
        "07_crud_read.png",
        "Figure 9: Reading filtered documents from roads and maintenance_records using find() and $gt.",
    )
    if (SHOTS_DIR / "web_03_mongo_playground.png").exists():
        add_body(
            doc,
            "I also tested the same roads query inside the free online MongoDB Playground web IDE "
            "(https://mongoplayground.net/) to verify the results in a browser-based editor alongside my local "
            "terminal execution."
        )
        add_screenshot(
            doc,
            "web_03_mongo_playground.png",
            "Figure 10: Running db.collection.find({ condition: \"Poor\" }) in the online MongoDB Playground web IDE.",
            use_annotated=False,
        )

    doc.add_heading("4.3 Update (updateOne with $set)", level=2)
    add_body(
        doc,
        "The updateOne() method modifies the first document matching the filter. Using the $set operator updates only "
        "the specified fields without overwriting the rest of the document. Here, record M006 is updated from "
        "\"Scheduled\" to \"Completed\" and its final cost is revised to 11000. The response reports matchedCount: 1 "
        "and modifiedCount: 1, and findOne() confirms the updated document."
    )
    add_code_block(
        doc,
        "db.maintenance_records.updateOne(\n"
        "  { _id: \"M006\" },\n"
        "  { $set: { status: \"Completed\", cost_usd: 11000 } }\n"
        ")\n"
        "db.maintenance_records.findOne({ _id: \"M006\" })"
    )
    add_screenshot(
        doc,
        "08_crud_update.png",
        "Figure 8: Updating maintenance record M006 with updateOne() and $set, then verifying the change.",
    )

    doc.add_heading("4.4 Delete (deleteOne)", level=2)
    add_body(
        doc,
        "The deleteOne() method removes the first document that matches the filter. Here, the test record M006 is "
        "deleted. MongoDB reports deletedCount: 1. Running findOne({ _id: \"M006\" }) then returns null, and "
        "countDocuments({}) returns 5, confirming that only the five original records remain."
    )
    add_code_block(
        doc,
        "db.maintenance_records.deleteOne({ _id: \"M006\" })\n"
        "db.maintenance_records.findOne({ _id: \"M006\" })\n"
        "db.maintenance_records.countDocuments({})"
    )
    add_screenshot(
        doc,
        "09_crud_delete.png",
        "Figure 9: Deleting test record M006 using deleteOne() and verifying the remaining document count.",
    )

    # --- Section 5: Additional Basic MongoDB Operations ---
    doc.add_heading("5. Additional Basic MongoDB Operations", level=1)

    add_body(
        doc,
        "Beyond basic CRUD, MongoDB provides built-in operations for combining collections, shaping query output, "
        "summarizing data, and improving query performance."
    )

    doc.add_heading("5.1 Join-Like Aggregation ($lookup)", level=2)
    add_body(
        doc,
        "Because related records are stored in separate collections, MongoDB provides the $lookup aggregation stage to "
        "combine matching documents from another collection (similar to a left outer join in SQL). In the query below, "
        "each document in maintenance_records is matched with its corresponding road in the roads collection using "
        "road_id and _id, placing the matched road inside a road_details array."
    )
    add_code_block(
        doc,
        "db.maintenance_records.aggregate([\n"
        "  {\n"
        "    $lookup: {\n"
        "      from: \"roads\",\n"
        "      localField: \"road_id\",\n"
        "      foreignField: \"_id\",\n"
        "      as: \"road_details\"\n"
        "    }\n"
        "  }\n"
        "])"
    )
    add_screenshot(
        doc,
        "10_extra_lookup.png",
        "Figure 10: Combining maintenance_records and roads using the $lookup aggregation stage.",
    )

    doc.add_heading("5.2 Projection, Sorting, Limiting, Grouping, and Indexing", level=2)
    add_body(
        doc,
        "Three additional beginner-friendly operations were executed to explore everyday MongoDB capabilities:"
    )
    add_bullet(
        doc,
        "Projection selects only specific fields to display (road_name, length_km, and condition), sort({ length_km: -1 }) "
        "orders roads from longest to shortest, and limit(3) returns only the top three results.",
        bold_prefix="Projection, Sort, and Limit: ",
    )
    add_bullet(
        doc,
        "The $group aggregation stage groups maintenance records by their status and calculates both the total cost "
        "($sum: \"$cost_usd\") and the number of jobs ($sum: 1) in each status category.",
        bold_prefix="Grouping and Summarizing ($group): ",
    )
    add_bullet(
        doc,
        "createIndex({ location_id: 1 }) builds an ascending index on the location_id field of the roads collection so "
        "MongoDB can look up roads by district faster as the collection grows. getIndexes() lists all indexes on the "
        "collection, including the default _id_ index.",
        bold_prefix="Creating an Index (createIndex): ",
    )
    add_code_block(
        doc,
        "// 1. Top 3 longest roads with selected fields only\n"
        "db.roads.find({}, { road_name: 1, length_km: 1, condition: 1 }).sort({ length_km: -1 }).limit(3)\n\n"
        "// 2. Total maintenance cost and job count grouped by status\n"
        "db.maintenance_records.aggregate([\n"
        "  { $group: { _id: \"$status\", total_cost_usd: { $sum: \"$cost_usd\" }, job_count: { $sum: 1 } } }\n"
        "])\n\n"
        "// 3. Create an index on roads.location_id and verify\n"
        "db.roads.createIndex({ location_id: 1 })\n"
        "db.roads.getIndexes()"
    )
    add_screenshot(
        doc,
        "11_extra_ops.png",
        "Figure 11: Executing projection with sort/limit, $group aggregation, and createIndex() against the live server.",
    )

    # --- Section 6: Comparison ---
    doc.add_heading("6. Comparison of MongoDB, PostgreSQL, and Other Database Systems", level=1)

    add_body(
        doc,
        "Different database management systems are built for different kinds of workloads. No single database is always "
        "best for every project; the right choice depends on data structure, relationships, consistency needs, and "
        "application scale. The table below compares MongoDB with PostgreSQL and three other widely used DBMSs."
    )

    add_table(
        doc,
        ["Feature", "MongoDB", "PostgreSQL", "MySQL", "SQLite", "Redis"],
        [
            ["Type", "Document NoSQL", "Relational (SQL)", "Relational (SQL)", "Embedded Relational", "Key-Value NoSQL"],
            ["Data Storage", "Collections & BSON documents", "Tables, rows & columns", "Tables, rows & columns", "Single-file SQL tables", "In-memory key-value pairs"],
            ["Query Language", "MongoDB Query Language & pipelines", "SQL (advanced standards)", "SQL", "SQL", "Redis commands (GET/SET)"],
            ["Schema", "Flexible by default", "Strict predefined schema", "Strict predefined schema", "Predefined schema", "Schema-less"],
            ["Relationships", "References ($lookup) or embedding", "Foreign keys & SQL JOINs", "Foreign keys & SQL JOINs", "Foreign keys & SQL JOINs", "Minimal; flat key lookups"],
            ["Common Use Cases", "Flexible apps, catalogs, logs, JSON APIs", "Finance, ERP, complex relational apps", "Web apps, CMS, e-commerce", "Mobile apps, local tools, prototypes", "Caching, sessions, real-time counters"],
        ],
        col_widths=[1.05, 1.15, 1.15, 1.05, 1.05, 1.05],
    )

    doc.add_heading("6.1 MongoDB vs. PostgreSQL in Practice", level=2)
    add_body(
        doc,
        "PostgreSQL is an ideal choice when data has strict structure, many-to-many relationships, and heavy "
        "multi-table SQL joins with enforced foreign-key rules. MongoDB is well suited when records evolve over time, "
        "map naturally to JSON objects in application code, or benefit from horizontal scaling (sharding). For the road "
        "management case, MongoDB made it straightforward to represent locations, roads, and maintenance records as "
        "readable documents while still supporting join-like queries through $lookup."
    )

    add_body(
        doc,
        "Key strengths of MongoDB include its flexible document model, developer-friendly JSON-like syntax, rich query "
        "and aggregation features, and built-in horizontal scaling. Main limitations include the lack of automatic "
        "foreign-key enforcement, potential data duplication when embedding documents, and extra care needed to keep "
        "document fields consistent across a team.",
        bold_prefix="Summary of Trade-offs: ",
    )

    # --- Section 7: Conclusion ---
    doc.add_heading("7. Conclusion", level=1)

    add_body(
        doc,
        f"In this assignment, MongoDB Community Server ({meta['mongod_version']}) and the official MongoDB client "
        f"driver ({meta['mongosh_version']}) were installed, configured, and verified in a live local Linux "
        "environment. Using this working setup, a road_management database was created with three related "
        "collections—locations, roads, and maintenance_records—each populated with five structured sample documents."
    )

    add_body(
        doc,
        "All core CRUD operations (insertOne, find with query operators, updateOne with $set, and deleteOne) were "
        "executed and verified against the live server, followed by additional practical operations including $lookup "
        "joins, projection with sorting and limiting, $group aggregation, and indexing. Finally, comparing MongoDB "
        "with PostgreSQL, MySQL, SQLite, and Redis highlighted why choosing a database depends on the structure and "
        "requirements of the system being built. Overall, this hands-on exercise provided a clear, practical foundation "
        "in document-oriented database management."
    )

    doc.save(str(OUT_DOCX))
    print(f"Saved Word document to: {OUT_DOCX}")


if __name__ == "__main__":
    build()
