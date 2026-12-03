import logging

import requests


logger = logging.getLogger(__name__) 


class GateController:

    def __init__(self, esp_ip):
        self.esp_ip = esp_ip
 

    def open_gate(self, plate):

        try:
            logger.debug("Sending a HTTP request")
            response = requests.post(f"http://{self.esp_ip}/open_gate",timeout=2)

            if response.status_code == 200:
                logger.info("Gate opening request successful")
                return True
            else:
                logger.error("ESP response with error: %d",response.status_code)
                return False

        except requests.exceptions.RequestException as e:
            logger.error("Connection error to esp: %s",e)
            return False