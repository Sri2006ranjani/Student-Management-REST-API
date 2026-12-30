
import logging
import os

# Create logs directory automatically
os.makedirs("logs", exist_ok=True)

# Configure application logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("StudentManagement")
