import time


class DecisionManager:
    def __init__(self,open_cooldown,retry_cooldown,plate_cooldown,whitelist):
        self.open_cooldown = open_cooldown
        self.retry_cooldown = retry_cooldown
        self.plate_cooldown = plate_cooldown
        if plate_cooldown <= 0:
            raise ValueError("plate_cooldown must be higher than 0")

        self.whitelist = whitelist

        self.last_attempt_time = None
        self.last_open_time = None
        self.last_open_by_plate: dict[str, float] = {}

        self.opened_ids = set() #chroni przed sytuacją, gdy to samo ID jest ciągle widoczne dłużej niż plate_cooldown i cooldown tablicy już minął.
        self.pending_plates_by_id: dict[int, str] = {}
        
    def try_open_gate(self,track_id,plate):
        current_time = time.monotonic()

        if track_id in self.pending_plates_by_id:
            return False
        
        if self.last_attempt_time is not None and current_time - self.last_attempt_time < self.retry_cooldown:
            return False

        if self.last_open_time is not None and current_time - self.last_open_time < self.open_cooldown:
            return False

        last_plate_open_time = self.last_open_by_plate.get(plate)
        if last_plate_open_time is not None and current_time - last_plate_open_time < self.plate_cooldown:
            return False
    
        plate_ok = plate is not None and plate in self.whitelist
        not_opened = track_id not in self.opened_ids
     
        if plate_ok and not_opened:
            self.pending_plates_by_id[track_id] = plate
            return True

        return False

    def report_attempt(self,track_id,success):
        if track_id not in self.pending_plates_by_id:
            raise ValueError(f"Track ID {track_id} is not in pending_plates_by_id")

        current_time = time.monotonic()

        self.last_attempt_time = current_time
        plate = self.pending_plates_by_id.pop(track_id)
        
        if success:
            self.opened_ids.add(track_id)
            self.last_open_time = current_time
            self.last_open_by_plate[plate] = current_time
            

    def forget_track(self,track_id):
        self.opened_ids.discard(track_id)
        self.pending_plates_by_id.pop(track_id,None)