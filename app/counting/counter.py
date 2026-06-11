from collections import defaultdict

from app.config import LINE_Y


class PersonCounter:

    def __init__(self):

        self.in_count = 0

        self.previous_y = {}

        self.counted_ids = set()

    def update(self, tracked):

        if tracked.tracker_id is None:
            return self.in_count

        for bbox, track_id in zip(
            tracked.xyxy,
            tracked.tracker_id
        ):

            x1, y1, x2, y2 = bbox

            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            if track_id in self.previous_y:

                prev_y = self.previous_y[track_id]

                # TOP -> BOTTOM crossing
                if (
                    prev_y < LINE_Y
                    and cy >= LINE_Y
                    and track_id not in self.counted_ids
                ):

                    self.in_count += 1
                    self.counted_ids.add(track_id)

            self.previous_y[track_id] = cy

        return self.in_count