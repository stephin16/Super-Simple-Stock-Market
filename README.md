# Super-Simple-Stock-Market
A lightweight, modular Python project that simulates a simple stock market system, including trade creation, validation, persistence, and computation of financial metrics such as:

📈 Dividend Yield

💰 P/E Ratio

💹 Volume Weighted Stock Price (VWSP)

🧮 GBCE All Share Index

This project demonstrates a clean, service-oriented architecture using Python’s object-oriented principles and the standard library.


🧩 **Project Overview**

The project is organized into distinct layers for clarity and scalability:

src/

├── config/        # Configuration constants and file paths

├── data/          # Persistent JSON-based data storage

├── models/        # Core data models and metric calculators

├── services/      # Application services and workflow orchestrators

│   └── utils/     # Low-level helper utilities


🧱 **Key Components**

⚙️ **Configuration**

config_file.py – Defines file paths and system-level constants.

💾 **Data**

trades_with_stock_meta.json – Acts as a lightweight database for storing booked trades.

📊 **Models**

model_trade.py – Implements the Trade entity encapsulating transaction metadata and validation logic.

model_stock.py – Implements stock entity classes supporting trade recording and VWS price computation.

model_calculator.py – Implements calculator classes for computing key financial metrics such as:

DividendYieldCalculator

PERatioCalculator

VWSPCalculator

CalculatorFactory for dynamic instantiation.


🧠 **Services**

main_service.py – Entry point; orchestrates trade booking and metric calculations.

trade_booking_service.py – Service that simulates a trade booking system by generating, validating,and persisting dummy trade data. It supports randomized trade creation,field-level validation, and JSON-based storage for development and testing.

trade_loader_service.py – Loads trade records from file, rebuilds Trade and Stock entities, and prepares in-memory data structures for downstream calculations.

compute_meterics_service.py – Handles metric computation for trades and stocks through the calculator framework.

utils/services_utility.py – Utility module providing helper functions for trade booking, trade loading and financial metric calculations services


🚀 **How to Run**

1️⃣ Install Dependencies

(Pandas is used, install that package before running the project)

2️⃣ Run the Main Service

python -m src.services.main_service


🧑‍💻 **Author**

**Developed by: Stephin Stanly**
