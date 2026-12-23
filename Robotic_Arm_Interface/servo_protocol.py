"""Pure helpers for the robotic arm serial protocol."""


def format_servo_angles(
    direction_angle,
    elbow_angle,
    compression_angle,
    handle_angle,
    comphan_angle,
):
    """Return a validated angle message for the firmware."""
    angles = (
        direction_angle,
        elbow_angle,
        compression_angle,
        handle_angle,
        comphan_angle,
    )
    if any(
        isinstance(angle, bool)
        or not isinstance(angle, int)
        or not 0 <= angle <= 180
        for angle in angles
    ):
        raise ValueError("Servo angles must be integers between 0 and 180")
    return ",".join(str(angle) for angle in angles) + "\n"
