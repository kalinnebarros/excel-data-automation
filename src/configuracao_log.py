
import logging
from pathlib import Path


def configurar_log():

    pasta_logs = Path("logs")
    pasta_logs.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=pasta_logs / "automacao.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )

    return logging.getLogger(__name__)
