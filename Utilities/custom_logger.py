import logging
import os


class LogGen:

    @staticmethod
    def loggen():
        log_dir = os.path.join(os.getcwd(), "Log")
        os.makedirs(log_dir, exist_ok=True)

        log_path = os.path.join(log_dir, "automation.log")

        logging.basicConfig(
            filename=log_path,
            format='%(asctime)s: %(levelname)s: %(message)s',
            datefmt='%m%d%y %I:%M:%S %p',
            level=logging.INFO,
            force=True
        )

        return logging.getLogger()