#!/usr/bin/env python3
"""
Executes genuine live MongoDB operations against local MongoDB Community Server
(mongodb://127.0.0.1:27017) stage by stage for clear terminal demonstration.
"""
import json
import sys
from pymongo import MongoClient

URI = "mongodb://127.0.0.1:27017"
client = MongoClient(URI, serverSelectionTimeoutMS=5000)
db = client["road_management"]


def show(obj):
    print(json.dumps(obj, indent=2, default=str))


stage = sys.argv[1]

if stage == "connect":
    print(">>> Connecting to MongoDB Community Server at mongodb://127.0.0.1:27017")
    info = client.server_info()
    print(f"Connected! MongoDB Server version: {info['version']}")
    print("\n>>> db.command('ping')")
    show(client.admin.command("ping"))
    print("\n>>> client.list_database_names()")
    show(client.list_database_names())

elif stage == "setup_db":
    print(">>> Switching to database: road_management")
    db.locations.drop()
    db.roads.drop()
    db.maintenance_records.drop()

    db.create_collection("locations")
    db.create_collection("roads")
    db.create_collection("maintenance_records")

    r1 = db.locations.insert_many([
        {"_id": "L001", "name": "Bole District", "region": "East", "population": 185000, "inspector": "Kebede Tadesse"},
        {"_id": "L002", "name": "Piassa Center", "region": "Central", "population": 142000, "inspector": "Hana Girma"},
        {"_id": "L003", "name": "Megenagna Zone", "region": "East", "population": 160000, "inspector": "Dawit Alemu"},
        {"_id": "L004", "name": "Kazanchis Area", "region": "Central", "population": 98000, "inspector": "Sara Bekele"},
        {"_id": "L005", "name": "CMC Subcity", "region": "North-East", "population": 125000, "inspector": "Yonas Haile"},
    ])
    r2 = db.roads.insert_many([
        {"_id": "R001", "road_name": "Bole Main Avenue", "location_id": "L001", "surface_type": "Asphalt", "length_km": 6.5, "lanes": 4, "condition": "Good"},
        {"_id": "R002", "road_name": "Churchill Road", "location_id": "L002", "surface_type": "Asphalt", "length_km": 4.2, "lanes": 4, "condition": "Fair"},
        {"_id": "R003", "road_name": "Megenagna Ring Road", "location_id": "L003", "surface_type": "Asphalt", "length_km": 8.8, "lanes": 6, "condition": "Poor"},
        {"_id": "R004", "road_name": "Kazanchis Connector", "location_id": "L004", "surface_type": "Cobblestone", "length_km": 3.1, "lanes": 2, "condition": "Poor"},
        {"_id": "R005", "road_name": "CMC Boulevard", "location_id": "L005", "surface_type": "Concrete", "length_km": 5.4, "lanes": 4, "condition": "Good"},
    ])
    r3 = db.maintenance_records.insert_many([
        {"_id": "M001", "road_id": "R001", "work_type": "Lane Marking", "date": "2026-09-15", "cost_usd": 6200, "contractor": "SafeWay Contractors", "status": "Completed"},
        {"_id": "M002", "road_id": "R002", "work_type": "Pothole Repair", "date": "2026-10-03", "cost_usd": 12500, "contractor": "Addis Road Works", "status": "Completed"},
        {"_id": "M003", "road_id": "R003", "work_type": "Full Resurfacing", "date": "2026-10-20", "cost_usd": 48000, "contractor": "Ethio Civil Engineering", "status": "In Progress"},
        {"_id": "M004", "road_id": "R004", "work_type": "Drainage Cleaning", "date": "2026-11-05", "cost_usd": 8500, "contractor": "Urban Infra Ltd", "status": "Scheduled"},
        {"_id": "M005", "road_id": "R005", "work_type": "Bridge Inspection", "date": "2026-11-18", "cost_usd": 19500, "contractor": "Addis Road Works", "status": "Completed"},
    ])
    print("Inserted locations:", r1.inserted_ids)
    print("Inserted roads:", r2.inserted_ids)
    print("Inserted maintenance_records:", r3.inserted_ids)
    print("\n>>> Collections in road_management:", db.list_collection_names())
    print("locations countDocuments({}):", db.locations.count_documents({}))
    print("roads countDocuments({}):", db.roads.count_documents({}))
    print("maintenance_records countDocuments({}):", db.maintenance_records.count_documents({}))

