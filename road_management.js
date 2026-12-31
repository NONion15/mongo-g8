// Road Management Database - MongoDB Assignment Script
// Database: road_management
// Collections: locations, roads, maintenance_records

use("road_management");

// Reset collections so the script can be re-run cleanly
db.locations.drop();
db.roads.drop();
db.maintenance_records.drop();

// 1. Create collections explicitly
db.createCollection("locations");
db.createCollection("roads");
db.createCollection("maintenance_records");

// 2. Insert 5 locations
db.locations.insertMany([
  { _id: "L001", name: "Bole District", region: "East", population: 185000, inspector: "Kebede Tadesse" },
  { _id: "L002", name: "Piassa Center", region: "Central", population: 142000, inspector: "Hana Girma" },
  { _id: "L003", name: "Megenagna Zone", region: "East", population: 160000, inspector: "Dawit Alemu" },
  { _id: "L004", name: "Kazanchis Area", region: "Central", population: 98000, inspector: "Sara Bekele" },
  { _id: "L005", name: "CMC Subcity", region: "North-East", population: 125000, inspector: "Yonas Haile" }
]);

// 3. Insert 5 roads (referencing locations._id via location_id)
db.roads.insertMany([
  { _id: "R001", road_name: "Bole Main Avenue", location_id: "L001", surface_type: "Asphalt", length_km: 6.5, lanes: 4, condition: "Good" },
  { _id: "R002", road_name: "Churchill Road", location_id: "L002", surface_type: "Asphalt", length_km: 4.2, lanes: 4, condition: "Fair" },
  { _id: "R003", road_name: "Megenagna Ring Road", location_id: "L003", surface_type: "Asphalt", length_km: 8.8, lanes: 6, condition: "Poor" },
  { _id: "R004", road_name: "Kazanchis Connector", location_id: "L004", surface_type: "Cobblestone", length_km: 3.1, lanes: 2, condition: "Poor" },
  { _id: "R005", road_name: "CMC Boulevard", location_id: "L005", surface_type: "Concrete", length_km: 5.4, lanes: 4, condition: "Good" }
]);

// 4. Insert 5 maintenance records (referencing roads._id via road_id)
db.maintenance_records.insertMany([
  { _id: "M001", road_id: "R001", work_type: "Lane Marking", date: "2026-09-15", cost_usd: 6200, contractor: "SafeWay Contractors", status: "Completed" },
  { _id: "M002", road_id: "R002", work_type: "Pothole Repair", date: "2026-10-03", cost_usd: 12500, contractor: "Addis Road Works", status: "Completed" },
  { _id: "M003", road_id: "R003", work_type: "Full Resurfacing", date: "2026-10-20", cost_usd: 48000, contractor: "Ethio Civil Engineering", status: "In Progress" },
  { _id: "M004", road_id: "R004", work_type: "Drainage Cleaning", date: "2026-11-05", cost_usd: 8500, contractor: "Urban Infra Ltd", status: "Scheduled" },
  { _id: "M005", road_id: "R005", work_type: "Bridge Inspection", date: "2026-11-18", cost_usd: 19500, contractor: "Addis Road Works", status: "Completed" }
]);

print("=== Document Counts ===");
print("locations:", db.locations.countDocuments({}));
print("roads:", db.roads.countDocuments({}));
print("maintenance_records:", db.maintenance_records.countDocuments({}));

// 5. CRUD: CREATE (insertOne)
print("\n=== CREATE: Insert M006 ===");
printjson(db.maintenance_records.insertOne({
  _id: "M006",
  road_id: "R003",
  work_type: "Guardrail Replacement",
  date: "2026-12-01",
  cost_usd: 9500,
  contractor: "SafeWay Contractors",
  status: "Scheduled"
}));

// 6. CRUD: READ (find with filters)
print("\n=== READ: Roads in Poor Condition ===");
printjson(db.roads.find({ condition: "Poor" }).toArray());

print("\n=== READ: Maintenance Records with Cost > $15,000 ===");
printjson(db.maintenance_records.find({ cost_usd: { $gt: 15000 } }).toArray());

// 7. CRUD: UPDATE (updateOne with $set)
print("\n=== UPDATE: Mark M006 as Completed ===");
printjson(db.maintenance_records.updateOne(
  { _id: "M006" },
  { $set: { status: "Completed", cost_usd: 11000 } }
));
printjson(db.maintenance_records.findOne({ _id: "M006" }));

// 8. CRUD: DELETE (deleteOne)
print("\n=== DELETE: Remove Test Record M006 ===");
printjson(db.maintenance_records.deleteOne({ _id: "M006" }));
print("M006 after delete:", db.maintenance_records.findOne({ _id: "M006" }));
print("maintenance_records count:", db.maintenance_records.countDocuments({}));

// 9. Additional Operations: $lookup (Join-like Aggregation)
print("\n=== $lookup: Join Maintenance Records with Roads ===");
printjson(db.maintenance_records.aggregate([
  {
    $lookup: {
      from: "roads",
      localField: "road_id",
      foreignField: "_id",
      as: "road_details"
    }
  }
]).toArray());

// 10. Additional Operations: Projection, Sort, and Limit
print("\n=== Top 3 Longest Roads (Projection + Sort + Limit) ===");
printjson(db.roads.find(
  {},
  { road_name: 1, length_km: 1, condition: 1 }
).sort({ length_km: -1 }).limit(3).toArray());

// 11. Additional Operations: Aggregation Grouping ($group)
print("\n=== Total Maintenance Cost by Status ($group) ===");
printjson(db.maintenance_records.aggregate([
  {
    $group: {
      _id: "$status",
      total_cost_usd: { $sum: "$cost_usd" },
      job_count: { $sum: 1 }
    }
  }
]).toArray());

// 12. Additional Operations: Indexing (createIndex)
print("\n=== Create Index on roads.location_id ===");
printjson(db.roads.createIndex({ location_id: 1 }));
printjson(db.roads.getIndexes());
