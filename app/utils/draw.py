import cv2

from app.config import LINE_Y


def draw(
    frame,
    tracked,
    total_in
):

    cv2.line(
        frame,
        (0, LINE_Y),
        (frame.shape[1], LINE_Y),
        (0, 255, 255),
        3
    )

    if tracked.tracker_id is not None:

        for bbox, track_id in zip(
            tracked.xyxy,
            tracked.tracker_id
        ):

            x1, y1, x2, y2 = map(
                int,
                bbox
            )

            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # centroid dot
            cv2.circle(
                frame,
                (cx, cy),
                5,
                (0, 0, 255),
                -1
            )

            cv2.putText(
                frame,
                f"ID:{track_id}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 0),
                2
            )

    cv2.putText(
        frame,
        f"IN COUNT: {total_in}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        3
    )
    return frame