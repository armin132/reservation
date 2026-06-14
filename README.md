# 🏢 Advanced Reservation System API

A robust, asynchronous, and concurrency-safe Reservation System API built with **FastAPI** and **SQLAlchemy**. 

Unlike standard CRUD applications, this system is specifically engineered to handle high-traffic environments and solve real-world concurrency challenges, such as the "Double-Booking" problem (Race Conditions) during simultaneous reservation requests. The core logic emphasizes algorithmic efficiency and optimized data structures for rapid time-overlap detection.

## ✨ Key Features

* **Concurrency-Safe Architecture:** Implements Database-level **Pessimistic Locking** (`with_for_update`) to guarantee data integrity and prevent overlapping bookings down to the millisecond.
* **Algorithmic Time-Overlap Detection:** Efficiently checks for time slot conflicts using optimized mathematical querying logic (`Start1 < End2 AND End1 > Start2`), ensuring O(1) logic validation at the database level.
* **High Performance:** Built on FastAPI, leveraging ASGI for blazing-fast, asynchronous request handling.
* **Automated Interactive Docs:** Self-generating Swagger UI for seamless API testing and integration.
* **Clean Architecture:** Modular code structure separating routing, database connection, ORM models, and Pydantic validation schemas.

## 🛠️ Tech Stack

* **Framework:** FastAPI (Python)
* **ORM:** SQLAlchemy
* **Data Validation:** Pydantic
* **Database:** SQLite (Easily scalable to PostgreSQL / SQL)
* **Server:** Uvicorn

## 🧠 The Concurrency Challenge: How We Solved It

In a standard reservation system, if User A and User B attempt to book the same resource at the exact same millisecond, the database might read the slot as "available" for both, leading to a double-booking. 

This API eliminates this race condition by applying a **Pessimistic Lock** on the resource's rows during the transaction. The overlapping query acts as a strict gatekeeper:

```python
# Core logic preventing Race Conditions via DB Locks
overlapping = db.query(models.Reservation).with_for_update().filter(
    models.Reservation.resource_id == reservation.resource_id,
    models.Reservation.start_time < reservation.end_time,
    models.Reservation.end_time > reservation.start_time
).first()
```

## 🚀 Quick Start (Local Development)

Follow these steps to run the API on your local machine:

**1. Clone the repository**
```bash
git clone [https://github.com/armin132/reservation.git](https://github.com/armin132/reservation.git)
cd reservation_system
```

**2. Create a virtual environment (Recommended)**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the server**
```bash
python run.py
```

## 🧪 Testing the API

Once the server is running, navigate to the automated interactive documentation:
👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

From there, you can:
1. Use `POST /resources/` to create a new bookable item (e.g., a meeting room).
2. Use `POST /reservations/` to book time slots and test the overlap-prevention logic in real-time.

## 👨‍💻 About
Developed with a focus on robust software engineering, secure code architecture, and competitive algorithmic performance.