elif stage == "create":
    print(">>> CREATE: db.maintenance_records.insertOne({ _id: 'M006', ... })")
    res = db.maintenance_records.insert_one({
        "_id": "M006",
        "road_id": "R003",
        "work_type": "Guardrail Replacement",
        "date": "2026-12-01",
        "cost_usd": 9500,
        "contractor": "SafeWay Contractors",
        "status": "Scheduled",
    })
    show({"acknowledged": res.acknowledged, "insertedId": res.inserted_id})
    print("\n>>> Verify inserted document (findOne({ _id: 'M006' })):")
    show(db.maintenance_records.find_one({"_id": "M006"}))

elif stage == "read":
    print(">>> READ 1: db.roads.find({ condition: 'Poor' })")
    show(list(db.roads.find({"condition": "Poor"})))
    print("\n>>> READ 2: db.maintenance_records.find({ cost_usd: { $gt: 15000 } })")
    show(list(db.maintenance_records.find({"cost_usd": {"$gt": 15000}})))

elif stage == "update":
    print(">>> UPDATE: db.maintenance_records.updateOne({ _id: 'M006' }, { $set: { status: 'Completed', cost_usd: 11000 } })")
    res = db.maintenance_records.update_one(
        {"_id": "M006"},
        {"$set": {"status": "Completed", "cost_usd": 11000}},
    )
    show({
        "acknowledged": res.acknowledged,
        "matchedCount": res.matched_count,
        "modifiedCount": res.modified_count,
    })
    print("\n>>> Verify updated document (findOne({ _id: 'M006' })):")
    show(db.maintenance_records.find_one({"_id": "M006"}))

elif stage == "delete":
    print(">>> DELETE: db.maintenance_records.deleteOne({ _id: 'M006' })")
    res = db.maintenance_records.delete_one({"_id": "M006"})
    show({"acknowledged": res.acknowledged, "deletedCount": res.deleted_count})
    print("\n>>> Verify deletion (findOne({ _id: 'M006' })):")
    show(db.maintenance_records.find_one({"_id": "M006"}))
    print("\n>>> Remaining maintenance_records countDocuments({}):", db.maintenance_records.count_documents({}))

elif stage == "lookup":
    print(">>> $lookup: Join maintenance_records with roads (showing first 2 joined documents)")
    docs = list(db.maintenance_records.aggregate([
        {
            "$lookup": {
                "from": "roads",
                "localField": "road_id",
                "foreignField": "_id",
                "as": "road_details",
            }
        },
        {"$limit": 2},
    ]))
    show(docs)

elif stage == "extra_ops":
    print(">>> 1. Top 3 Longest Roads (Projection + Sort + Limit):")
    top3 = list(db.roads.find({}, {"road_name": 1, "length_km": 1, "condition": 1}).sort("length_km", -1).limit(3))
    show(top3)
    print("\n>>> 2. Total Maintenance Cost by Status ($group):")
    grouped = list(db.maintenance_records.aggregate([
        {"$group": {"_id": "$status", "total_cost_usd": {"$sum": "$cost_usd"}, "job_count": {"$sum": 1}}},
        {"$sort": {"_id": 1}},
    ]))
    show(grouped)
    print("\n>>> 3. Create Index on roads.location_id:")
    idx_name = db.roads.create_index([("location_id", 1)])
    print("Created index:", idx_name)
    show(list(db.roads.list_indexes()))
