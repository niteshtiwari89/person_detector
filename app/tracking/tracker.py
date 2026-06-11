import supervision as sv


class PersonTracker:

    def __init__(self):

        self.tracker = sv.ByteTrack(
            track_activation_threshold=0.15,
            lost_track_buffer=60,
            minimum_matching_threshold=0.7
        )

    def update(self, detections):

        return self.tracker.update_with_detections(
            detections
        )