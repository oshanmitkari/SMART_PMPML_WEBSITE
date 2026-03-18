"""
seed_db.py  –  Run once to load comprehensive PMPML routes into MongoDB.
Usage:  python seed_db.py
"""
from pymongo import MongoClient
import datetime

client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["smart_pmpml"]
bus_routes = db["bus_routes"]
bus_passes = db["bus_passes"]

# Clear existing data
bus_routes.delete_many({})
bus_passes.delete_many({})

# Comprehensive PMPML routes based on actual data
routes = [
    {
        "bus_number": "1",
        "route_name": "Swargate – Katraj",
        "source": "Swargate",
        "destination": "Katraj",
        "stops": ["Swargate", "Padmavati", "Dhankawadi", "Ambegaon", "Katraj"],
        "distance_km": 8.5,
        "first_bus": "05:30",
        "last_bus": "23:30",
        "frequency_mins": 15,
        "bus_type": "CNG"
    },
    {
        "bus_number": "2",
        "route_name": "Swargate – Shivajinagar",
        "source": "Swargate",
        "destination": "Shivajinagar",
        "stops": ["Swargate", "Shanipar", "ABC", "Manapa", "Shivajinagar"],
        "distance_km": 5.2,
        "first_bus": "05:30",
        "last_bus": "23:45",
        "frequency_mins": 10,
        "bus_type": "Electric"
    },
    {
        "bus_number": "2A",
        "route_name": "Katraj – Shivajinagar",
        "source": "Katraj",
        "destination": "Shivajinagar",
        "stops": ["Katraj", "Balaji Nagar", "Padmavati", "Natubaug", "Bhapkar Petrol Pump", "Swargate", "Shanipar", "ABC", "Manapa", "Shivajinagar"],
        "distance_km": 12.8,
        "first_bus": "05:45",
        "last_bus": "23:30",
        "frequency_mins": 12,
        "bus_type": "CNG"
    },
    {
        "bus_number": "3",
        "route_name": "Swargate – Swargate (Ring)",
        "source": "Swargate",
        "destination": "Swargate",
        "stops": ["Swargate", "Tilak Road", "Perugate", "ABC", "Shaniwar Wada", "Lal Mahal", "Phadke Haud", "Somwar Peth", "Pune Station", "Vasant Talkies", "Hirabaug", "Swargate"],
        "distance_km": 10.5,
        "first_bus": "06:00",
        "last_bus": "22:30",
        "frequency_mins": 20,
        "bus_type": "CNG"
    },
    {
        "bus_number": "4",
        "route_name": "Shivajinagar – Hadapsar",
        "source": "Shivajinagar",
        "destination": "Hadapsar",
        "stops": ["Shivajinagar", "Pune Station", "Sangamwadi", "Yerwada", "Kalyani Nagar", "Mundhwa", "Hadapsar"],
        "distance_km": 14.2,
        "first_bus": "05:30",
        "last_bus": "23:45",
        "frequency_mins": 12,
        "bus_type": "Electric"
    },
    {
        "bus_number": "5",
        "route_name": "Pune Station – Swargate",
        "source": "Pune Station",
        "destination": "Swargate",
        "stops": ["Pune Station", "Somwar Peth", "Rasta Peth", "Nana Peth", "Ramoshi Gate", "Swargate"],
        "distance_km": 4.5,
        "first_bus": "05:30",
        "last_bus": "23:30",
        "frequency_mins": 10,
        "bus_type": "CNG"
    },
    {
        "bus_number": "7",
        "route_name": "Nigdi – Swargate",
        "source": "Nigdi",
        "destination": "Swargate",
        "stops": ["Nigdi", "Pimpri", "Chinchwad", "Dapodi", "Khadki", "Shivajinagar", "Deccan", "Swargate"],
        "distance_km": 18.5,
        "first_bus": "05:30",
        "last_bus": "23:30",
        "frequency_mins": 15,
        "bus_type": "CNG"
    },
    {
        "bus_number": "11",
        "route_name": "Marketyard – Pimple Gurav",
        "source": "Marketyard",
        "destination": "Pimple Gurav",
        "stops": ["Marketyard", "Gultekdi", "Swargate", "Shanipar", "ABC", "Manapa", "Shivajinagar", "Patil Estate", "Wakdewadi", "Mula Road", "Khadki Cantt", "Khadki Bazar", "Bopodi", "Dapodi", "Pimple Gurav"],
        "distance_km": 22.3,
        "first_bus": "05:45",
        "last_bus": "23:15",
        "frequency_mins": 18,
        "bus_type": "CNG"
    },
    {
        "bus_number": "15",
        "route_name": "Bhekrainagar – Dhayari DSK Vishwa",
        "source": "Bhekrainagar",
        "destination": "Dhayari DSK Vishwa",
        "stops": ["Bhekrainagar", "Hadapsar", "Ramtekdi", "Fatima Nagar", "Pulgate", "Golibar Maidan", "Swargate", "Dandekar Pul", "Panmala", "Sinhgad Road", "Vitthalwadi", "Anand Nagar", "Vadgaon Bridge", "Dhayari Phata", "Dhayari Gaon", "DSK Vishwa"],
        "distance_km": 25.8,
        "first_bus": "06:00",
        "last_bus": "22:30",
        "frequency_mins": 25,
        "bus_type": "CNG"
    },
    {
        "bus_number": "19",
        "route_name": "Swargate – Yewalewadi",
        "source": "Swargate",
        "destination": "Yewalewadi",
        "stops": ["Swargate", "Maharshi Nagar", "Gultekdi", "Marketyard", "Gangadham Chowk", "Lulla Nagar", "Kamela", "Kondhwa Khurd", "Khadi Machine Chowk", "Kondhwa Budruk", "Yewalewadi"],
        "distance_km": 16.5,
        "first_bus": "05:45",
        "last_bus": "23:00",
        "frequency_mins": 15,
        "bus_type": "Electric"
    },
    {
        "bus_number": "21",
        "route_name": "Swargate – Sangvi",
        "source": "Swargate",
        "destination": "Sangvi",
        "stops": ["Swargate", "Shanipar", "ABC", "Manapa", "Shivajinagar", "Mhasoba Gate", "University Gate", "Sakal Nagar", "Baner Phata", "Sanewadi ITI", "Parihar Chowk", "Aundh", "Sangvi Phata", "BG College", "Juni Sangvi"],
        "distance_km": 19.2,
        "first_bus": "05:30",
        "last_bus": "23:30",
        "frequency_mins": 15,
        "bus_type": "CNG"
    },
    {
        "bus_number": "50",
        "route_name": "Swargate – Pimpri",
        "source": "Swargate",
        "destination": "Pimpri",
        "stops": ["Swargate", "Pune Station", "Shivajinagar", "Aundh", "Pimpri", "Chinchwad"],
        "distance_km": 16.8,
        "first_bus": "05:30",
        "last_bus": "23:45",
        "frequency_mins": 12,
        "bus_type": "Electric"
    },
    {
        "bus_number": "105",
        "route_name": "Wakad – Swargate",
        "source": "Wakad",
        "destination": "Swargate",
        "stops": ["Wakad", "Hinjewadi", "Baner", "Pashan", "Aundh", "Shivajinagar", "Deccan", "Swargate"],
        "distance_km": 21.5,
        "first_bus": "05:45",
        "last_bus": "23:15",
        "frequency_mins": 18,
        "bus_type": "CNG"
    },
]

bus_routes.insert_many(routes)
print(f"✅ Inserted {len(routes)} routes into smart_pmpml.bus_routes")
print(f"✅ Database seeding completed successfully!")
