// 1. USE DATABASE
use ride_hailing

// 2. CREATE COLLECTIONS
db.createCollection("drivers")
db.createCollection("passengers")
db.createCollection("trips")

// 3. INSERT DRIVERS
db.drivers.insertMany([
  {_id: "D001", name: "Abebe Kebede", phone: "0911111111", vehicle: "Toyota Vitz", status: "Available"},
  {_id: "D002", name: "Dawit Bekele", phone: "0911111112", vehicle: "Toyota Corolla", status: "Busy"},
  {_id: "D003", name: "Mekdes Tadesse", phone: "0911111113", vehicle: "Hyundai", status: "Available"},
  {_id: "D004", name: "Samuel Girma", phone: "0911111114", vehicle: "Suzuki", status: "Busy"},
  {_id: "D005", name: "Betty Tesfaye", phone: "0911111115", vehicle: "Toyota Vitz", status: "Available"}
])

// 4. INSERT PASSENGERS
db.passengers.insertMany([
  {_id: "P001", name: "Hana Alemu", phone: "0922222221"},
  {_id: "P002", name: "Abel Getachew", phone: "0922222222"},
  {_id: "P003", name: "Sara Bekele", phone: "0922222223"},
  {_id: "P004", name: "Meron Haile", phone: "0922222224"},
  {_id: "P005", name: "Yonas Daniel", phone: "0922222225"}
])

// 5. INSERT TRIPS
db.trips.insertMany([
  {_id: "T001", passenger_id: "P001", driver_id: "D001", pickup: "Bole", destination: "Piassa", fare: 250, status: "Completed"},
  {_id: "T002", passenger_id: "P002", driver_id: "D002", pickup: "Megenagna", destination: "CMC", fare: 180, status: "Completed"},
  {_id: "T003", passenger_id: "P003", driver_id: "D003", pickup: "Mexico", destination: "Bole", fare: 300, status: "Pending"},
  {_id: "T004", passenger_id: "P004", driver_id: "D004", pickup: "Piassa", destination: "Kazanchis", fare: 150, status: "Completed"},
  {_id: "T005", passenger_id: "P005", driver_id: "D005", pickup: "CMC", destination: "Bole", fare: 220, status: "Pending"}
])

// 6. DISPLAY COLLECTIONS
show collections

// 7. COUNT DOCUMENTS
db.drivers.countDocuments({})
db.passengers.countDocuments({})
db.trips.countDocuments({})

// 8. CREATE - INSERT ONE TRIP
db.trips.insertOne({
  _id: "T006",
  passenger_id: "P001",
  driver_id: "D001",
  pickup: "Bole",
  destination: "CMC",
  fare: 200,
  status: "Pending"
})

// 9. READ - DISPLAY ALL DRIVERS
db.drivers.find()

// DISPLAY ALL PASSENGERS
db.passengers.find()

// DISPLAY ALL TRIPS
db.trips.find()

// FIND AVAILABLE DRIVERS
db.drivers.find({status: "Available"})

// FIND TRIPS WITH FARE GREATER THAN 200
db.trips.find({fare: {$gt: 200}})

// 10. JOIN - $LOOKUP
db.trips.aggregate([
  {
    $lookup: {
      from: "drivers",
      localField: "driver_id",
      foreignField: "_id",
      as: "driver_details"
    }
  }
])

// JOIN TRIPS WITH PASSENGERS
db.trips.aggregate([
  {
    $lookup: {
      from: "passengers",
      localField: "passenger_id",
      foreignField: "_id",
      as: "passenger_details"
    }
  }
])

// 11. UPDATE - MODIFY ONE TRIP
db.trips.updateOne(
  {_id: "T006"},
  {$set: {status: "Completed"}}
)

// 12. UPDATE MANY DRIVERS
db.drivers.updateMany(
  {status: "Busy"},
  {$set: {status: "Available"}}
)

// 13. DELETE - REMOVE ONE TRIP
db.trips.deleteOne({_id: "T006"})

// 14. DELETE MANY
db.trips.deleteMany({status: "Cancelled"})

// 15. VERIFY DELETION
db.trips.find({_id: "T006"})

// 16. FINAL DOCUMENT COUNTS
db.drivers.countDocuments({})
db.passengers.countDocuments({})
db.trips.countDocuments({})
