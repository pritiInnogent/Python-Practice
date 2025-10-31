import logging
import sys

formatter = logging.Formatter('%(asctime)s - [%(levelname)s] - %(name)s - %(message)s')

handler_console = logging.StreamHandler(sys.stdout)
handler_console.setFormatter(formatter)

handler_file = logging.FileHandler('app.log')
handler_file.setFormatter(formatter)

logger = logging.getLogger('product_api')
logger.setLevel(logging.INFO)
logger.addHandler(handler_console)
logger.addHandler(handler_file)
