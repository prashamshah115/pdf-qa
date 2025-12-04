import logging

logger = logging.getLogger("together_pdf_rag_kit")
handler = logging.StreamHandler()

formatter = logging.Formatter(
    "level=%(levelname)s name=%(name)s msg=%(message)s"
)

handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)


