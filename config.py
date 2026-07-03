"""
BondTrader
Configurazione centrale dell'applicazione.

Modificare SOLO questo file per cambiare i parametri
della strategia.
"""

# =========================
# CAPITALE
# =========================

CAPITALE = 20000

# =========================
# COSTI OPERAZIONE
# =========================

COMMISSIONE = 0.0024      # 0,24%
COSTO_ESECUZIONE = 3.00
COSTO_CONFERMA = 0.50

# =========================
# INDICATORI
# =========================

MA_PERIOD = 20
RSI_PERIOD = 14
STD_PERIOD = 20

# Z-score di ingresso
BUY_ZSCORE = -1.0

# RSI massimo per comprare
BUY_RSI = 35

# Holding massima
MAX_HOLDING_DAYS = 90

# =========================
# DATABASE
# =========================

DATABASE_PATH = "database/bond_trader.db"

# =========================
# LOG
# =========================

LOG_FOLDER = "logs"
LOG_FILE = "bond_trader.log"