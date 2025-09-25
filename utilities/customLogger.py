import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        path = os.path.abspath(os.curdir) + '\\logs\\automation.log'
        os.makedirs(os.path.dirname(path), exist_ok=True)

        logging.basicConfig(
            filename=path,
            format='%(asctime)s : %(levelname)s : %(message)s',
            datefmt='%m/%d/%Y %I:%M:%S %p',
            level=logging.DEBUG,
            force=True  # <--- override pytest's logging config
        )

        logger = logging.getLogger()
        return logger
# import logging
# import os
#
# class LogGen:
#
#     @staticmethod
#     def loggen():
#         # Path to logs
#         log_dir = os.path.join(os.path.abspath(os.curdir), "logs")
#         os.makedirs(log_dir, exist_ok=True)
#         log_file = os.path.join(log_dir, "automation.log")
#
#         # Create logger
#         logger = logging.getLogger("AutomationLogger")
#         logger.setLevel(logging.DEBUG)  # logger level
#
#         # Avoid duplicate handlers
#         if not logger.handlers:
#             file_handler = logging.FileHandler(log_file, mode='w')
#             file_handler.setLevel(logging.DEBUG)  # handler level too!
#             formatter = logging.Formatter(
#                 '%(asctime)s : %(levelname)s : %(message)s',
#                 datefmt='%Y-%m-%d %H:%M:%S'
#             )
#             file_handler.setFormatter(formatter)
#             logger.addHandler(file_handler)
#
#         return logger
