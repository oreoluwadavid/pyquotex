# Feature Proposals for PyQuotex

This file contains proposals for new features and improvements for the PyQuotex library.

## 1. Multi-Account Support

**Description:**
Allow users to manage multiple Quotex accounts simultaneously within a single instance of the library. This would be useful for traders who manage several accounts or for developers building applications that need to interact with multiple accounts.

**Implementation Ideas:**
*   Modify the `Quotex` class to accept an account identifier.
*   Maintain a dictionary of sessions, with each session corresponding to a different account.
*   Add methods for switching between accounts.

## 2. Advanced Order Types

**Description:**
Implement support for more advanced order types beyond simple buy/sell orders. This could include pending orders (e.g., buy stop, sell limit) that are triggered when the price reaches a certain level.

**Implementation Ideas:**
*   Investigate the Quotex API to see if it supports advanced order types.
*   If supported, add new methods to the `Quotex` class for creating these orders (e.g., `create_pending_order`).
*   The WebSocket connection would need to be monitored for order execution events.

## 3. Historical Data Exporter

**Description:**
Create a tool or a set of functions to export historical candle data for a given asset to a file (e.g., CSV, JSON). This would be useful for backtesting trading strategies and for data analysis.

**Implementation Ideas:**
*   Add a new method to the `Quotex` class, such as `export_historical_data`, that takes an asset, a time range, and a file format as input.
*   Use the existing `get_candles` method to fetch the data in chunks.
*   Use standard Python libraries like `csv` or `json` to write the data to a file.

## 4. Enhanced WebSocket Error Handling and Reconnection

**Description:**
Improve the robustness of the WebSocket connection by implementing more sophisticated error handling and reconnection logic. This would make the library more reliable for long-running applications like trading bots.

**Implementation Ideas:**
*   Implement an exponential backoff strategy for reconnection attempts.
*   Add more detailed logging for WebSocket events, including disconnections and errors.
*   Provide callbacks for users to handle connection events (e.g., `on_connect`, `on_disconnect`).
