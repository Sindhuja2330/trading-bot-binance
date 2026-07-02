# Binance Trading Bot

## Overview
This project is a Python-based Binance Trading Bot developed as part of an assignment. It connects to the Binance API using secure API credentials stored in a `.env` file and allows users to place market buy or sell orders.

## Features
- Connects to the Binance API
- Places market buy and sell orders
- Validates user input before placing orders
- Logs trading activities
- Stores API credentials securely using a `.env` file

## Technologies Used
- Python 3
- Binance API
- python-binance
- python-dotenv
- Logging

## Project Structure

```
Trading-Bot-Binance/
│── bot/
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   ├── place_market_order.py
│   └── validators.py
│── logs/
│── main.py
│── requirements.txt
│── .gitignore
└── README.md
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Sindhuja2330/Trading-Bot-Binance.git
   ```

2. Move to the project directory:
   ```bash
   cd Trading-Bot-Binance
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Binance API credentials:
   ```text
   API_KEY=YOUR_BINANCE_API_KEY
   API_SECRET=YOUR_BINANCE_API_SECRET
   ```

5. Run the application:
   ```bash
   python main.py
   ```

## Security
- API credentials are stored in a local `.env` file.
- The `.env` file is excluded from Git using `.gitignore`.
- Never upload your API keys to GitHub.

## Author
**Vemula Sindhuja**
