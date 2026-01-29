import logging
root=logging.getLogger()
root.handlers.clear()
#config loggging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s- %(message)s',
    datefmt = '%Y-%m-%d  %H:%M:%S',
    handlers=[
        logging.FileHandler("logging1_file.log"),
        logging.StreamHandler()
    ]

)

logger = logging.getLogger("ArimethicApp")  

def add(a,b):
    result=a+b
    logger.debug(f"Adding {a} + {b},{result}")
    return result

def sub(a,b):
    result=a-b
    logger.debug(f"Subtracting {a} - {b},{result}")
    return result

def mul(a,b):
    result=a*b
    logger.debug(f"Multiplying {a} * {b},{result}")
    return result

def divide(a,b):
    try:
        result=a/b
        logger.debug(f"Diving {a} / {b},{result}")
    except ZeroDivisionError:
        logger.error("Division by zero error")
        result = None
    return result

add(10,15)
sub(80,30)
mul(6,7)
divide(60,3)