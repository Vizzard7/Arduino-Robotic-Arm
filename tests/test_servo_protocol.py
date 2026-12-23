import pytest

from Robotic_Arm_Interface.servo_protocol import format_servo_angles


def test_format_servo_angles():
    assert format_servo_angles(10, 20, 30, 40, 50) == "10,20,30,40,50\n"


@pytest.mark.parametrize(
    ("angles", "expected"),
    [
        ((0, 0, 0, 0, 0), "0,0,0,0,0\n"),
        ((180, 180, 180, 180, 180), "180,180,180,180,180\n"),
    ],
)
def test_format_servo_angles_boundaries(angles, expected):
    assert format_servo_angles(*angles) == expected


@pytest.mark.parametrize(
    "angles",
    [
        (-1, 0, 0, 0, 0),
        (181, 0, 0, 0, 0),
        (1.5, 0, 0, 0, 0),
    ],
)
def test_format_servo_angles_rejects_invalid_angles(angles):
    with pytest.raises(ValueError):
        format_servo_angles(*angles)
