import logging

logging.basicConfig(
    filename="medical_ai.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("MedicalAI")