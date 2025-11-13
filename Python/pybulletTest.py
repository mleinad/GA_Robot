import pybullet as p
import pybullet_data
import time

# Connect to PyBullet GUI
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

# ----------------------
# Default car parameters
# ----------------------
default_chassis_size = 1.0
default_wheel_radius = 0.15
wheel_width = 0.1

# ----------------------
# Create GUI sliders
# ----------------------
chassis_slider = p.addUserDebugParameter("Chassis Size", 0.2, 2.0, default_chassis_size)
wheel_slider = p.addUserDebugParameter("Wheel Radius", 0.05, 0.5, default_wheel_radius)

# ----------------------
# Function to create car
# ----------------------
def create_car(chassis_size_val, wheel_radius_val):
    # Chassis
    chassis_half = [chassis_size_val, chassis_size_val * 0.5, 0.2]
    chassis_collision = p.createCollisionShape(p.GEOM_BOX, halfExtents=chassis_half)
    chassis_visual = p.createVisualShape(p.GEOM_BOX, halfExtents=chassis_half, rgbaColor=[0, 0, 1, 1])

    # Wheels
    wheel_collision = p.createCollisionShape(p.GEOM_CYLINDER, radius=wheel_radius_val, height=wheel_width)
    wheel_visual = p.createVisualShape(p.GEOM_CYLINDER, radius=wheel_radius_val, length=wheel_width, rgbaColor=[0, 1, 0, 1])

    # Wheel positions
    wheel_positions = [
        [chassis_half[0],  chassis_half[1], -chassis_half[2]],
        [chassis_half[0], -chassis_half[1], -chassis_half[2]],
        [-chassis_half[0],  chassis_half[1], -chassis_half[2]],
        [-chassis_half[0], -chassis_half[1], -chassis_half[2]],
    ]

    wheel_axes = [[0, 1, 0]] * 4
    wheel_mass = 0.2
    chassis_mass = 1

    car_id = p.createMultiBody(
        baseMass=chassis_mass,
        baseCollisionShapeIndex=chassis_collision,
        baseVisualShapeIndex=chassis_visual,
        basePosition=[0, 0, 0.5],
        baseOrientation=[0, 0, 0, 1],
        linkMasses=[wheel_mass]*4,
        linkCollisionShapeIndices=[wheel_collision]*4,
        linkVisualShapeIndices=[wheel_visual]*4,
        linkPositions=wheel_positions,
        linkOrientations=[p.getQuaternionFromEuler([1.5708, 0, 0])]*4,
        linkInertialFramePositions=[[0, 0, 0]]*4,
        linkInertialFrameOrientations=[[0, 0, 0, 1]]*4,
        linkParentIndices=[0]*4,
        linkJointTypes=[p.JOINT_REVOLUTE]*4,
        linkJointAxis=wheel_axes
    )
    return car_id

# ----------------------
# Initial car
# ----------------------
car_id = create_car(default_chassis_size, default_wheel_radius)

# Store previous slider values
prev_chassis_val = default_chassis_size
prev_wheel_val = default_wheel_radius

# ----------------------
# Simulation loop
# ----------------------
while True:
    p.stepSimulation()
    time.sleep(1/240)

    # Read slider values
    chassis_val = p.readUserDebugParameter(chassis_slider)
    wheel_val = p.readUserDebugParameter(wheel_slider)

    # If sliders changed, recreate car
    if chassis_val != prev_chassis_val or wheel_val != prev_wheel_val:
        p.removeBody(car_id)
        car_id = create_car(chassis_val, wheel_val)
        prev_chassis_val = chassis_val
        prev_wheel_val = wheel_val
