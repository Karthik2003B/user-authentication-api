import logging

class Logger:
    def __init__(self,file_name):
        self.logger=logging.getLogger("usermanagement")
        self.logger.setLevel(logging.INFO)
        file_manager=logging.FileHandler(file_name)
        formater=logging.Formatter("%(asctime)s %(levelname)s %(message)s")
        file_manager.setFormatter(formater)
        self.logger.addHandler(file_manager)
        
    def info(self,message):
        self.logger.info(message)
        
    def error(self,message):
        self.logger.error(message)
    
        