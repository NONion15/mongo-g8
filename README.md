# Group 5 — MongoDB (NoSQL) Database Assignment

Undergraduate Information Systems project demonstrating **MongoDB Community Server** installation, configuration, document-oriented database design, CRUD operations, `$lookup` join-like aggregations, and comparison with PostgreSQL.

## Repository Contents

| File / Folder | Description |
| --- | --- |
| `MongoDB_Ride_Hailing_Slides.html` | Interactive 14-slide HTML presentation (installation walkthrough, `ride_hailing` design, CRUD, `$lookup`, rehearsal checklist, and DBMS comparison). |
| `ride_hailing.js` | Complete MongoDB script for the `ride_hailing` database (`drivers`, `passengers`, and `trips` collections). |
| `MongoDB_Road_Management_Assignment.docx` | Formatted Word assignment report with step-by-step installation, queries, and annotated screenshots. |
| `road_management.js` | MongoDB script for the `road_management` practice database (`locations`, `roads`, `maintenance_records`). |
| `mongod.conf` | Sample local MongoDB Community Server configuration file (`port: 27017`, `bindIp: 127.0.0.1`). |
| `screenshots/` | Genuine installation, website, and annotated execution screenshots referenced by the slides and report. |

## Quick Start

### 1. View the Presentation Slides
Open `MongoDB_Ride_Hailing_Slides.html` in any web browser.
- Use **Left / Right arrow keys** or **Space** to navigate slides.
- Press **Ctrl + P** to print or export the deck to PDF.

### 2. Run the `ride_hailing` Script in `mongosh`
Make sure MongoDB Community Server is running locally on `127.0.0.1:27017`, then run:

```bash
mongosh < ride_hailing.js
```

Or run the commands step by step inside `mongosh`:
1. `use ride_hailing`
2. Create `drivers`, `passengers`, and `trips` collections and insert 5 sample documents each.
3. Demonstrate **Create** (`insertOne` `T006`), **Read** (`find()`, `status: "Available"`, `fare: { $gt: 200 }`), **Join** (`$lookup` with `drivers` and `passengers`), **Update** (`updateOne`, `updateMany`), and **Delete** (`deleteOne`, `deleteMany`).
4. Verify deletion and final document counts with `countDocuments({})`.

## Database Overview (`ride_hailing`)

- **`drivers`** (`D001`–`D005`): `_id`, `name`, `phone`, `vehicle`, `status`
- **`passengers`** (`P001`–`P005`): `_id`, `name`, `phone`
- **`trips`** (`T001`–`T005`, plus test doc `T006`): `_id`, `passenger_id`, `driver_id`, `pickup`, `destination`, `fare`, `status`

Each trip links to a passenger and a driver via `passenger_id` and `driver_id` references and can be combined using MongoDB's `$lookup` aggregation stage.

## Contributors

1. [@nedraseid-dev](https://github.com/nedraseid-dev)
2. [@neon-ui-cmyk](https://github.com/neon-ui-cmyk)
3. [@Tom-sudo770](https://github.com/Tom-sudo770)
4. Nuseyba
