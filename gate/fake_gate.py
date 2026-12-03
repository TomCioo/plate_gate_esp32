import logging


logger = logging.getLogger(__name__)


class FakeGate:
    def __init__(self, should_succeed):
        self.should_succeed = should_succeed

    def open_gate(self, plate):
        if self.should_succeed:
            logger.info("[FAKE] Gate opening request successful")
            return True

        logger.error("[FAKE] Gate opening request failed")
        return False