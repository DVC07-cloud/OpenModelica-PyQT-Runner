# OpenModelica Simulation Runner GUI

A PyQt5 graphical interface designed to execute compiled OpenModelica model executables (`TwoConnectedTanks.exe`) with custom simulation parameters.

## Project Structure

- `bin/`: Contains compiled model binary (`TwoConnectedTanks.exe`), `_init.xml`, and `_info.json`.
- `app.py`: PyQt5 GUI application handling subprocess execution and parameter overrides.
- `requirements.txt`: Python dependencies.
- `README.md`: Project documentation.

## How to Run

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
